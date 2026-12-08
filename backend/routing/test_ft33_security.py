"""FT-33 / DA-SEG-JA-01: regressão de segurança da integração Google Routes.

Os cenários usam somente falhas e respostas sintéticas; nenhuma chamada real é feita
à API Google. A verificação percorre cliente, serviço e endpoint HTTP.
"""
import io
import json
import logging
import socket
from unittest.mock import patch
from urllib.error import HTTPError, URLError

from django.contrib.auth import get_user_model
from django.test import override_settings
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from catalog.models import City
from deliveries.models import Delivery
from routing.models import RouteCache


# Chave sintética deliberadamente igual a uma polilinha válida do exemplo oficial.
# Assim, os cenários de segredo em description e encodedPolyline chegam ao filtro
# de segurança de routing.service.normalize antes de qualquer falha de decodificação.
SECRET = "_p~iF~ps|U_ulLnnqC_mqNvxq@"
PROVIDER_DETAIL = "fixture-provider-internal-detail"
VALID_POLYLINE = "_p~iF~ps|U_ulLnnqC_mqNvxq@"


def provider_failures():
    failures = [
        ("timeout", TimeoutError(f"{SECRET} {PROVIDER_DETAIL}")),
        ("socket timeout", socket.timeout(f"{SECRET} {PROVIDER_DETAIL}")),
        ("url error", URLError(f"{SECRET} {PROVIDER_DETAIL}")),
        ("dns error", OSError(f"{SECRET} {PROVIDER_DETAIL}")),
        ("connection reset", ConnectionResetError(f"{SECRET} {PROVIDER_DETAIL}")),
        ("connection refused", ConnectionRefusedError(f"{SECRET} {PROVIDER_DETAIL}")),
    ]
    for code in (400, 401, 403, 404, 408, 409, 413, 429, 500, 502, 503, 504):
        failures.append((
            f"http {code}",
            HTTPError(
                "https://routes.googleapis.com/directions/v2:computeRoutes",
                code,
                f"{SECRET} {PROVIDER_DETAIL}",
                {},
                None,
            ),
        ))
    return failures


def malformed_responses():
    return [
        ("invalid json", b"{not-json"),
        ("invalid utf8", b"\xff\xfe"),
        ("oversized body", b"x" * 2_000_001),
        ("top-level list", json.dumps([]).encode()),
        ("null routes", json.dumps({"routes": None}).encode()),
        ("empty routes", json.dumps({"routes": []}).encode()),
        ("invalid route item", json.dumps({"routes": ["not-an-object"]}).encode()),
        ("invalid route structure", json.dumps({"routes": [{"distanceMeters": 1}]}).encode()),
        ("secret in provider description", json.dumps({"routes": [{"distanceMeters": 1000, "duration": "120s", "description": SECRET, "polyline": {"encodedPolyline": VALID_POLYLINE}}]}).encode()),
        ("secret in provider polyline", json.dumps({"routes": [{"distanceMeters": 1000, "duration": "120s", "description": "Rota sintética", "polyline": {"encodedPolyline": SECRET}}]}).encode()),
    ]


@override_settings(GOOGLE_MAPS_API_KEY=SECRET)
class RoutesSecurityRegressionTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.manager = User.objects.create_user(username="ft33_security_manager")
        self.manager.profile.role = UserProfile.Role.GESTOR
        self.manager.profile.save()
        origin = City.objects.get(name="Campina Grande", uf="PB")
        destination = City.objects.get(name="Recife", uf="PE")
        self.delivery = Delivery.objects.create(
            origin_city=origin,
            destination_city=destination,
            cargo_description="Carga fictícia para regressão de segurança",
            created_by=self.manager,
        )
        self.url = f"/api/deliveries/{self.delivery.pk}/automatic-routes/"
        self.client.force_authenticate(self.manager)
        RouteCache.objects.all().delete()

    def test_provider_failures_never_leak_secrets_or_internal_details(self):
        """Falhas de transporte/HTTP são convertidas em resposta pública genérica."""
        logger = logging.getLogger()
        stream = io.StringIO()
        handler = logging.StreamHandler(stream)
        previous_level = logger.level
        logger.setLevel(logging.DEBUG)
        logger.addHandler(handler)
        try:
            with patch("routing.client.build_opener") as build_opener:
                for name, failure in provider_failures():
                    with self.subTest(scenario=name):
                        RouteCache.objects.all().delete()
                        build_opener.return_value.open.side_effect = failure
                        response = self.client.post(self.url)
                        self.assertEqual(response.status_code, 503, response.data)
                        public_body = json.dumps(response.data, ensure_ascii=False)
                        self.assertNotIn(SECRET, public_body)
                        self.assertNotIn(PROVIDER_DETAIL, public_body)
                        self.assertEqual(
                            response.data["detail"],
                            "Não foi possível obter as rotas agora; tente novamente.",
                        )
                        self.delivery.refresh_from_db()
                        self.assertEqual(self.delivery.status, Delivery.Status.PENDENTE)
            handler.flush()
            logs = stream.getvalue()
            self.assertNotIn(SECRET, logs)
            self.assertNotIn(PROVIDER_DETAIL, logs)
        finally:
            logger.removeHandler(handler)
            logger.setLevel(previous_level)

    def test_malformed_provider_responses_never_leak_payload_or_key(self):
        """JSON inválido, truncado ou estruturalmente inesperado não chega ao cliente."""
        logger = logging.getLogger()
        stream = io.StringIO()
        handler = logging.StreamHandler(stream)
        previous_level = logger.level
        logger.setLevel(logging.DEBUG)
        logger.addHandler(handler)
        try:
            with patch("routing.client.build_opener") as build_opener:
                for name, body in malformed_responses():
                    with self.subTest(scenario=name):
                        # Cada cenário precisa exercitar o provedor, nunca reutilizar
                        # uma resposta 200 gravada no RouteCache por outro subteste.
                        RouteCache.objects.all().delete()
                        response_context = build_opener.return_value.open.return_value
                        response_context.__enter__.return_value.read.return_value = body
                        build_opener.return_value.open.side_effect = None
                        response = self.client.post(self.url)
                        self.assertEqual(response.status_code, 503, response.data)
                        public_body = json.dumps(response.data, ensure_ascii=False)
                        self.assertNotIn(SECRET, public_body)
                        self.assertNotIn(PROVIDER_DETAIL, public_body)
                        self.assertEqual(
                            response.data["detail"],
                            "Não foi possível obter as rotas agora; tente novamente.",
                        )
                        self.delivery.refresh_from_db()
                        self.assertEqual(self.delivery.status, Delivery.Status.PENDENTE)
            handler.flush()
            logs = stream.getvalue()
            self.assertNotIn(SECRET, logs)
            self.assertNotIn(PROVIDER_DETAIL, logs)
        finally:
            logger.removeHandler(handler)
            logger.setLevel(previous_level)
