"""FT-57 / US-09: comparação térmica por rota sem chamadas reais."""

import json
import socket
from datetime import datetime, timedelta
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit
from unittest.mock import patch
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, override_settings
from django.utils import timezone
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from catalog.models import CargoType, City
from deliveries.models import Delivery
from routing.tests import three_routes
from routing.thermal import (
    ACCESS_DENIED,
    FORECAST_UNAVAILABLE_NOTICE,
    RATE_LIMIT,
    INCOMPLETE,
    INCOMPLETE_NOTICE,
    MISSING_INPUT_NOTICE,
    OUT_OF_WINDOW,
    OUT_OF_WINDOW_NOTICE,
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
    HourlyForecast,
    fetch_hourly_forecasts,
    hourly_forecast_window,
)


LOCAL_ZONE = ZoneInfo("America/Sao_Paulo")


def hourly(value, start):
    times = tuple(start + timedelta(hours=index) for index in range(10))
    return HourlyForecast(times, tuple(value for _ in times))


class HourlyForecastClientTests(SimpleTestCase):
    @override_settings(OPEN_METEO_FORECAST_URL="https://cache.test/forecast")
    @patch("weather.client.sleep")
    @patch("weather.client._request_hourly")
    def test_retry_and_cache_only_complete_series(self, request, sleep):
        from django.core.cache import cache
        from weather.client import hourly_forecast_window

        cache.clear()
        self.addCleanup(cache.clear)
        start, _ = hourly_forecast_window(timezone.now())
        times = tuple(start + timedelta(hours=i) for i in range(168))
        complete = [HourlyForecast(times, (24.0,) * 168)]
        partial = [HourlyForecast(times, (None,) * 168)]
        request.side_effect = [partial, ForecastUnavailable("http_503"), complete]
        points = [(-8.0, -35.0)]
        self.assertEqual(fetch_hourly_forecasts(points), partial)
        self.assertEqual(fetch_hourly_forecasts(points), complete)
        self.assertEqual(fetch_hourly_forecasts(points), complete)
        self.assertEqual(request.call_count, 3)
        sleep.assert_called_once()

    @override_settings(
        OPEN_METEO_FORECAST_URL="https://open-meteo.test/v1/forecast",
        OPEN_METEO_TIMEOUT_SECONDS=3,
    )
    @patch("weather.client.urlopen")
    def test_reads_multiple_points_and_preserves_missing_temperature(self, urlopen):
        payload = [
            {"hourly": {"time": ["2026-12-16T10:00", "2026-12-16T11:00"],
                        "temperature_2m": [22.0, 23.5]}},
            {"hourly": {"time": ["2026-12-16T10:00", "2026-12-16T11:00"],
                        "temperature_2m": [None, 24.0]}},
        ]

        class Response:
            status = 200

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self, _limit):
                return json.dumps(payload).encode()

        urlopen.return_value = Response()
        result = fetch_hourly_forecasts([(-7.23, -35.88), (-8.04, -34.87)])

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0].temperatures, (22.0, 23.5))
        self.assertIsNone(result[1].temperatures[0])
        request = urlopen.call_args.args[0]
        self.assertIn("latitude=-7.23000%2C-8.04000", request.full_url)
        self.assertIn("hourly=temperature_2m", request.full_url)
        self.assertIn("forecast_days=7", request.full_url)
        self.assertEqual(urlopen.call_args.kwargs["timeout"], 3)


