"""Dados válidos da US-16 (FT-117) para os testes que cadastram entregas pela API."""
from datetime import timedelta

from django.utils import timezone

from catalog.models import CargoType


def valid_departure(**delta):
    """Saída dentro do horizonte da RN-09; padrão: daqui a 2 dias."""
    return (timezone.now() + (timedelta(**delta) if delta else timedelta(days=2))).isoformat()


def cargo_and_departure():
    return {"cargo_type": CargoType.objects.order_by("position", "id").first().id,
            "departure_at": valid_departure()}
