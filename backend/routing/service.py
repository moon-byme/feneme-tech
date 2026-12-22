"""US-17 / FT-118: geração determinística, seleção e cache de rotas."""
import hashlib
import json
import logging
import math
from datetime import timedelta
from time import monotonic

from django.conf import settings
from django.utils import timezone

from catalog.models import City
from routing.client import RoutesUnavailable, compute_routes
from routing.geometry import decode_polyline, overlap, sample, waypoints
from routing.models import RouteCache
from routing.thermal import (
    ACCESS_DENIED,
    FAILURE_NOTICES,
    RATE_LIMIT,
    INCOMPLETE,
    MISSING_INPUT_NOTICE,
    OUT_OF_WINDOW,
    THERMAL_NOTICE,
    UNAVAILABLE,
    calculate_route_thermal,
    comparison_notice,
    highlight_route,
    sample_route_points,
    within_forecast_window,
)
from weather.client import (
    ForecastUnavailable,
    fetch_hourly_forecasts,
    hourly_forecast_window,
)

SINGLE_ROUTE_NOTICE = "Foi encontrada apenas 1 rota significativamente diferente."
SHORT_NOTICE = "Trajeto curto: condições térmicas equivalentes."
UNAVAILABLE_NOTICE = "Não foi possível obter as rotas agora; tente novamente."


def normalize(raw, rules):
    result = []
    for item in raw:
        try:
            meters = float(item["distanceMeters"])
            duration = item["duration"]
            if not isinstance(duration, str) or not duration.endswith("s"):
                raise ValueError()
            seconds = float(duration[:-1])
            if not (math.isfinite(meters) and math.isfinite(seconds)
                    and meters > 0 and seconds > 0):
                raise ValueError()
            encoded = item["polyline"]["encodedPolyline"]
            # Não devolver dados que contenham o segredo, mesmo se o provedor
            # responder com uma descrição anômala.
            description = item.get("description") or "Rodovias não informadas pelo provedor"
            secret = settings.GOOGLE_MAPS_API_KEY
            if not isinstance(description, str):
                raise ValueError()
            if secret and (secret in description or secret in encoded):
                raise ValueError()
            result.append({
                "meters": meters, "seconds": seconds,
                "description": description,
                "encoded_polyline": encoded,
                "samples": sample(decode_polyline(encoded), rules["sample_km"]),
                "default": "DEFAULT_ROUTE" in item.get("routeLabels", []),
            })
        except (KeyError, TypeError, ValueError, OverflowError):
            continue
    if raw and not result:
        raise RoutesUnavailable("invalid_response")
    return result


def route_key(route):
    return route["seconds"], route["meters"], route["encoded_polyline"], route["description"]


def choose(routes, rules):
    if not routes:
        return []
    fastest = min(routes, key=route_key)
    factor = (rules["duration_factor"] if fastest["meters"] / 1000 <= rules["long_km"]
              else rules["long_duration_factor"])
    candidates = [r for r in routes if r is not fastest
                  and r["seconds"] <= fastest["seconds"] * factor]
    chosen = [fastest]
    while candidates and len(chosen) < rules["max_routes"]:
        ranked = [(max(overlap(r["samples"], a["samples"], rules["radius_km"])
                       for a in chosen), route_key(r), index)
                  for index, r in enumerate(candidates)]
        shared, _, index = min(ranked)
        if shared > rules["max_overlap"]:
            break
        chosen.append(candidates.pop(index))
    return chosen


def serialize(routes, notice):
    return {"routes": [
        {"id": i, "distance_km": round(r["meters"] / 1000, 2),
         "duration_minutes": round(r["seconds"] / 60, 2),
         "description": r["description"], "encoded_polyline": r["encoded_polyline"]}
        for i, r in enumerate(routes, 1)
    ], "notice": notice}


def cache_key(origin, destination, rules):
    # As coordenadas e parâmetros fazem parte da identidade; recalibração
    # pelo PO ou correção das cidades invalida automaticamente o resultado.
    data = [origin.pk, origin.latitude, origin.longitude,
            destination.pk, destination.latitude, destination.longitude,
            rules]
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


def is_short_route(route, rules):
    """RN-01: limite exclusivo para a rota padrão."""
    return route["meters"] / 1000 < rules["short_km"]


