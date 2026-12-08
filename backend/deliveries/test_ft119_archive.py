from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from deliveries.models import Delivery, RouteAlternative


class LegacyRouteArchivePreparationTests(APITestCase):
    """FT-119: o legado é preservado enquanto o mapa automático não está pronto."""

    def setUp(self):
        User = get_user_model()
        self.manager = User.objects.create_user(username="ft119_gestor")
        self.manager.profile.role = UserProfile.Role.GESTOR
        self.manager.profile.save()
        self.delivery = Delivery.objects.create(
            origin="Campina Grande - PB",
            destination="Recife - PE",
            cargo_description="Carga legada",
            created_by=self.manager,
        )
        self.client.force_authenticate(self.manager)

    def test_archived_legacy_route_keeps_record_and_delivery_relationship(self):
        archived_at = timezone.now()
        alternative = RouteAlternative.objects.create(
            delivery=self.delivery,
            distance_km="185.50",
            duration_minutes=210,
            created_by=self.manager,
            is_archived=True,
            archived_at=archived_at,
        )

        alternative.refresh_from_db()
        self.assertTrue(alternative.is_archived)
        self.assertEqual(alternative.archived_at, archived_at)
        self.assertEqual(alternative.delivery_id, self.delivery.pk)
        self.assertEqual(RouteAlternative.objects.count(), 1)

        listed = self.client.get(
            f"/api/deliveries/{self.delivery.pk}/route-alternatives/"
        )
        self.assertEqual(listed.status_code, 200)
        self.assertEqual([item["id"] for item in listed.data], [alternative.pk])

        detail = self.client.get(f"/api/deliveries/{self.delivery.pk}/")
        self.assertEqual(detail.status_code, 200)
        self.assertEqual(
            [item["id"] for item in detail.data["route_alternatives"]],
            [alternative.pk],
        )

    def test_manual_flow_remains_available_until_automatic_map_cutover(self):
        response = self.client.post(
            f"/api/deliveries/{self.delivery.pk}/route-alternatives/",
            {"distance_km": "190.00", "duration_minutes": 220},
            format="json",
        )
        self.assertEqual(response.status_code, 201, response.data)
        self.assertEqual(self.delivery.route_alternatives.count(), 1)
        created = self.delivery.route_alternatives.get()
        self.assertFalse(created.is_archived)
        self.assertIsNone(created.archived_at)
