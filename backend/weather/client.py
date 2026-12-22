"""Cliente da Open-Meteo para a US-08 (FT-47) e o driver DA-CON-JA-01 (FT-32).

Qualquer falha externa (tempo esgotado, erro de conexão, HTTP diferente de
200 ou resposta sem os dados esperados) vira ``ForecastUnavailable``. O
motivo é registrado em log apenas por categoria, sem URL, corpo da resposta
ou traceback (DA-SEG / Q-06).
"""
import hashlib
import json
import logging
import math
import socket
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from time import monotonic, sleep
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from django.conf import settings
from django.core.cache import cache
from django.utils import timezone

from catalog.models import City as ReferenceLocation

logger = logging.getLogger("feneme.weather")

FORECAST_TIMEZONE = "America/Fortaleza"
MAX_RESPONSE_BYTES = 64 * 1024
MAX_HOURLY_RESPONSE_BYTES = 2 * 1024 * 1024
HOURLY_FORECAST_TIMEZONE = "America/Sao_Paulo"
HOURLY_FORECAST_DAYS = 7


class ForecastUnavailable(Exception):
    """A previsão não pôde ser obtida; ``reason`` é uma categoria curta."""

    def __init__(self, reason: str):
        super().__init__(reason)
        self.reason = reason


@dataclass(frozen=True)
class DailyForecast:
    location: ReferenceLocation
    date: date
    temperature_max: float
    temperature_min: float


@dataclass(frozen=True)
class HourlyForecast:
    """Série horária de temperatura para um ponto da rota."""

    times: tuple[datetime, ...]
    temperatures: tuple[float | None, ...]


def _fail(location: ReferenceLocation, reason: str) -> ForecastUnavailable:
    logger.warning("Previsão Open-Meteo indisponível: localidade=%s motivo=%s", location.slug, reason)
    return ForecastUnavailable(reason)


def _read_temperature(daily: dict, key: str) -> float:
    values = daily.get(key)
    if not isinstance(values, list) or not values:
        raise ValueError(key)
    value = values[0]
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(key)
    return round(float(value), 1)


def fetch_daily_forecast(location: ReferenceLocation) -> DailyForecast:
    """Consulta máxima e mínima previstas para o dia atual na localidade."""
    query = urlencode(
        {
            "latitude": location.latitude,
            "longitude": location.longitude,
            "daily": "temperature_2m_max,temperature_2m_min",
            "timezone": FORECAST_TIMEZONE,
            "forecast_days": 1,
        }
    )
    request = Request(
        f"{settings.OPEN_METEO_FORECAST_URL}?{query}",
        headers={"Accept": "application/json", "User-Agent": "feneme/1.0"},
    )

    try:
        with urlopen(request, timeout=settings.OPEN_METEO_TIMEOUT_SECONDS) as response:
            if response.status != 200:
                raise _fail(location, f"http_{response.status}")
            body = response.read(MAX_RESPONSE_BYTES + 1)
    except ForecastUnavailable:
        raise
    except HTTPError as error:
        raise _fail(location, f"http_{error.code}") from None
    except (TimeoutError, socket.timeout):
        raise _fail(location, "timeout") from None
    except URLError as error:
        reason = "timeout" if isinstance(error.reason, (TimeoutError, socket.timeout)) else "conexao"
        raise _fail(location, reason) from None
    except OSError:
        raise _fail(location, "conexao") from None

    if len(body) > MAX_RESPONSE_BYTES:
        raise _fail(location, "resposta_muito_grande")

    try:
        payload = json.loads(body)
        daily = payload["daily"]
        forecast_date = date.fromisoformat(daily["time"][0])
        temperature_max = _read_temperature(daily, "temperature_2m_max")
        temperature_min = _read_temperature(daily, "temperature_2m_min")
    except (ValueError, KeyError, IndexError, TypeError):
        raise _fail(location, "dados_ausentes_ou_invalidos") from None

    if temperature_min > temperature_max:
        raise _fail(location, "dados_inconsistentes")

    return DailyForecast(location, forecast_date, temperature_max, temperature_min)


def hourly_forecast_window(now: datetime) -> tuple[datetime, datetime]:
    """Primeira e última hora que a série horária cobre quando consultada em ``now``."""
    start = now.astimezone(ZoneInfo(HOURLY_FORECAST_TIMEZONE)).replace(
        hour=0, minute=0, second=0, microsecond=0,
    )
    return start, start + timedelta(days=HOURLY_FORECAST_DAYS, hours=-1)


