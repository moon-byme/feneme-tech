"""US-16 / FT-117: tipo de carga e data/hora de saída no cadastro da entrega (RN-09)."""
from datetime import timedelta
from unittest import mock

from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from catalog.models import CargoType, City
from deliveries.models import Delivery
from deliveries.serializers import DEPARTURE_TOO_FAR, DEPARTURE_TOO_SOON

PASSWORD = "SenhaFicticia_123!"


def make_user(username, role):
    user = get_user_model().objects.create_user(username=username, password=PASSWORD)
    user.profile.role = role
    user.profile.save(update_fields=["role"])
    return user


class DeliveryCargoTypeAndDepartureTests(APITestCase):
    url = "/api/deliveries/"

    def setUp(self):
        self.manager = make_user("gestor_ft117", UserProfile.Role.GESTOR)
        self.client.force_authenticate(self.manager)
        self.cargo = CargoType.objects.order_by("position", "id").first()
        self.now = timezone.now()
        patcher = mock.patch("deliveries.serializers.timezone.now", return_value=self.now)
        patcher.start()
        self.addCleanup(patcher.stop)

    def post(self, **overrides):
        payload = {
            "origin_city": City.objects.get(slug="campina-grande").id,
            "destination_city": City.objects.get(slug="recife").id,
            "cargo_description": "Carga fictícia FT-117",
            "cargo_type": self.cargo.id,
            "departure_at": (self.now + timedelta(days=2)).isoformat(),
        }
        payload.update(overrides)
        return self.client.post(self.url, payload, format="json")

    def test_cadastro_completo(self):
        """Cenário: Cadastro completo — saída daqui a 2 dias é gravada com o tipo de carga."""
        departure = self.now + timedelta(days=2)
        response = self.post(departure_at=departure.isoformat())
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        self.assertEqual(response.data["cargo_type"], self.cargo.id)
        self.assertEqual(response.data["cargo_type_name"], self.cargo.name)
        self.assertEqual(response.data["cargo_type_limit_c"], float(self.cargo.limit_c))
        delivery = Delivery.objects.get(pk=response.data["id"])
        self.assertEqual(delivery.cargo_type, self.cargo)
        self.assertEqual(delivery.departure_at, departure)
        listed = self.client.get(self.url).data[0]
        self.assertEqual(listed["cargo_type"], self.cargo.id)
        self.assertEqual(listed["departure_at"], response.data["departure_at"])

    def test_saida_no_passado_ou_muito_proxima_e_rejeitada(self):
        """Cenário: Saída no passado ou muito próxima — exige pelo menos 1 hora à frente."""
        for delta in (timedelta(minutes=30), timedelta(minutes=59), timedelta(hours=-2)):
            with self.subTest(delta=delta):
                response = self.post(departure_at=(self.now + delta).isoformat())
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(response.data["departure_at"], [DEPARTURE_TOO_SOON])
        self.assertFalse(Delivery.objects.exists())

    def test_saida_alem_do_horizonte_e_rejeitada(self):
        """Cenário: Saída além do horizonte — informa o limite de 5 dias."""
        for delta in (timedelta(days=6), timedelta(days=5, minutes=1)):
            with self.subTest(delta=delta):
                response = self.post(departure_at=(self.now + delta).isoformat())
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(response.data["departure_at"], [DEPARTURE_TOO_FAR])
        self.assertFalse(Delivery.objects.exists())

    def test_limites_do_horizonte_sao_aceitos(self):
        """Exatamente agora + 1 h e agora + 5 dias ainda são válidos."""
        for delta in (timedelta(hours=1), timedelta(days=5)):
            with self.subTest(delta=delta):
                response = self.post(departure_at=(self.now + delta).isoformat())
                self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)

    def test_horario_local_de_sao_paulo_e_interpretado_no_fuso(self):
        """O formulário envia o horário com o deslocamento de America/Sao_Paulo."""
        local = timezone.localtime(self.now + timedelta(days=1)).replace(microsecond=0)
        response = self.post(departure_at=local.isoformat())
        self.assertEqual(response.status_code, status.HTTP_201_CREATED, response.data)
        self.assertEqual(Delivery.objects.get().departure_at, local)

    def test_tipo_de_carga_ausente_e_indicado_como_obrigatorio(self):
        """Cenário: Tipo de carga ausente — o campo é indicado como obrigatório."""
        payload_sem_tipo = self.post(cargo_type=None)
        self.assertEqual(payload_sem_tipo.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(set(payload_sem_tipo.data), {"cargo_type"})
        self.assertIn("Selecione o tipo de carga", str(payload_sem_tipo.data["cargo_type"][0]))
        self.assertFalse(Delivery.objects.exists())

    def test_tipo_de_carga_fora_do_catalogo_e_rejeitado(self):
        for value in (999999, "abc"):
            with self.subTest(value=value):
                response = self.post(cargo_type=value)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn("cargo_type", response.data)
        self.assertFalse(Delivery.objects.exists())

    def test_saida_ausente_ou_invalida_e_rejeitada(self):
        for value in (None, "", "amanhã"):
            with self.subTest(value=value):
                response = self.post(departure_at=value)
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(set(response.data), {"departure_at"})
        self.assertFalse(Delivery.objects.exists())

    def test_entrega_anterior_a_us16_continua_listada(self):
        """Entregas antigas, sem tipo nem saída, seguem visíveis com os campos nulos."""
        Delivery.objects.create(
            origin_city=City.objects.get(slug="campina-grande"),
            destination_city=City.objects.get(slug="recife"),
            cargo_description="Legada", created_by=self.manager,
        )
        listed = self.client.get(self.url)
        self.assertEqual(listed.status_code, status.HTTP_200_OK)
        self.assertIsNone(listed.data[0]["cargo_type"])
        self.assertIsNone(listed.data[0]["cargo_type_name"])
        self.assertIsNone(listed.data[0]["departure_at"])

    def test_tipo_de_carga_em_uso_nao_pode_ser_apagado(self):
        self.assertEqual(self.post().status_code, status.HTTP_201_CREATED)
        from django.db.models import ProtectedError
        with self.assertRaises(ProtectedError):
            self.cargo.delete()
