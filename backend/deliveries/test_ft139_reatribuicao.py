"""FT-139: entrega ENTREGUE não troca de motorista (achado A2 da FT-99)."""
from django.contrib.auth import get_user_model
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from deliveries.models import Delivery

User = get_user_model()


class ReatribuicaoConformeStatusTests(APITestCase):
    def make_user(self, username, role):
        user = User.objects.create_user(username=username)
        user.profile.role = role
        user.profile.save(update_fields=["role"])
        return user

    def setUp(self):
        self.gestor = self.make_user("ft139_gestor", UserProfile.Role.GESTOR)
        self.motorista_a = self.make_user("ft139_a", UserProfile.Role.MOTORISTA)
        self.motorista_b = self.make_user("ft139_b", UserProfile.Role.MOTORISTA)
        self.client.force_authenticate(self.gestor)

    def entrega(self, status):
        return Delivery.objects.create(
            origin="Campina Grande", destination="João Pessoa",
            cargo_description="Carga fictícia FT-139", created_by=self.gestor,
            assigned_driver=self.motorista_a, status=status,
        )

    def reatribuir(self, delivery):
        return self.client.post(f"/api/deliveries/{delivery.pk}/assign-driver/",
                                {"driver_id": self.motorista_b.pk}, format="json")

    def test_entrega_entregue_recusa_reatribuicao(self):
        delivery = self.entrega(Delivery.Status.ENTREGUE)
        antes = delivery.updated_at
        response = self.reatribuir(delivery)
        self.assertEqual(response.status_code, 400)
        self.assertIn("concluída", response.data["driver_id"])
        delivery.refresh_from_db()
        self.assertEqual(delivery.assigned_driver_id, self.motorista_a.pk)
        self.assertEqual(delivery.updated_at, antes)

    def test_pendente_e_em_transporte_continuam_reatribuiveis(self):
        for status in (Delivery.Status.PENDENTE, Delivery.Status.EM_TRANSPORTE):
            with self.subTest(status=status):
                delivery = self.entrega(status)
                self.assertEqual(self.reatribuir(delivery).status_code, 200)
                delivery.refresh_from_db()
                self.assertEqual(delivery.assigned_driver_id, self.motorista_b.pk)
                self.assertEqual(delivery.status, status)

    def test_entregue_continua_visivel_para_quem_concluiu(self):
        delivery = self.entrega(Delivery.Status.ENTREGUE)
        self.reatribuir(delivery)
        self.client.force_authenticate(self.motorista_a)
        self.assertEqual(self.client.get(f"/api/deliveries/{delivery.pk}/").status_code, 200)

    def test_motorista_invalido_tem_precedencia_sobre_status(self):
        delivery = self.entrega(Delivery.Status.ENTREGUE)
        response = self.client.post(f"/api/deliveries/{delivery.pk}/assign-driver/",
                                    {"driver_id": 999999}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("não existe", response.data["driver_id"][0])
