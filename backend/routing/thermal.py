"""Cálculo puro dos indicadores térmicos da US-09 / FT-57."""

from datetime import datetime, timedelta
from decimal import Decimal
from typing import Iterable
from zoneinfo import ZoneInfo

from weather.client import HourlyForecast


THERMAL_NOTICE = (
    "Temperatura prevista do ambiente (Open-Meteo), não temperatura medida da carga."
)
INCOMPLETE_NOTICE = (
    "Não foi possível indicar a melhor rota: faltam previsões de temperatura "
    "para uma ou mais rotas."
)
OUT_OF_WINDOW_NOTICE = (
    "Não foi possível indicar a melhor rota: a saída ou a chegada prevista está fora do "
    "período coberto pela previsão do tempo (hoje e os próximos 6 dias)."
)
FORECAST_UNAVAILABLE_NOTICE = (
    "Não foi possível indicar a melhor rota: o serviço de previsão do tempo está "
    "indisponível no momento. Tente gerar as rotas novamente em alguns minutos."
)

# Motivo da ausência de indicadores em uma rota: (aviso geral, aviso da rota),
# em ordem de prioridade para o aviso geral quando as rotas têm motivos diferentes.
UNAVAILABLE = "forecast_unavailable"
OUT_OF_WINDOW = "out_of_forecast_window"
INCOMPLETE = "incomplete_forecast"
RATE_LIMIT = "forecast_rate_limit"
ACCESS_DENIED = "forecast_access_denied"
FAILURE_NOTICES = {
    RATE_LIMIT: (
        "O limite de consultas ao Open-Meteo foi atingido. Tente novamente mais tarde.",
        "Limite de consultas atingido.",
    ),
    ACCESS_DENIED: (
        "O Open-Meteo recusou o acesso do servidor. Avise o administrador do sistema.",
        "Acesso à previsão recusado.",
    ),
    UNAVAILABLE: (FORECAST_UNAVAILABLE_NOTICE, "Previsão do tempo indisponível no momento."),
    OUT_OF_WINDOW: (OUT_OF_WINDOW_NOTICE, "Viagem fora do período da previsão do tempo."),
    INCOMPLETE: (INCOMPLETE_NOTICE, "Previsão de temperatura incompleta para esta rota."),
}
MISSING_INPUT_NOTICE = "Informe o tipo de carga e o horário de saída para comparar a exposição térmica."
SAMPLE_STEP_KM = 10.0
MAX_SAMPLE_POINTS = 60
TIMEZONE = ZoneInfo("America/Sao_Paulo")


def _cumulative_distances(points: list[tuple[float, float]]) -> tuple[list[float], float]:
    from routing.geometry import haversine

    distances = [0.0]
    for start, end in zip(points, points[1:]):
        distances.append(distances[-1] + haversine(start, end))
    return distances, distances[-1]


def _point_at_distance(
    points: list[tuple[float, float]], cumulative: list[float], distance: float,
) -> tuple[float, float]:
    for index in range(1, len(cumulative)):
        end_distance = cumulative[index]
        if distance <= end_distance:
            start_distance = cumulative[index - 1]
            segment = end_distance - start_distance
            fraction = 0.0 if not segment else (distance - start_distance) / segment
            start, end = points[index - 1], points[index]
            return tuple(a + (b - a) * fraction for a, b in zip(start, end))
    return points[-1]