class ThermalCalculationTests(SimpleTestCase):
    def test_samples_use_ten_km_and_cap_at_sixty_points(self):
        regular = sample_route_points([(0.0, 0.0), (0.0, 0.1)])
        self.assertEqual(regular[0][2], 0.0)
        self.assertEqual(regular[-1][2], 1.0)
        self.assertEqual(len(regular), 3)

        long_route = sample_route_points([(0.0, 0.0), (0.0, 6.0)])
        self.assertEqual(len(long_route), 60)
        self.assertEqual(long_route[0][2], 0.0)
        self.assertEqual(long_route[-1][2], 1.0)

    def test_constant_temperature_calculates_all_indicators(self):
        departure = datetime(2026, 12, 16, 11, tzinfo=LOCAL_ZONE)
        samples = [(0.0, 0.0, 0.0), (0.0, 0.1, 1.0)]
        result = calculate_route_thermal(
            {"duration_minutes": 60}, samples,
            [hourly(24.0, departure - timedelta(hours=1))] * 2,
            departure, 23.0,
        )
        self.assertEqual(result["max_c"], 24.0)
        self.assertEqual(result["average_c"], 24.0)
        self.assertEqual(result["minutes_above_limit"], 60.0)
        self.assertEqual(result["degree_hours"], 1.0)

    def test_limit_is_inclusive_and_crossing_is_integrated(self):
        departure = datetime(2026, 12, 16, 11, tzinfo=LOCAL_ZONE)
        samples = [(0.0, 0.0, 0.0), (0.0, 0.1, 1.0)]
        exact = calculate_route_thermal(
            {"duration_minutes": 30}, samples,
            [hourly(23.0, departure - timedelta(hours=1))] * 2,
            departure, 23.0,
        )
        self.assertEqual(exact["minutes_above_limit"], 0.0)
        self.assertEqual(exact["degree_hours"], 0.0)

        crossing_series = [
            HourlyForecast(
                tuple(departure - timedelta(hours=1) + timedelta(hours=index) for index in range(4)),
                (20.0, 22.0, 24.0, 24.0),
            )
        ] * 2
        crossing = calculate_route_thermal(
            {"duration_minutes": 60}, samples, crossing_series, departure, 23.0,
        )
        self.assertEqual(crossing["minutes_above_limit"], 30.0)
        self.assertEqual(crossing["degree_hours"], 0.25)

    def test_highlight_handles_zero_exposure_and_half_degree_boundary(self):
        def route(route_id, degree_hours, average_c, duration_minutes):
            return {
                "id": route_id, "duration_minutes": duration_minutes,
                "thermal": {
                    "degree_hours": degree_hours, "average_c": average_c,
                },
            }

        self.assertEqual(
            highlight_route([
                route(1, 0, 25, 100), route(2, 0, 24, 120), route(3, 0, 24, 90),
            ]),
            3,
        )
        self.assertEqual(
            highlight_route([route(1, 1.0, 25, 100), route(2, 1.49, 24, 90)]),
            2,
        )
        self.assertEqual(
            highlight_route([route(1, 1.0, 25, 100), route(2, 1.5, 24, 90)]),
            1,
        )
        self.assertIsNone(highlight_route([route(1, 1, 25, 100), {"id": 2, "thermal": None}]))


class ForecastWindowTests(SimpleTestCase):
    def test_window_limits_are_inclusive_for_departure_and_arrival(self):
        now = datetime(2026, 12, 22, 19, 30, tzinfo=LOCAL_ZONE)
        window = hourly_forecast_window(now)
        first = datetime(2026, 12, 22, 0, tzinfo=LOCAL_ZONE)
        last = datetime(2026, 12, 28, 23, tzinfo=LOCAL_ZONE)
        self.assertEqual(window, (first, last))
        route = {"duration_minutes": 60}
        minute = timedelta(minutes=1)
        self.assertTrue(within_forecast_window(route, first, window))
        self.assertFalse(within_forecast_window(route, first - minute, window))
        self.assertTrue(within_forecast_window(route, last - timedelta(hours=1), window))
        self.assertFalse(within_forecast_window(route, last - timedelta(hours=1) + minute, window))

    def test_general_notice_priority(self):
        self.assertEqual(comparison_notice([]), "")
        self.assertEqual(comparison_notice([INCOMPLETE, OUT_OF_WINDOW]), OUT_OF_WINDOW_NOTICE)
        self.assertEqual(comparison_notice([INCOMPLETE, OUT_OF_WINDOW, UNAVAILABLE]),
                         FORECAST_UNAVAILABLE_NOTICE)


