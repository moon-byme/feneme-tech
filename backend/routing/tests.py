from datetime import timedelta
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import SimpleTestCase, override_settings
from django.utils import timezone
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from catalog.models import City
from deliveries.models import Delivery
from routing.client import RoutesUnavailable, compute_routes
from routing.geometry import decode_polyline, overlap, sample, waypoints
from routing.models import RouteCache
from routing.service import choose, normalize


def encode(points):
    """Fixture sintética: encoder inverso do formato Google."""
    previous = [0, 0]
    parts = []
    for point in points:
        for i, coordinate in enumerate(point):
            scaled = round(coordinate * 100000)
            delta = scaled - previous[i]
            previous[i] = scaled
            value = ~(delta << 1) if delta < 0 else delta << 1
            while value >= 32:
                parts.append(chr((value & 31 | 32) + 63))
                value >>= 5
            parts.append(chr(value + 63))
    return "".join(parts)


ORIGIN = (-7.2307, -35.8817)
DESTINATION = (-8.0476, -34.8770)
PATHS = [
    [ORIGIN, (-7.5, -35.5), DESTINATION],
    [ORIGIN, (-7.0, -35.2), (-7.6, -34.75), DESTINATION],
    [ORIGIN, (-8.15, -35.9), (-8.3, -35.2), DESTINATION],
]


def route(km=200, seconds=7200, points=None, default=True):
    return {"distanceMeters": km * 1000, "duration": f"{seconds}s",
            "routeLabels": ["DEFAULT_ROUTE" if default else "DEFAULT_ROUTE_ALTERNATE"],
            "description": "Rodovia sintética de teste",
            "polyline": {"encodedPolyline": encode(points or PATHS[0])}}


def three_routes():
    return [route(200 + i * 10, 7200 + i * 600, points, i == 0)
            for i, points in enumerate(PATHS)]


class GeometryTests(SimpleTestCase):
    def test_decode_and_sample_long_segment(self):
        points = decode_polyline(encode([(0, 0), (0, 0.1)]))
        self.assertEqual(points, [(0, 0), (0, 0.1)])
        samples = sample(points, 1)
        self.assertGreaterEqual(len(samples), 12)
        self.assertEqual(samples[-1], points[-1])

    def test_overlap_identical_and_disjoint(self):
        a = sample([(0, 0), (0, 0.1)], 1)
        b = sample([(1, 0), (1, 0.1)], 1)
        self.assertEqual(overlap(a, a, 1), 1)
        self.assertEqual(overlap(a, b, 1), 0)

    def test_selection_is_deterministic_and_distinct(self):
        routes = normalize(three_routes(), settings.ROUTE_RULES)
        selected = choose(routes, settings.ROUTE_RULES)
        self.assertEqual(len(selected), 3)
        self.assertEqual(selected, choose(list(reversed(routes)), settings.ROUTE_RULES))
        self.assertEqual(selected[0]["seconds"], 7200)
        for i, a in enumerate(selected):
            for b in selected[i + 1:]:
                self.assertLessEqual(overlap(a["samples"], b["samples"], 1), 0.6)

    def test_selection_fills_provider_alternatives_when_tracings_are_similar(self):
        raw = [
            route(200, 7200, PATHS[0], True),
            route(201, 7300, PATHS[0], False),
            route(202, 7400, PATHS[0], False),
        ]
        selected = choose(normalize(raw, settings.ROUTE_RULES), settings.ROUTE_RULES)
        self.assertEqual(len(selected), 3)

    def test_duration_limit_inclusive_and_long_route_limit(self):
        for km, factor in [(300, 1.5), (301, 1.3)]:
            with self.subTest(km=km):
                raw = [route(km, 1000), route(km, int(1000 * factor), PATHS[1], False),
                       route(km, int(1000 * factor) + 1, PATHS[2], False)]
                self.assertEqual(len(choose(normalize(raw, settings.ROUTE_RULES),
                                            settings.ROUTE_RULES)), 2)

    def test_invalid_polyline(self):
        with self.assertRaises(ValueError):
            decode_polyline("_")


