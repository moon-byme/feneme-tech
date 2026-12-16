"""FT-121 / CT-40: falhas simuladas no transporte real do cliente HTTP.

Nenhum teste chama Google, usa credencial real ou depende da rede.
"""
import json
from http.client import IncompleteRead
from threading import Event
from time import monotonic
from unittest.mock import MagicMock, patch
from urllib.error import HTTPError, URLError

from django.conf import settings
from django.contrib.auth import get_user_model
from django.test import override_settings
from django.utils import timezone
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from catalog.models import City
from deliveries.models import Delivery, DeliveryStatusHistory
from routing.models import RouteCache
from routing.tests import three_routes

SECRET = "ft121-fictitious-secret-for-tests"
NOTICE = "Não foi possível obter as rotas agora; tente novamente."


@override_settings(GOOGLE_MAPS_API_KEY=SECRET)
class RoutesReliabilityTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.manager = User.objects.create_user(username="ft121_gestor")
        self.manager.profile.role = UserProfile.Role.GESTOR
        self.manager.profile.save()
        self.driver = User.objects.create_user(username="ft121_motorista")
        self.origin = City.objects.get(name="Campina Grande", uf="PB")
        self.destination = City.objects.get(name="Recife", uf="PE")
        self.delivery = Delivery.objects.create(
            origin_city=self.origin, destination_city=self.destination,
            cargo_description="Carga de teste", created_by=self.manager,
            assigned_driver=self.driver,
        )
        self.detail = f"/api/deliveries/{self.delivery.pk}/"
        self.url = self.detail + "automatic-routes/"
        self.client.force_authenticate(self.manager)

    def assert_failure(self, reason):
        start = monotonic()
        with self.assertLogs("feneme.routing", level="WARNING") as logs:
            response = self.client.post(self.url)
        elapsed = monotonic() - start
        self.assertLessEqual(elapsed, 10, f"Resposta em {elapsed:.3f}s")
        self.assertEqual(response.status_code, 503, response.data)
        self.assertEqual(response.data, {"detail": NOTICE})
        self.assertNotIn(SECRET, response.content.decode())
        self.assertNotIn(SECRET, "\n".join(logs.output))
        self.assertIn(f"Rotas indisponíveis: {reason}", "\n".join(logs.output))
        return elapsed

    @patch("routing.client.build_opener")
    def test_required_failures_no_cache_and_other_flows_remain_available(self, opener):
        cases = [
            ("timeout", TimeoutError(SECRET)),
            ("upstream", HTTPError("https://example.invalid", 500, SECRET, {}, None)),
            ("quota", HTTPError("https://example.invalid", 429, SECRET, {}, None)),
            ("forbidden", HTTPError("https://example.invalid", 403, SECRET, {}, None)),
        ]
        for reason, failure in cases:
            with self.subTest(reason=reason):
                opener.return_value.open.side_effect = failure
                self.assert_failure(reason)
                self.assertFalse(RouteCache.objects.exists())
                self.assertEqual(self.client.get(self.detail).status_code, 200)
                self.assertEqual(self.client.get("/api/deliveries/").status_code, 200)
        # A falha externa não impede atribuição, status e histórico persistido.
        self.assertEqual(self.client.post(self.detail + "assign-driver/",
                                         {"driver_id": self.driver.pk}).status_code, 200)
        self.client.force_authenticate(self.driver)
        response = self.client.post(self.detail + "update-status/", {"status": "EM_TRANSPORTE"})
        self.assertEqual(response.status_code, 200, response.data)
        self.client.force_authenticate(self.manager)
        history = self.client.get(self.detail + "status-history/")
        self.assertEqual(history.status_code, 200)
        self.assertEqual(history.data["current_status"], "EM_TRANSPORTE")
        self.assertEqual(len(history.data["history"]), 1)
        self.assertEqual(DeliveryStatusHistory.objects.filter(delivery=self.delivery).count(), 1)

    @patch("routing.client.build_opener")
    def test_valid_cache_serves_during_outage_expired_cache_is_not_used(self, opener):
        http = MagicMock()
        http.__enter__.return_value.read.return_value = json.dumps({"routes": three_routes()}).encode()
        opener.return_value.open.return_value = http
        original = self.client.post(self.url)
        self.assertEqual(original.status_code, 200, original.data)
        self.assertFalse(original.data["cached"])
        opener.return_value.open.side_effect = HTTPError("https://example.invalid", 429, SECRET, {}, None)
        opener.return_value.open.reset_mock()
        start = monotonic()
        cached = self.client.post(self.url)
        self.assertLessEqual(monotonic() - start, 10)
        self.assertEqual(cached.status_code, 200)
        self.assertTrue(cached.data["cached"])
        self.assertEqual(cached.data["routes"], original.data["routes"])
        self.assertNotIn(SECRET, cached.content.decode())
        opener.return_value.open.assert_not_called()
        from datetime import timedelta
        RouteCache.objects.update(created_at=timezone.now() - timedelta(hours=24))
        self.assert_failure("quota")
        opener.return_value.open.assert_called_once()

    @patch("routing.client.build_opener")
    def test_blocked_transport_cannot_hold_request_past_timeout(self, opener):
        started, release, finished = Event(), Event(), Event()

        def blocked(*args, **kwargs):
            started.set()
            try:
                release.wait(12)
                raise TimeoutError(SECRET)
            finally:
                finished.set()

        opener.return_value.open.side_effect = blocked
        rules = {**settings.ROUTE_RULES, "request_timeout": 0.15, "total_budget_seconds": 0.5}
        try:
            with override_settings(ROUTE_RULES=rules):
                elapsed = self.assert_failure("timeout")
                self.assertTrue(started.is_set())
                self.assertFalse(finished.is_set(), "O transporte deveria continuar bloqueado")
                self.assertLess(elapsed, 2)
        finally:
            release.set()
            self.assertTrue(finished.wait(2))

    @patch("routing.client.build_opener")
    def test_invalid_response_and_network_failures(self, opener):
        http = MagicMock()
        http.__enter__.return_value.read.return_value = b"{invalid-json"
        opener.return_value.open.return_value = http
        self.assert_failure("invalid_response")
        opener.return_value.open.side_effect = URLError(SECRET)
        self.assert_failure("network")

    @patch("routing.client.build_opener")
    def test_missing_key_does_not_make_external_request(self, opener):
        with override_settings(GOOGLE_MAPS_API_KEY=""):
            self.assert_failure("missing_key")
        opener.assert_not_called()

    @patch("routing.client.build_opener")
    def test_failure_on_additional_waypoint_is_isolated(self, opener):
        http = MagicMock()
        http.__enter__.return_value.read.return_value = json.dumps({"routes": three_routes()[:1]}).encode()
        opener.return_value.open.side_effect = [http, HTTPError("https://example.invalid", 503, SECRET, {}, None)]
        with patch("routing.service.waypoints", return_value=[(-7.5, -35.5)]):
            with self.assertLogs("feneme.routing", level="WARNING") as logs:
                response = self.client.post(self.url)
        self.assertEqual(response.status_code, 200, response.data)
        self.assertEqual(len(response.data["routes"]), 1)
        self.assertEqual(
            response.data["notice"],
            "Rota única encontrada; não foi possível comparar alternativas.",
        )
        self.assertIn("Rota alternativa indisponível: upstream", "\n".join(logs.output))
        self.assertNotIn(SECRET, response.content.decode())
        self.assertNotIn(SECRET, "\n".join(logs.output))
        self.assertTrue(RouteCache.objects.exists())

    @patch("routing.client.build_opener")
    def test_saturated_transport_rejects_without_waiting(self, opener):
        with patch("routing.client._transport_slots") as slots:
            slots.acquire.return_value = False
            self.assert_failure("busy")
            slots.acquire.assert_called_once_with(blocking=False)
            slots.release.assert_not_called()
        opener.assert_not_called()

    @patch("routing.client.build_opener")
    def test_truncated_response_is_sanitized(self, opener):
        http = MagicMock()
        http.__enter__.return_value.read.side_effect = IncompleteRead(SECRET.encode(), 100)
        opener.return_value.open.return_value = http
        self.assert_failure("network")
        self.assertFalse(RouteCache.objects.exists())

    @patch("routing.client.build_opener")
    def test_blocked_body_read_cannot_hold_request_past_timeout(self, opener):
        started, release, finished = Event(), Event(), Event()

        def blocked_read(*args, **kwargs):
            started.set()
            try:
                release.wait(12)
                raise IncompleteRead(SECRET.encode(), 100)
            finally:
                finished.set()

        http = MagicMock()
        http.__enter__.return_value.read.side_effect = blocked_read
        opener.return_value.open.return_value = http
        rules = {**settings.ROUTE_RULES, "request_timeout": 0.15, "total_budget_seconds": 0.5}
        try:
            with override_settings(ROUTE_RULES=rules):
                elapsed = self.assert_failure("timeout")
                self.assertTrue(started.is_set())
                self.assertFalse(finished.is_set())
                self.assertLess(elapsed, 2)
        finally:
            release.set()
            self.assertTrue(finished.wait(2))