def _parse_hourly_time(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=ZoneInfo(HOURLY_FORECAST_TIMEZONE))
    return parsed.astimezone(ZoneInfo(HOURLY_FORECAST_TIMEZONE))


def _read_hourly_series(payload: dict) -> HourlyForecast:
    hourly = payload.get("hourly")
    if not isinstance(hourly, dict):
        raise ValueError("hourly")
    raw_times = hourly.get("time")
    raw_temperatures = hourly.get("temperature_2m")
    if (not isinstance(raw_times, list) or not raw_times
            or not isinstance(raw_temperatures, list)
            or len(raw_times) != len(raw_temperatures)):
        raise ValueError("hourly_data")

    times = tuple(_parse_hourly_time(value) for value in raw_times)
    temperatures = []
    for value in raw_temperatures:
        if value is None:
            temperatures.append(None)
        elif isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise ValueError("temperature")
        else:
            temperatures.append(float(value))
    return HourlyForecast(times, tuple(temperatures))


def fetch_hourly_forecasts(points: list[tuple[float, float]]) -> list[HourlyForecast]:
    """Consulta séries horárias para pontos de uma ou mais rotas.

    A resposta mantém a mesma ordem dos pontos enviados. Pontos com valor nulo
    continuam representados na série para que o cálculo possa classificar uma
    rota como incompleta, sem preencher uma lacuna com zero.
    """
    if not points:
        return []
    query = urlencode(
        {
            "latitude": ",".join(f"{latitude:.5f}" for latitude, _ in points),
            "longitude": ",".join(f"{longitude:.5f}" for _, longitude in points),
            "hourly": "temperature_2m",
            "timezone": HOURLY_FORECAST_TIMEZONE,
            "forecast_days": HOURLY_FORECAST_DAYS,
        }
    )
    url = f"{settings.OPEN_METEO_FORECAST_URL}?{query}"
    start, _ = hourly_forecast_window(timezone.now())
    key = f"forecast:{start.date()}:{hashlib.sha256(url.encode()).hexdigest()}"
    cached = cache.get(key)
    if cached is not None:
        return cached

    # Uma segunda tentativa só para falhas transitórias rápidas, no mesmo orçamento.
    deadline = monotonic() + settings.OPEN_METEO_TIMEOUT_SECONDS
    try:
        series = _request_hourly(url, len(points), settings.OPEN_METEO_TIMEOUT_SECONDS)
    except ForecastUnavailable as exc:
        if exc.reason not in {"http_502", "http_503", "http_504", "conexao"} or deadline - monotonic() < 1:
            raise
        sleep(0.2)
        remaining = deadline - monotonic()
        if remaining <= 0:
            raise
        series = _request_hourly(url, len(points), remaining)
    expected = tuple(start + timedelta(hours=i) for i in range(24 * HOURLY_FORECAST_DAYS))
    if all(item.times == expected and None not in item.temperatures for item in series):
        cache.set(key, series, timeout=900)
    return series


def _request_hourly(url, point_count, timeout):
    request = Request(url, headers={"Accept": "application/json", "User-Agent": "feneme/1.0"})
    try:
        with urlopen(request, timeout=timeout) as response:
            if response.status != 200:
                raise _fail_batch(f"http_{response.status}")
            body = response.read(MAX_HOURLY_RESPONSE_BYTES + 1)
    except ForecastUnavailable:
        raise
    except HTTPError as error:
        raise _fail_batch(f"http_{error.code}") from None
    except (TimeoutError, socket.timeout):
        raise _fail_batch("timeout") from None
    except URLError as error:
        reason = "timeout" if isinstance(error.reason, (TimeoutError, socket.timeout)) else "conexao"
        raise _fail_batch(reason) from None
    except OSError:
        raise _fail_batch("conexao") from None

    if len(body) > MAX_HOURLY_RESPONSE_BYTES:
        raise _fail_batch("resposta_muito_grande")

    try:
        payload = json.loads(body)
        payloads = payload if isinstance(payload, list) else [payload]
        if len(payloads) != point_count or not all(isinstance(item, dict) for item in payloads):
            raise ValueError("quantidade_de_pontos")
        return [_read_hourly_series(item) for item in payloads]
    except (ValueError, KeyError, IndexError, TypeError, OverflowError):
        raise _fail_batch("dados_ausentes_ou_invalidos") from None


def _fail_batch(reason: str) -> ForecastUnavailable:
    logger.warning("Previsão Open-Meteo indisponível: lote de pontos motivo=%s", reason)
    return ForecastUnavailable(reason)