class ThermalComparisonApiTests(APITestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(username="ft57_gestor")
        user.profile.role = UserProfile.Role.GESTOR
        user.profile.save(update_fields=["role"])
        self.client.force_authenticate(user)
        self.cargo = CargoType.objects.get(name="Frangos de corte (5–6 semanas)")
        self.origin = City.objects.get(slug="campina-grande")
        self.destination = City.objects.get(slug="recife")
        self.departure = timezone.now() + timedelta(days=2)
        self.delivery = Delivery.objects.create(
            origin_city=self.origin,
            destination_city=self.destination,
            cargo_description="Carga térmica FT-57",
            cargo_type=self.cargo,
            departure_at=self.departure,
            created_by=user,
        )
        self.url = f"/api/deliveries/{self.delivery.pk}/automatic-routes/"

    @patch("routing.service.compute_routes", return_value=three_routes())
    @patch("routing.service.fetch_hourly_forecasts")
    def test_returns_indicators_and_deterministic_highlight(self, fetch_weather, fetch_routes):
        local_departure = self.departure.astimezone(LOCAL_ZONE)
        values = iter((25.0, 24.0, 26.0))

        def weather_for_route(points):
            value = next(values)
            return [hourly(value, local_departure - timedelta(hours=1)) for _ in points]

        fetch_weather.side_effect = weather_for_route
        response = self.client.post(self.url)

        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(len(response.data["routes"]), 3)
        self.assertEqual(response.data["thermal"]["limit_c"], 23.0)
        self.assertEqual(response.data["thermal"]["limit_source_name"], self.cargo.source_name)
        self.assertEqual(response.data["thermal"]["limit_source_url"], self.cargo.source_url)
        self.assertEqual(response.data["thermal"]["limit_reference"], self.cargo.reference)
        self.assertEqual(response.data["thermal"]["limit_is_derived"], self.cargo.is_derived)
        self.assertEqual(response.data["thermal"]["notice"], THERMAL_NOTICE)
        self.assertEqual(response.data["thermal"]["highlighted_route_id"], 2)
        self.assertEqual(response.data["thermal"]["comparison_notice"], "")
        for route in response.data["routes"]:
            self.assertEqual(
                set(route["thermal"]),
                {"max_c", "average_c", "minutes_above_limit", "degree_hours"},
            )
        self.assertEqual(fetch_weather.call_count, 3)
        fetch_routes.assert_called_once()

    @patch("routing.service.compute_routes", return_value=three_routes())
    @patch("routing.service.fetch_hourly_forecasts", side_effect=ForecastUnavailable("timeout"))
    def test_weather_failure_keeps_routes_without_highlight(self, fetch_weather, fetch_routes):
        response = self.client.post(self.url)

        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(response.data["thermal"]["highlighted_route_id"], None)
        self.assertEqual(response.data["thermal"]["comparison_notice"], FORECAST_UNAVAILABLE_NOTICE)
        self.assertTrue(all(route["thermal"] is None for route in response.data["routes"]))
        self.assertTrue(all(route["thermal_notice"] for route in response.data["routes"]))
        fetch_routes.assert_called_once()
        self.assertEqual(fetch_weather.call_count, 3)

    def weather_sequence(self, *outcomes):
        """Uma resposta por rota: temperatura constante, None (lacuna) ou exceção."""
        start = self.departure.astimezone(LOCAL_ZONE) - timedelta(hours=1)
        pending = iter(outcomes)

        def fetch(points):
            outcome = next(pending)
            if isinstance(outcome, Exception):
                raise outcome
            return [hourly(outcome, start) for _ in points]

        return fetch

    def generate_with(self, *outcomes):
        with patch("routing.service.compute_routes", return_value=three_routes()), \
                patch("routing.service.fetch_hourly_forecasts",
                      side_effect=self.weather_sequence(*outcomes)) as fetch_weather:
            response = self.client.post(self.url)
        self.assertEqual(response.status_code, 200, response.data)
        return response.data, fetch_weather

    def test_failure_in_one_route_preserves_the_others_without_highlight(self):
        for failed in range(3):
            with self.subTest(rota=failed + 1):
                outcomes = [25.0, 24.0, 26.0]
                outcomes[failed] = ForecastUnavailable("http_429")
                data, _ = self.generate_with(*outcomes)
                for index, route in enumerate(data["routes"]):
                    if index == failed:
                        self.assertIsNone(route["thermal"])
                        self.assertIn("Limite de consultas", route["thermal_notice"])
                    else:
                        self.assertEqual(route["thermal"]["max_c"], outcomes[index])
                        self.assertEqual(route["thermal_notice"], "")
                self.assertIsNone(data["thermal"]["highlighted_route_id"])
                self.assertEqual(data["thermal"]["comparison_notice"], comparison_notice([RATE_LIMIT]))

    def test_incomplete_data_has_its_own_notice(self):
        for outcome in (None, ForecastUnavailable("dados_ausentes_ou_invalidos")):
            with self.subTest(outcome=repr(outcome)):
                data, _ = self.generate_with(25.0, outcome, 26.0)
                self.assertEqual(
                    [route["thermal"] is None for route in data["routes"]], [False, True, False])
                self.assertIn("incompleta", data["routes"][1]["thermal_notice"])
                self.assertEqual(data["thermal"]["comparison_notice"], INCOMPLETE_NOTICE)

    @override_settings(RENDER_EXTERNAL_HOSTNAME="feneme-homologacao.onrender.com")
    def test_demo_uses_future_departure_without_changing_history(self):
        original = timezone.now() - timedelta(days=20)
        self.departure = timezone.now() + timedelta(days=1)
        self.delivery.pk = 3
        self.delivery.departure_at = original
        self.delivery.status = Delivery.Status.ENTREGUE
        self.delivery.save()
        self.url = "/api/deliveries/3/automatic-routes/"
        data, fetch = self.generate_with(25.0, 24.0, 26.0)
        self.assertEqual(fetch.call_count, 3)
        self.assertIn("Simulação de saída", data["notice"])
        self.assertIsNotNone(data["thermal"]["highlighted_route_id"])
        self.delivery.refresh_from_db()
        self.assertEqual(self.delivery.departure_at, original)
        self.assertEqual(self.delivery.status, Delivery.Status.ENTREGUE)
        with override_settings(RENDER_EXTERNAL_HOSTNAME=None):
            data, fetch = self.generate_with()
            fetch.assert_not_called()
            self.assertEqual(data["thermal"]["comparison_notice"], OUT_OF_WINDOW_NOTICE)

    def test_departure_outside_forecast_window_skips_the_weather_api(self):
        for delta in (timedelta(days=-20), timedelta(days=-1), timedelta(days=8)):
            with self.subTest(delta=delta):
                self.delivery.departure_at = timezone.now() + delta
                self.delivery.save(update_fields=["departure_at"])
                data, fetch_weather = self.generate_with()
                fetch_weather.assert_not_called()
                self.assertEqual(len(data["routes"]), 3)
                self.assertTrue(all(route["thermal"] is None for route in data["routes"]))
                self.assertIsNone(data["thermal"]["highlighted_route_id"])
                self.assertEqual(data["thermal"]["comparison_notice"], OUT_OF_WINDOW_NOTICE)

    @patch("routing.service.compute_routes", return_value=three_routes())
    def test_missing_thermal_inputs_keep_routes_and_expose_notice(self, fetch_routes):
        self.delivery.cargo_type = None
        self.delivery.departure_at = None
        self.delivery.save(update_fields=["cargo_type", "departure_at"])

        response = self.client.post(self.url)

        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(response.data["thermal"]["limit_c"], None)
        self.assertEqual(response.data["thermal"]["notice"], MISSING_INPUT_NOTICE)
        self.assertEqual(response.data["thermal"]["comparison_notice"], "")
        self.assertTrue(all(route["thermal"] is None for route in response.data["routes"]))
        fetch_routes.assert_called_once()


    def test_open_meteo_failure_scenarios_keep_routes_without_thermal_recommendation(self):
        """FT-32: o cliente converte falhas reais da Open-Meteo sem derrubar as rotas."""
        from routing.models import RouteCache

        class Response:
            status = 200

            def __init__(self, body, status_code=200):
                self.status = status_code
                self.body = body

            def __enter__(self):
                return self

            def __exit__(self, *args):
                return False

            def read(self, _limit):
                return self.body

        def assert_routes_survive(notice, urlopen_side_effect=None, urlopen_return=None, calls=3):
            RouteCache.objects.all().delete()
            with (
                patch("routing.service.compute_routes", return_value=three_routes()) as fetch_routes,
                patch(
                    "weather.client.urlopen",
                    side_effect=urlopen_side_effect,
                    return_value=urlopen_return,
                ) as fetch_weather,
            ):
                response = self.client.post(self.url)

            self.assertEqual(response.status_code, 200, response.data)
            self.assertEqual(len(response.data["routes"]), 3)
            self.assertTrue(all(route["thermal"] is None for route in response.data["routes"]))
            self.assertIsNone(response.data["thermal"]["highlighted_route_id"])
            self.assertEqual(response.data["thermal"]["comparison_notice"], notice)
            fetch_routes.assert_called_once()
            self.assertEqual(fetch_weather.call_count, calls)

            # A falha meteorológica não impede consulta nem listagem de entregas.
            self.assertEqual(
                self.client.get(f"/api/deliveries/{self.delivery.pk}/").status_code,
                200,
            )
            self.assertEqual(self.client.get("/api/deliveries/").status_code, 200)

        failures = [
            ("timeout_error", TimeoutError("timed out")),
            ("url_timeout", URLError(socket.timeout("timed out"))),
            ("url_connection_error", URLError(ConnectionRefusedError("refused"))),
        ]
        for name, failure in failures:
            with self.subTest(scenario=name):
                assert_routes_survive(FORECAST_UNAVAILABLE_NOTICE, urlopen_side_effect=failure,
                                      calls=6 if name == "url_connection_error" else 3)

        for code in (500, 503, 429, 403):
            with self.subTest(scenario=f"http_{code}"):
                error = HTTPError(
                    "https://open-meteo.test/v1/forecast", code,
                    "Provider error", {}, None,
                )
                notice = comparison_notice([{429: RATE_LIMIT, 403: ACCESS_DENIED}.get(code, UNAVAILABLE)])
                assert_routes_survive(notice, urlopen_side_effect=error, calls=6 if code == 503 else 3)

        for name, response in (
            ("non_200_status", Response(b'{"hourly": {}}', status_code=204)),
            ("empty_body", Response(b"")),
            ("invalid_json", Response(b"<html>invalid</html>")),
            (
                "missing_hourly",
                None,
            ),
            ("different_point_count", Response(b"[]")),
        ):
            with self.subTest(scenario=name):
                if name == "missing_hourly":
                    def missing_hourly(request, timeout=None):
                        query = parse_qs(urlsplit(request.full_url).query)
                        point_count = len(query["latitude"][0].split(","))
                        return Response(json.dumps([{} for _ in range(point_count)]).encode())
                    assert_routes_survive(INCOMPLETE_NOTICE, urlopen_side_effect=missing_hourly)
                else:
                    notice = (FORECAST_UNAVAILABLE_NOTICE if name == "non_200_status"
                              else INCOMPLETE_NOTICE)
                    assert_routes_survive(notice, urlopen_return=response)

        # Uma temperatura null é uma resposta JSON válida: não gera exceção,
        # mas invalida os indicadores e impede o destaque da rota.
        RouteCache.objects.all().delete()

        def null_temperature_response(request, timeout=None):
            query = parse_qs(urlsplit(request.full_url).query)
            point_count = len(query["latitude"][0].split(","))
            departure = self.departure.astimezone(LOCAL_ZONE)
            times = [
                (departure - timedelta(hours=1) + timedelta(hours=index)).isoformat()
                for index in range(10)
            ]
            payload = [
                {"hourly": {"time": times, "temperature_2m": [None] * len(times)}}
                for _ in range(point_count)
            ]
            return Response(json.dumps(payload).encode())

        with (
            patch("routing.service.compute_routes", return_value=three_routes()) as fetch_routes,
            patch("weather.client.urlopen", side_effect=null_temperature_response) as fetch_weather,
        ):
            response = self.client.post(self.url)

        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(len(response.data["routes"]), 3)
        self.assertTrue(all(route["thermal"] is None for route in response.data["routes"]))
        self.assertIsNone(response.data["thermal"]["highlighted_route_id"])
        self.assertIn("faltam previsões", response.data["thermal"]["comparison_notice"])
        self.assertEqual(fetch_weather.call_count, 3)
        fetch_routes.assert_called_once()