def generate(origin, destination):
    rules = settings.ROUTE_RULES
    key = cache_key(origin, destination, rules)
    now = timezone.now()
    cached = RouteCache.objects.filter(
        key=key, created_at__gt=now - timedelta(hours=rules["cache_hours"]),
    ).first()
    if cached:
        payload = cached.payload
        # Corrige a mensagem já armazenada sem invalidar o cache nem consumir cota.
        if payload.get("notice") == "Foram encontradas apenas 1 rotas significativamente diferentes.":
            payload = {**payload, "notice": SINGLE_ROUTE_NOTICE}
        return {**payload, "cached": True}
    deadline = monotonic() + rules["total_budget_seconds"]
    start = (origin.latitude, origin.longitude)
    end = (destination.latitude, destination.longitude)

    def fetch(via=None):
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise RoutesUnavailable("deadline")
        raw = compute_routes(start, end, via=via,
                             timeout=min(rules["request_timeout"], remaining))
        if monotonic() > deadline:
            raise RoutesUnavailable("deadline")
        return normalize(raw, rules)

    candidates = fetch()
    if not candidates:
        raise RoutesUnavailable("unavailable")
    standard = next((r for r in candidates if r["default"]), candidates[0])
    if is_short_route(standard, rules):
        payload = serialize([standard], SHORT_NOTICE)
    else:
        selected = choose(candidates, rules)
        if len(selected) < rules["max_routes"]:
            cities = City.objects.exclude(pk__in=[origin.pk, destination.pk])
            for via in waypoints(start, end, cities, rules):
                try:
                    candidates.extend(fetch(via))
                except RoutesUnavailable as exc:
                    # Uma alternativa lenta ou indisponível não deve apagar
                    # as rotas diretas que já foram obtidas.
                    logging.getLogger("feneme.routing").warning(
                        "Rota alternativa indisponível: %s", exc.reason,
                    )
                    continue
                selected = choose(candidates, rules)
                if len(selected) >= rules["max_routes"]:
                    break
        notice = ("" if len(selected) >= rules["max_routes"] else
                  (SINGLE_ROUTE_NOTICE if len(selected) == 1 else
                   f"Foram encontradas apenas {len(selected)} rotas significativamente diferentes."))
        payload = serialize(selected, notice)
    if monotonic() > deadline:
        raise RoutesUnavailable("deadline")
    RouteCache.objects.update_or_create(
        key=key, defaults={"payload": payload, "created_at": timezone.now()},
    )
    return {**payload, "cached": False}


def _route_thermal(route, departure_at, limit_c, window):
    """Indicadores de uma rota: ``(indicadores, None)`` ou ``(None, motivo)``."""
    try:
        # Fora da janela a consulta não teria os dados: evita a chamada externa.
        if not within_forecast_window(route, departure_at, window):
            return None, OUT_OF_WINDOW
        samples = sample_route_points(
            decode_polyline(route["encoded_polyline"]),
            step_km=settings.THERMAL_RULES["sample_step_km"],
            max_points=settings.THERMAL_RULES["max_sample_points"],
        )
        series = fetch_hourly_forecasts([(latitude, longitude) for latitude, longitude, _ in samples])
        thermal = calculate_route_thermal(route, samples, series, departure_at, limit_c)
    except ForecastUnavailable as exc:
        # Resposta recebida, mas sem dados utilizáveis, não é queda do serviço.
        return None, {
            "dados_ausentes_ou_invalidos": INCOMPLETE,
            "http_429": RATE_LIMIT,
            "http_403": ACCESS_DENIED,
            "http_401": ACCESS_DENIED,
        }.get(exc.reason, UNAVAILABLE)
    except (KeyError, TypeError, ValueError):
        return None, INCOMPLETE
    return thermal, None if thermal is not None else INCOMPLETE


def add_thermal_comparison(payload, departure_at, cargo_type):
    """Anexa a comparação térmica sem contaminar o cache de rotas.

    O cache de FT-118 é compartilhado por entregas com a mesma origem/destino,
    enquanto a FT-57 depende do horário e do tipo de carga de cada entrega.
    Por isso os indicadores são calculados depois que o payload de rotas é lido.
    """
    cargo = cargo_type if getattr(cargo_type, "limit_c", None) is not None else None
    limit_c = cargo.limit_c if cargo is not None else cargo_type
    routes = payload.get("routes", [])
    if departure_at is None or limit_c is None:
        return {
            **payload,
            "routes": [{**route, "thermal": None, "thermal_notice": ""} for route in routes],
            "thermal": {
                "limit_c": None,
                "source": "Open-Meteo",
                "limit_source_name": None,
                "limit_source_url": None,
                "limit_reference": None,
                "limit_is_derived": None,
                "notice": MISSING_INPUT_NOTICE,
                "comparison_notice": "",
                "highlighted_route_id": None,
            },
        }

    # Cada rota é tratada isoladamente: a falha de uma não apaga os indicadores
    # das demais nem impede o Gestor de continuar a operação.
    window = hourly_forecast_window(timezone.now())
    decorated, failures = [], []
    for route in routes:
        thermal, failure = _route_thermal(route, departure_at, float(limit_c), window)
        if failure:
            failures.append(failure)
        decorated.append({
            **route, "thermal": thermal,
            "thermal_notice": FAILURE_NOTICES[failure][1] if failure else "",
        })

    # RN-10: só há indicação quando todas as rotas podem ser comparadas.
    highlighted = highlight_route(decorated, settings.THERMAL_RULES["tie_degree_hours"])
    return {
        **payload,
        "routes": decorated,
        "thermal": {
            "limit_c": float(limit_c),
            "source": "Open-Meteo",
            "limit_source_name": cargo.source_name if cargo is not None else None,
            "limit_source_url": cargo.source_url if cargo is not None else None,
            "limit_reference": cargo.reference if cargo is not None else None,
            "limit_is_derived": cargo.is_derived if cargo is not None else None,
            "notice": THERMAL_NOTICE,
            "comparison_notice": comparison_notice(failures),
            "highlighted_route_id": highlighted,
        },
    }
