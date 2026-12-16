import logging

from django.shortcuts import get_object_or_404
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
        payload = add_thermal_comparison(
            payload,
            delivery.departure_at,
            delivery.cargo_type.limit_c if delivery.cargo_type_id else None,
        )
        return Response(payload)
    except RoutesUnavailable as exc:
        # Categoria fechada, sem traceback, chave, headers ou resposta externa.
        logging.getLogger("feneme.routing").warning("Rotas indisponíveis: %s", exc.reason)
        return Response({"detail": UNAVAILABLE_NOTICE},
                        status=status.HTTP_503_SERVICE_UNAVAILABLE)
