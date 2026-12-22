import logging
from datetime import timedelta

from django.conf import settings
from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from accounts.permissions import IsGestor
from deliveries.models import Delivery
from routing.client import RoutesUnavailable
from routing.service import UNAVAILABLE_NOTICE, add_thermal_comparison, generate


@api_view(["POST"])
@permission_classes([IsAuthenticated, IsGestor])
def automatic_routes(request, pk):
    delivery = get_object_or_404(
        Delivery.objects.select_related(
            "origin_city", "destination_city", "cargo_type",
        ), pk=pk,
    )
    if not delivery.origin_city_id or not delivery.destination_city_id or (
        delivery.origin_city_id == delivery.destination_city_id
    ):
        return Response({"detail": "Revise as cidades de origem e destino da entrega."},
                        status=status.HTTP_400_BAD_REQUEST)
    try:
        payload = generate(delivery.origin_city, delivery.destination_city)
        departure = delivery.departure_at
        now = timezone.now()
        simulation = (
            settings.RENDER_EXTERNAL_HOSTNAME == "feneme-homologacao.onrender.com"
            and delivery.pk in (1, 2, 3)
            and departure is not None and departure < now
            and delivery.cargo_type_id is not None
        )
        if simulation:
            departure = (now + timedelta(days=1)).replace(second=0, microsecond=0)
        payload = add_thermal_comparison(payload, departure, delivery.cargo_type)
        if simulation:
            local = timezone.localtime(departure)
            label = (
                f"Simulação de saída em {local:%d/%m/%Y às %H:%M} (Brasília). "
                "A data cadastrada foi preservada."
            )
            payload["notice"] = f"{label} {payload.get('notice') or ''}".strip()
        return Response(payload)
    except RoutesUnavailable as exc:
        # Categoria fechada, sem traceback, chave, headers ou resposta externa.
        logging.getLogger("feneme.routing").warning("Rotas indisponíveis: %s", exc.reason)
        return Response({"detail": UNAVAILABLE_NOTICE},
                        status=status.HTTP_503_SERVICE_UNAVAILABLE)
