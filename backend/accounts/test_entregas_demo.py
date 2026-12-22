from datetime import timedelta
from io import StringIO
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase
from django.utils import timezone

from accounts.management.commands.seed_homologacao import (
    completar_entregas_demo,
    renovar_saidas_vencidas,
)
from deliveries.models import Delivery


class EntregasDemoTests(TestCase):
    def test_completa_apenas_as_tres_entregas_uma_vez(self):
        user = get_user_model().objects.create(username="demo")
        for pk, status in enumerate([*Delivery.Status.values, Delivery.Status.PENDENTE], 1):
            Delivery.objects.create(pk=pk, created_by=user, status=status)
        completar_entregas_demo()
        rows = Delivery.objects.order_by("pk").values_list("cargo_type_id", "departure_at")
        before = list(rows)
        self.assertTrue(all(tipo and data for tipo, data in before[:3]))
        self.assertGreater(before[0][1], timezone.now())
        self.assertTrue(all(data <= timezone.now() for _, data in before[1:3]))
        self.assertEqual(before[3], (None, None))
        completar_entregas_demo()
        self.assertEqual(before, list(rows.all()))

    def test_renova_somente_pendentes_com_saida_vencida(self):
        user = get_user_model().objects.create(username="demo")
        agora = timezone.now()

        def criar(status, saida):
            return Delivery.objects.create(created_by=user, status=status, departure_at=saida)

        pendente = Delivery.Status.PENDENTE
        vencidas = [criar(pendente, agora - delta) for delta in (
            timedelta(minutes=1), timedelta(days=1), timedelta(days=20, hours=5))]
        intactas = [
            criar(pendente, agora + timedelta(days=1)),
            criar(pendente, None),
            criar(Delivery.Status.EM_TRANSPORTE, agora - timedelta(days=2)),
            criar(Delivery.Status.ENTREGUE, agora - timedelta(days=2)),
        ]

        self.assertEqual(renovar_saidas_vencidas(), 3)
        for entrega in vencidas:
            original = entrega.departure_at
            entrega.refresh_from_db()
            self.assertGreater(entrega.departure_at, agora + timedelta(days=2) - timedelta(minutes=1))
            self.assertLessEqual(entrega.departure_at, agora + timedelta(days=3, minutes=1))
            self.assertEqual(timezone.localtime(entrega.departure_at).time(),
                             timezone.localtime(original).time())
        for entrega in intactas:
            original = entrega.departure_at
            entrega.refresh_from_db()
            self.assertEqual(entrega.departure_at, original)
        self.assertEqual(renovar_saidas_vencidas(), 0)

    def test_comando_nao_altera_datas_fora_da_homologacao(self):
        user = get_user_model().objects.create(username="demo")
        saida = timezone.now() - timedelta(days=3)
        entrega = Delivery.objects.create(created_by=user, departure_at=saida)
        senhas = {"HOMOLOG_GESTOR_PASSWORD": "Senha-Teste-9517",
                  "HOMOLOG_MOTORISTA_PASSWORD": "Senha-Teste-7531"}
        for host, renova in (("outro.onrender.com", False),
                             ("feneme-homologacao.onrender.com", True)):
            with self.subTest(host=host), patch.dict(
                    "os.environ", {**senhas, "RENDER_EXTERNAL_HOSTNAME": host}):
                call_command("seed_homologacao", stdout=StringIO())
                entrega.refresh_from_db()
                self.assertEqual(entrega.departure_at > timezone.now(), renova)
