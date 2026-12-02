"""Cliente da Routes API. Nunca registra cabeçalhos, corpo ou erros do provedor."""
import json
import socket
from urllib.error import URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener

from django.conf import settings

ROUTES_URL = "https://routes.googleapis.com/directions/v2:computeRoutes"
FIELD_MASK = (
    "routes.distanceMeters,routes.duration,routes.routeLabels,"
    "routes.description,routes.polyline.encodedPolyline"
)


class RoutesUnavailable(Exception):
    """Falha externa com mensagem pública fixa, sem informação da chave."""


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def waypoint(point, via=False):
    value = {"location": {"latLng": {"latitude": point[0], "longitude": point[1]}}}
    if via:
        value["via"] = True
    return value


def compute_routes(origin, destination, *, via=None, timeout):
    if not settings.GOOGLE_MAPS_API_KEY:
        raise RoutesUnavailable()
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
    try:
        with build_opener(NoRedirect()).open(request, timeout=timeout) as response:
            raw = response.read(2_000_001)
        if len(raw) > 2_000_000:
            raise ValueError("Resposta extensa")
        payload = json.loads(raw)
        if not isinstance(payload, dict) or not isinstance(payload.get("routes", []), list):
            raise ValueError("Resposta inválida")
        return payload.get("routes", [])
    except (URLError, socket.timeout, OSError, ValueError, UnicodeError):
        raise RoutesUnavailable() from None
