"""FT-121: transporte isolado, prazo de espera e falhas sanitizadas."""
import json
import logging
import socket
from http.client import HTTPException
from queue import Empty, Queue
from threading import BoundedSemaphore, Thread
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from django.conf import settings

logger = logging.getLogger("feneme.routing")

ROUTES_URL = "https://routes.googleapis.com/directions/v2:computeRoutes"
FIELD_MASK = (
    "routes.distanceMeters,routes.duration,routes.routeLabels,"
    "routes.description,routes.polyline.encodedPolyline"
)

# Limite por processo: chamadas bloqueadas no DNS ou na leitura não podem
# consumir um número ilimitado de threads nem prender a requisição HTTP.
_transport_slots = BoundedSemaphore(8)
FAILURE_REASONS = frozenset({
    "timeout", "quota", "forbidden", "upstream", "network", "invalid_response",
    "missing_key", "busy", "deadline", "unavailable",
})


class RoutesUnavailable(Exception):
    """Apenas categorias fechadas; nunca repassa mensagens do provedor."""

    def __init__(self, reason="unavailable"):
        self.reason = reason if isinstance(reason, str) and reason in FAILURE_REASONS else "unavailable"
        super().__init__(self.reason)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def waypoint(point, via=False):
    value = {"location": {"latLng": {"latitude": point[0], "longitude": point[1]}}}
    if via:
        value["via"] = True
    return value


def _request_routes(request, timeout):
    """Transporte sem acesso ao banco, sem logs de cabeçalhos ou corpo."""
    try:
        with build_opener(NoRedirect()).open(request, timeout=timeout) as response:
            raw = response.read(2_000_001)
        if len(raw) > 2_000_000:
            raise ValueError()
        payload = json.loads(raw)
        if not isinstance(payload, dict) or not isinstance(payload.get("routes", []), list):
            raise ValueError()
        return payload.get("routes", [])
    except HTTPError as exc:
        # Preserva o diagnóstico sanitizado da FT-128 ao restaurar a FT-121.
        code = exc.code if type(exc.code) is int and 100 <= exc.code <= 599 else 0
        logger.warning("Google Routes API: HTTP %d", code)
        if code in (401, 403):
            logger.warning("Confira a permissão da Routes API e as restrições da chave do servidor (GOOGLE_MAPS_API_KEY).")
        reason = ("quota" if code == 429 else
                  "forbidden" if code in (401, 403) else "upstream")
        exc.close()
        raise RoutesUnavailable(reason) from None
    except (socket.timeout, TimeoutError):
        raise RoutesUnavailable("timeout") from None
    except URLError as exc:
        reason = "timeout" if isinstance(exc.reason, TimeoutError) else "network"
        raise RoutesUnavailable(reason) from None
    except (OSError, HTTPException):
        raise RoutesUnavailable("network") from None
    except (ValueError, UnicodeError):
        raise RoutesUnavailable("invalid_response") from None


def _bounded_request(request, timeout):
    """Não espera o término de um transporte que ultrapassou o prazo.

    O timeout de socket sozinho não limita DNS nem leituras lentas. Uma
    thread daemon devolve somente dados ou categoria fixa por fila; o
    chamador aguarda no máximo timeout segundos. O slot continua ocupado
    até o transporte realmente terminar. Sem fila ilimitada ou retentativa.
    """
    if timeout <= 0:
        raise RoutesUnavailable("deadline")
    if not _transport_slots.acquire(blocking=False):
        raise RoutesUnavailable("busy")
    result = Queue(maxsize=1)

    def worker():
        try:
            result.put((True, _request_routes(request, timeout)))
        except RoutesUnavailable as exc:
            result.put((False, exc.reason))
        except Exception:
            # Exceção inesperada de transporte não sai da thread nem
            # produz traceback com dados sensíveis.
            result.put((False, "upstream"))
        finally:
            _transport_slots.release()

    try:
        Thread(target=worker, name="feneme-routes", daemon=True).start()
    except RuntimeError:
        _transport_slots.release()
        raise RoutesUnavailable("busy") from None
    try:
        success, value = result.get(timeout=timeout)
    except Empty:
        raise RoutesUnavailable("timeout") from None
    if not success:
        raise RoutesUnavailable(value)
    return value


def compute_routes(origin, destination, *, via=None, timeout):
    if not settings.GOOGLE_MAPS_API_KEY:
        raise RoutesUnavailable("missing_key")
    data = {
        "origin": waypoint(origin),
        "destination": waypoint(destination),
        "travelMode": "DRIVE",
        "routingPreference": "TRAFFIC_UNAWARE",
        "computeAlternativeRoutes": via is None,
        "polylineQuality": "HIGH_QUALITY",
        "languageCode": "pt-BR",
        "units": "METRIC",
    }
    if via is not None:
        data["intermediates"] = [waypoint(via, via=True)]
    request = Request(
        ROUTES_URL, data=json.dumps(data).encode(), method="POST",
        headers={"Content-Type": "application/json",
                 "X-Goog-Api-Key": settings.GOOGLE_MAPS_API_KEY,
                 "X-Goog-FieldMask": FIELD_MASK},
    )
    return _bounded_request(request, timeout)
