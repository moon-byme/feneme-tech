from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from accounts.models import UserProfile
from accounts.permissions import IsGestor, IsGestorOrMotorista, IsMotorista
from deliveries.models import Delivery, DeliveryStatusHistory
from deliveries.serializers import (
    AssignDriverSerializer,
    DeliverySerializer,
    DeliveryStatusHistorySerializer,
    UpdateDeliveryStatusSerializer,
)

class DeliveryViewSet(viewsets.ModelViewSet):
    serializer_class = DeliverySerializer
    permission_classes = [IsAuthenticated, IsGestor]
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        queryset = Delivery.objects.select_related(
            "assigned_driver", "created_by", "cargo_type"
        )
        try:
            role = self.request.user.profile.role
        except UserProfile.DoesNotExist:
            return queryset.none()
        if role == UserProfile.Role.GESTOR:
            return queryset
        if role == UserProfile.Role.MOTORISTA:
            return queryset.filter(assigned_driver=self.request.user)
        return queryset.none()

    def get_permissions(self):
        if self.action in ("list", "retrieve"):
            return [IsAuthenticated(), IsGestorOrMotorista()]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

    @action(
        detail=True, methods=["post"], url_path="update-status",
        permission_classes=[IsAuthenticated, IsMotorista],
    )
    def update_status(self, request, pk=None):
        with transaction.atomic():
            # Bloqueia somente a entrega, sem joins anuláveis. O vínculo e o
            # estado são relidos sob a trava, inclusive após uma reatribuição.
            delivery = get_object_or_404(
                Delivery.objects.select_for_update(),
                pk=pk, assigned_driver=request.user,
            )
            serializer = UpdateDeliveryStatusSerializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            new_status = serializer.validated_data["status"]
            next_status = {
                Delivery.Status.PENDENTE: Delivery.Status.EM_TRANSPORTE,
                Delivery.Status.EM_TRANSPORTE: Delivery.Status.ENTREGUE,
            }.get(delivery.status)
            if new_status != next_status:
                raise ValidationError({
                    "status": "Transição não permitida. Siga Pendente → Em transporte → Entregue; Entregue é final.",
                })

            previous_status = delivery.status
            delivery.status = new_status
            delivery.save(update_fields=["status", "updated_at"])
            DeliveryStatusHistory.objects.create(
                delivery=delivery, previous_status=previous_status,
                new_status=new_status, changed_by=request.user,
            )
            data = self.get_serializer(delivery).data
        return Response(data, status=status.HTTP_200_OK)

    @action(
        detail=True, methods=["get"], url_path="status-history",
        permission_classes=[IsAuthenticated, IsGestor],
    )
    def status_history(self, request, pk=None):
        """US-13: consulta cronológica dos eventos efetivamente persistidos."""
        delivery = self.get_object()
        events = delivery.status_history.select_related("changed_by").order_by("changed_at", "id")
        return Response({
            "delivery_id": delivery.pk,
            "current_status": delivery.status,
            "history": DeliveryStatusHistorySerializer(events, many=True).data,
        })

    @action(detail=True, methods=["post"], url_path="assign-driver")
    def assign_driver(self, request, pk=None):
        self.get_object()  # 404/permissões antes de qualquer trava
        serializer = AssignDriverSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        driver = serializer.validated_data["driver_id"]
        with transaction.atomic():
            # FT-139: o status é relido sob a trava para não reatribuir uma
            # entrega concluída ao mesmo tempo pelo Motorista.
            delivery = get_object_or_404(Delivery.objects.select_for_update(), pk=pk)
            if delivery.status == Delivery.Status.ENTREGUE:
                raise ValidationError({
                    "driver_id": "Entrega já concluída: o motorista responsável não pode ser alterado.",
                })
            delivery.assigned_driver = driver
            delivery.save(update_fields=["assigned_driver", "updated_at"])
        return Response(
            DeliverySerializer(delivery, context={"request": request}).data,
            status=status.HTTP_200_OK,
        )

