import importlib

from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from deliveries.models import Delivery, RouteAlternative


class LegacyRouteCutoverTests(APITestCase):
    """FT-119: endpoints manuais desligados e dados históricos preservados."""

    def setUp(self):
        User = get_user_model()
        self.manager = User.objects.create_user(username="ft119_cutover_gestor")
        self.manager.profile.role = UserProfile.Role.GESTOR
        self.manager.profile.save()
        self.delivery = Delivery.objects.create(
            origin="Campina Grande - PB",
            destination="Recife - PE",
            cargo_description="Carga legada",
            created_by=self.manager,
        )
        self.client.force_authenticate(self.manager)

    def test_legacy_endpoints_are_not_registered(self):
        url = f"/api/deliveries/{self.delivery.pk}/route-alternatives/"
        get_response = self.client.get(url)
        post_response = self.client.post(
            url, {"distance_km": "190.00", "duration_minutes": 220}, format="json",
        )
        self.assertEqual(get_response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(post_response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertFalse(RouteAlternative.objects.exists())

    def test_archived_records_remain_in_database_but_are_not_exposed_by_delivery_api(self):
        archived_at = timezone.now()
        alternative = RouteAlternative.objects.create(
            delivery=self.delivery,
            distance_km="185.50",
            duration_minutes=210,
            created_by=self.manager,
            is_archived=True,
            archived_at=archived_at,
        )

        detail = self.client.get(f"/api/deliveries/{self.delivery.pk}/")
        self.assertEqual(detail.status_code, status.HTTP_200_OK)
        self.assertNotIn("route_alternatives", detail.data)

        alternative.refresh_from_db()
        self.assertTrue(alternative.is_archived)
        self.assertEqual(alternative.archived_at, archived_at)
        self.assertEqual(alternative.delivery_id, self.delivery.pk)
        self.assertTrue(RouteAlternative.objects.filter(pk=alternative.pk).exists())

    def test_final_data_migration_archives_routes_created_during_transition(self):
        alternative = RouteAlternative.objects.create(
            delivery=self.delivery,
            distance_km="190.00",
            duration_minutes=220,
            created_by=self.manager,
            is_archived=False,
        )
        migration = importlib.import_module(
            "deliveries.migrations.0008_finalizar_corte_trajetos_manuais"
        )

        class HistoricalApps:
            @staticmethod
            def get_model(app_label, model_name):
                if (app_label, model_name) != ("deliveries", "RouteAlternative"):
                    raise LookupError((app_label, model_name))
                return RouteAlternative

        migration.archive_remaining_manual_routes(HistoricalApps(), None)
        alternative.refresh_from_db()
        self.assertTrue(alternative.is_archived)
        self.assertIsNotNone(alternative.archived_at)
        self.assertTrue(RouteAlternative.objects.filter(pk=alternative.pk).exists())