def sample_route_points(
    points: list[tuple[float, float]],
    step_km: float = SAMPLE_STEP_KM,
    max_points: int = MAX_SAMPLE_POINTS,
) -> list[tuple[float, float, float]]:
    """Amostra uma polilinha a cada 10 km, incluindo origem e destino.

    Em rotas longas, o passo cresce uniformemente para manter no máximo 60
    pontos, como exigido pela RN-08.
    """
    if not points:
        return []
    cumulative, total = _cumulative_distances(points)
    if total <= 0:
        return [(points[0][0], points[0][1], 0.0)]

    regular_count = int(total // step_km) + 1
    if regular_count + (1 if total % step_km else 0) <= max_points:
        distances = [index * step_km for index in range(regular_count)]
        if distances[-1] < total:
            distances.append(total)
    else:
        distances = [total * index / (max_points - 1) for index in range(max_points)]

    result = []
    for distance in distances:
        point = _point_at_distance(points, cumulative, distance)
        result.append((point[0], point[1], distance / total))
    return result


def temperature_at(series: HourlyForecast, instant: datetime) -> float | None:
    """Interpola linearmente a temperatura; retorna None fora de uma série."""
    if not series.times or len(series.times) != len(series.temperatures):
        return None
    if instant.tzinfo is None:
        instant = instant.replace(tzinfo=TIMEZONE)
    if instant < series.times[0] or instant > series.times[-1]:
        return None
    for index, current in enumerate(series.times):
        if instant == current:
            return series.temperatures[index]
        if index == 0 or instant > current:
            continue
        previous = series.times[index - 1]
        first = series.temperatures[index - 1]
        second = series.temperatures[index]
        if first is None or second is None:
            return None
        duration = (current - previous).total_seconds()
        fraction = 0.0 if not duration else (instant - previous).total_seconds() / duration
        return first + (second - first) * fraction
    return None


def _above_limit_integral(
    first: float, second: float, duration_hours: float, limit_c: float,
) -> tuple[float, float]:
    """Integra horas e grau-hora acima do limite em um trecho linear."""
    if first <= limit_c and second <= limit_c:
        return 0.0, 0.0
    if first > limit_c and second > limit_c:
        return duration_hours, ((first - limit_c) + (second - limit_c)) / 2 * duration_hours

    delta = second - first
    crossing = (limit_c - first) / delta
    above_fraction = 1 - crossing if second > limit_c else crossing
    above_hours = duration_hours * above_fraction
    peak = max(first, second) - limit_c
    return above_hours, peak * above_hours / 2


def calculate_route_thermal(
    route: dict,
    samples: list[tuple[float, float, float]],
    series: list[HourlyForecast],
    departure_at: datetime,
    limit_c: float,
) -> dict | None:
    """Calcula os quatro indicadores; uma lacuna invalida a rota inteira."""
    if not samples or len(samples) != len(series):
        return None
    if departure_at.tzinfo is None:
        departure_at = departure_at.replace(tzinfo=TIMEZONE)
    duration_hours = float(route["duration_minutes"]) / 60
    if duration_hours <= 0:
        return None

    temperatures = []
    for _, _, fraction in samples:
        instant = departure_at + timedelta(hours=duration_hours * fraction)
        temperature = temperature_at(series[len(temperatures)], instant)
        if temperature is None:
            return None
        temperatures.append(temperature)

    weighted_temperature = 0.0
    minutes_above = 0.0
    degree_hours = 0.0
    for first, second, first_sample, second_sample in zip(
        temperatures, temperatures[1:], samples, samples[1:]
    ):
        segment_hours = duration_hours * (second_sample[2] - first_sample[2])
        weighted_temperature += (first + second) / 2 * segment_hours
        above_hours, segment_degree_hours = _above_limit_integral(
            first, second, segment_hours, limit_c,
        )
        minutes_above += above_hours * 60
        degree_hours += segment_degree_hours

    return {
        "max_c": round(max(temperatures), 1),
        "average_c": round(weighted_temperature / duration_hours, 1),
        "minutes_above_limit": round(minutes_above, 1),
        "degree_hours": round(degree_hours, 2),
    }


def within_forecast_window(
    route: dict, departure_at: datetime, window: tuple[datetime, datetime],
) -> bool:
    """Indica se toda a viagem, da saída à chegada, cabe na janela da previsão."""
    if departure_at.tzinfo is None:
        departure_at = departure_at.replace(tzinfo=TIMEZONE)
    arrival_at = departure_at + timedelta(minutes=float(route["duration_minutes"]))
    return window[0] <= departure_at and arrival_at <= window[1]


def comparison_notice(failures: Iterable[str]) -> str:
    """Aviso geral da comparação; vazio quando todas as rotas têm indicadores."""
    failures = set(failures)
    return next((general for reason, (general, _) in FAILURE_NOTICES.items()
                 if reason in failures), "")


def highlight_route(routes: Iterable[dict], tie_degree_hours: float = 0.5) -> int | None:
    """Escolhe o id da rota indicada pela RN-10, ou None sem comparação completa."""
    routes = list(routes)
    if not routes or any(route.get("thermal") is None for route in routes):
        return None
    if all(route["thermal"]["degree_hours"] == 0 for route in routes):
        return min(
            routes,
            key=lambda route: (route["thermal"]["average_c"], route["duration_minutes"], route["id"]),
        )["id"]

    minimum = min(route["thermal"]["degree_hours"] for route in routes)
    tied = [
        route for route in routes
        if Decimal(str(route["thermal"]["degree_hours"])) - Decimal(str(minimum))
        < Decimal(str(tie_degree_hours))
    ]
    return min(tied, key=lambda route: (route["duration_minutes"], route["id"]))["id"]
