from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from accounts.management.commands.seed_homologacao import completar_entregas_demo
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
