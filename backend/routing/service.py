"""US-17 / FT-118: geração determinística, seleção e cache de rotas."""
import hashlib
import json
import math
from datetime import timedelta
from time import monotonic

from django.conf import settings
from django.utils import timezone

from catalog.models import City
from routing.client import RoutesUnavailable, compute_routes
from routing.geometry import decode_polyline, overlap, sample, waypoints
from routing.models import RouteCache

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
            destination.pk, destination.latitude, destination.longitude, rules]
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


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
    if standard["meters"] / 1000 < rules["short_km"]:
        payload = serialize([standard], SHORT_NOTICE)
    else:
        selected = choose(candidates, rules)
        if len(selected) < rules["max_routes"]:
            cities = City.objects.exclude(pk__in=[origin.pk, destination.pk])
            for via in waypoints(start, end, cities, rules):
                candidates.extend(fetch(via))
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