@override_settings(GOOGLE_MAPS_API_KEY="fixture-only-not-a-real-key")
class RoutesIntegrationTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.manager = User.objects.create_user(username="routes_gestor")
        self.manager.profile.role = UserProfile.Role.GESTOR
        self.manager.profile.save()
        self.driver = User.objects.create_user(username="routes_motorista")
        self.origin = City.objects.get(name="Campina Grande", uf="PB")
        self.destination = City.objects.get(name="Recife", uf="PE")
        self.delivery = Delivery.objects.create(
            origin_city=self.origin, destination_city=self.destination,
            cargo_description="Carga fictícia", created_by=self.manager,
            assigned_driver=self.driver,
        )
        self.url = f"/api/deliveries/{self.delivery.pk}/automatic-routes/"
        self.client.force_authenticate(self.manager)

    @patch("routing.service.compute_routes")
    def test_three_routes_and_cache_shared_between_deliveries(self, fetch):
        fetch.return_value = three_routes()
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(len(response.data["routes"]), 3)
        self.assertFalse(response.data["cached"])
        self.assertEqual(response.data["notice"], "")
        self.assertIn("encoded_polyline", response.data["routes"][0])
        second = Delivery.objects.create(
            origin_city=self.origin, destination_city=self.destination,
            cargo_description="Outra carga", created_by=self.manager,
        )
        cached = self.client.post(f"/api/deliveries/{second.pk}/automatic-routes/")
        self.assertTrue(cached.data["cached"])
        self.assertEqual(response.data["routes"], cached.data["routes"])
        fetch.assert_called_once()
        self.assertEqual(RouteCache.objects.count(), 1)

    @patch("routing.service.compute_routes")
    def test_short_and_threshold(self, fetch):
        fetch.return_value = [route(49), route(51, 8000, PATHS[1], False)]
        response = self.client.post(self.url)
        self.assertEqual(len(response.data["routes"]), 1)
        self.assertIn("Trajeto curto", response.data["notice"])
        fetch.assert_called_once()
        RouteCache.objects.all().delete()
        fetch.reset_mock()
        fetch.return_value = [route(50), *three_routes()[1:]]
        response = self.client.post(self.url)
        self.assertEqual(len(response.data["routes"]), 3)
        self.assertNotIn("Trajeto curto", response.data["notice"])

    @patch("routing.service.waypoints", return_value=[(-7.5, -35.5)] * 3)
    @patch("routing.service.compute_routes")
    def test_insufficient_routes_and_bounded_waypoints(self, fetch, via):
        fetch.return_value = [route()]
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["routes"]), 1)
        self.assertEqual(response.data["notice"],
                         "Rota única encontrada; não foi possível comparar alternativas.")
        self.assertEqual(fetch.call_count, 4)
        self.assertIsNone(fetch.call_args_list[0].kwargs["via"])
        self.assertTrue(all(c.kwargs["via"] is not None for c in fetch.call_args_list[1:]))
        cached = RouteCache.objects.get()
        cached.payload["notice"] = "Foram encontradas apenas 1 rotas significativamente diferentes."
        cached.save(update_fields=["payload"])
        response = self.client.post(self.url)
        self.assertTrue(response.data["cached"])
        self.assertEqual(response.data["notice"],
                         "Rota única encontrada; não foi possível comparar alternativas.")
        self.assertEqual(fetch.call_count, 4)

    @patch("routing.service.waypoints", return_value=[(-7.5, -35.5)])
    @patch("routing.service.compute_routes")
    def test_failed_alternative_keeps_direct_routes(self, fetch, via):
        fetch.side_effect = [[route()], RoutesUnavailable("timeout")]
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(len(response.data["routes"]), 1)
        self.assertEqual(
            response.data["notice"],
            "Rota única encontrada; não foi possível comparar alternativas.",
        )

    @patch("routing.service.compute_routes")
    def test_cache_expires_exactly_at_24_hours(self, fetch):
        fetch.return_value = three_routes()
        self.assertEqual(self.client.post(self.url).status_code, 200)
        RouteCache.objects.update(created_at=timezone.now() - timedelta(hours=24))
        self.assertFalse(self.client.post(self.url).data["cached"])
        self.assertEqual(fetch.call_count, 2)

    @patch("routing.service.compute_routes", side_effect=RoutesUnavailable())
    def test_unavailable_preserves_delivery(self, fetch):
        response = self.client.post(self.url)
        self.assertEqual(response.status_code, 503)
        self.assertIn("tente novamente", response.data["detail"])
        self.assertNotIn(settings.GOOGLE_MAPS_API_KEY, str(response.data))
        self.assertEqual(RouteCache.objects.count(), 0)
        self.delivery.refresh_from_db()
        self.assertEqual(self.delivery.status, Delivery.Status.PENDENTE)
        self.assertEqual(self.client.get(f"/api/deliveries/{self.delivery.pk}/").status_code, 200)

    @patch("routing.service.compute_routes")
    def test_permissions_and_missing_cities(self, fetch):
        self.client.force_authenticate(None)
        self.assertEqual(self.client.post(self.url).status_code, 401)
        self.client.force_authenticate(self.driver)
        self.assertEqual(self.client.post(self.url).status_code, 403)
        self.client.force_authenticate(self.manager)
        self.delivery.origin_city = None
        self.delivery.save()
        self.assertEqual(self.client.post(self.url).status_code, 400)
        fetch.assert_not_called()


@override_settings(GOOGLE_MAPS_API_KEY="fixture-only-not-a-real-key")
class RoutesClientTests(SimpleTestCase):
    @patch("routing.client.build_opener")
    def test_provider_failures_are_sanitized(self, opener):
        failures = [TimeoutError("fixture-only-not-a-real-key"),
                    URLError("network failure")]
        failures.extend(HTTPError("https://example.invalid", code, "fixture-only-not-a-real-key", {}, None)
                        for code in (403, 429, 500, 503))
        for failure in failures:
            with self.subTest(failure=type(failure).__name__):
                opener.return_value.open.side_effect = failure
                with self.assertRaises(RoutesUnavailable) as error:
                    compute_routes(ORIGIN, DESTINATION, timeout=2)
                self.assertNotIn(settings.GOOGLE_MAPS_API_KEY, str(error.exception))
