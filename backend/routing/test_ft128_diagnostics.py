"""FT-128: diagnóstico seguro de credencial sem acesso à Routes API."""
import io
import json
from unittest.mock import patch
from urllib.error import HTTPError

from django.contrib.auth import get_user_model
from django.test import override_settings
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from catalog.models import City
from deliveries.models import Delivery
from routing.models import RouteCache

SECRET = "fixture-ft128-browser-key"
DETAIL = "fixture-provider-private-detail"


@override_settings(GOOGLE_MAPS_API_KEY=SECRET)
class RoutesDiagnosticTests(APITestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(username="ft128_gestor")
        user.profile.role = UserProfile.Role.GESTOR
        user.profile.save()
        delivery = Delivery.objects.create(
            origin_city=City.objects.get(name="Campina Grande", uf="PB"),
            destination_city=City.objects.get(name="Recife", uf="PE"),
            cargo_description="Carga fictícia",
            created_by=user,
        )
        self.url = f"/api/deliveries/{delivery.pk}/automatic-routes/"
        self.client.force_authenticate(user)

    @patch("routing.client.build_opener")
    def test_http_error_diagnostics_and_public_response_are_sanitized(self, opener):
        for code in (401, 403, 429, 503):
            with self.subTest(code=code):
                provider_body = io.BytesIO(json.dumps({
                    "error": {"message": DETAIL, "status": "PERMISSION_DENIED", "key": SECRET},
                }).encode())
                failure = HTTPError(
                    f"https://example.invalid/?key={SECRET}", code,
                    f"{DETAIL} {SECRET}", {"X-Goog-Api-Key": SECRET}, provider_body,
                )
                opener.return_value.open.side_effect = failure
                with self.assertLogs("feneme.routing", level="WARNING") as logs:
                    response = self.client.post(self.url)
                self.assertEqual(response.status_code, 503)
                self.assertEqual(response.data, {
                    "detail": "Não foi possível obter as rotas agora; tente novamente.",
                })
                captured = "\n".join(logs.output)
                self.assertIn(f"Google Routes API: HTTP {code}", captured)
                if code in (401, 403):
                    self.assertIn("GOOGLE_MAPS_API_KEY", captured)
                    self.assertIn("Routes API", captured)
                self.assertNotIn(SECRET, captured)
                self.assertNotIn(DETAIL, captured)
                self.assertNotIn("example.invalid", captured)
                self.assertNotIn("PERMISSION_DENIED", captured)
                self.assertNotIn(SECRET, response.content.decode())
                self.assertNotIn(DETAIL, response.content.decode())
                self.assertFalse(RouteCache.objects.exists())
                self.assertTrue(provider_body.closed)
