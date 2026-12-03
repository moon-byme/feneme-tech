from datetime import timedelta
from decimal import Decimal

from django.utils import timezone
from rest_framework import serializers
from accounts.models import UserProfile
from catalog.models import CargoType, City
from deliveries.models import Delivery, DeliveryStatusHistory, RouteAlternative

# US-14 (FT-113): origem e destino só por cidade da lista fechada.
CITY_ERRORS = {
    field: {
        "required": f"Selecione a cidade de {label} na lista.",
        "null": f"Selecione a cidade de {label} na lista.",
        "does_not_exist": "Cidade inexistente. Selecione uma cidade da lista.",
        "incorrect_type": "Cidade inválida. Selecione uma cidade da lista.",
    }
    for field, label in (("origin", "origem"), ("destination", "destino"))
}

# US-16 (FT-117) / RN-09: horizonte da data e hora de saída. O máximo de 5 dias
# deixa margem para rotas de até 2 dias dentro dos 7 dias de previsão horária
# da Open-Meteo. Os dois limites são relativos ao momento do cadastro.
DEPARTURE_MIN_ADVANCE = timedelta(hours=1)
DEPARTURE_MAX_ADVANCE = timedelta(days=5)
DEPARTURE_REQUIRED = "Informe a data e a hora de saída."
DEPARTURE_TOO_SOON = "A saída deve ser pelo menos 1 hora à frente do horário atual."
DEPARTURE_TOO_FAR = "A saída deve ser em no máximo 5 dias a partir de agora."
CARGO_TYPE_ERRORS = {
    "required": "Selecione o tipo de carga no catálogo.",
    "null": "Selecione o tipo de carga no catálogo.",
    "does_not_exist": "Tipo de carga inexistente. Selecione um tipo do catálogo.",
    "incorrect_type": "Tipo de carga inválido. Selecione um tipo do catálogo.",
}

# Limites de sanidade para valores digitados manualmente (US-06 / FT-46).
MAX_DISTANCE_KM = Decimal("5000")
MAX_DURATION_MINUTES = 7 * 24 * 60


class RouteAlternativeSerializer(serializers.ModelSerializer):
    distance_km = serializers.DecimalField(
        max_digits=7,
        decimal_places=2,
        min_value=Decimal("0.01"),
        max_value=MAX_DISTANCE_KM,
        coerce_to_string=False,
        error_messages={
            "required": "Informe a distância estimada em km.",
            "null": "Informe a distância estimada em km.",
            "invalid": "Informe a distância como um número em km (ex.: 125,5).",
            "min_value": "A distância deve ser maior que zero.",
            "max_value": f"A distância deve ser de no máximo {MAX_DISTANCE_KM} km.",
            "max_decimal_places": "Use no máximo duas casas decimais na distância.",
            "max_digits": f"A distância deve ser de no máximo {MAX_DISTANCE_KM} km.",
            "max_whole_digits": f"A distância deve ser de no máximo {MAX_DISTANCE_KM} km.",
        },
    )
    duration_minutes = serializers.IntegerField(
        min_value=1,
        max_value=MAX_DURATION_MINUTES,
        error_messages={
            "required": "Informe a duração estimada em minutos.",
            "null": "Informe a duração estimada em minutos.",
            "invalid": "Informe a duração como um número inteiro de minutos.",
            "min_value": "A duração deve ser de pelo menos 1 minuto.",
            "max_value": f"A duração deve ser de no máximo {MAX_DURATION_MINUTES} minutos (7 dias).",
        },
    )

    class Meta:
        model = RouteAlternative
        fields = ["id", "delivery", "distance_km", "duration_minutes", "created_at"]
        read_only_fields = ["id", "delivery", "created_at"]


class DeliverySerializer(serializers.ModelSerializer):
    assigned_driver_username = serializers.CharField(
        source="assigned_driver.username", read_only=True, default=None
    )
    created_by_username = serializers.CharField(
        source="created_by.username", read_only=True
    )
    route_alternatives = RouteAlternativeSerializer(many=True, read_only=True)
    origin_city = serializers.PrimaryKeyRelatedField(
        queryset=City.objects.all(), error_messages=CITY_ERRORS["origin"],
    )
    destination_city = serializers.PrimaryKeyRelatedField(
        queryset=City.objects.all(), error_messages=CITY_ERRORS["destination"],
    )
    needs_review = serializers.BooleanField(read_only=True)
    cargo_type = serializers.PrimaryKeyRelatedField(
        queryset=CargoType.objects.all(), error_messages=CARGO_TYPE_ERRORS,
    )
    cargo_type_name = serializers.CharField(source="cargo_type.name", read_only=True, default=None)
    cargo_type_limit_c = serializers.DecimalField(
        source="cargo_type.limit_c", max_digits=4, decimal_places=1,
        coerce_to_string=False, read_only=True, default=None,
    )
    departure_at = serializers.DateTimeField(
        error_messages={
            "required": DEPARTURE_REQUIRED,
            "null": DEPARTURE_REQUIRED,
            "invalid": "Data e hora de saída inválidas.",
        },
    )

    class Meta:
        model = Delivery
        fields = [
            "id", "origin", "destination", "origin_city", "destination_city",
            "needs_review", "cargo_description",
            "cargo_type", "cargo_type_name", "cargo_type_limit_c", "departure_at",
            "assigned_driver", "assigned_driver_username",
            "created_by_username", "status", "route_alternatives",
            "created_at", "updated_at",
        ]
        read_only_fields = [
            "id", "origin", "destination", "assigned_driver", "assigned_driver_username",
            "created_by_username", "status", "route_alternatives",
            "created_at", "updated_at",
        ]

    def validate(self, attrs):
        origin = attrs.get("origin_city", getattr(self.instance, "origin_city", None))
        destination = attrs.get("destination_city", getattr(self.instance, "destination_city", None))
        if origin and destination and origin == destination:
            raise serializers.ValidationError(
                {"destination_city": ["O destino deve ser diferente da origem."]}
            )
        return attrs

    def validate_departure_at(self, value):
        now = timezone.now()
        if value < now + DEPARTURE_MIN_ADVANCE:
            raise serializers.ValidationError(DEPARTURE_TOO_SOON)
        if value > now + DEPARTURE_MAX_ADVANCE:
            raise serializers.ValidationError(DEPARTURE_TOO_FAR)
        return value

    def validate_cargo_description(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Informe a descrição da carga.")
        return value

class DeliveryStatusHistorySerializer(serializers.ModelSerializer):
    """Exposição somente leitura dos eventos gravados pela FT-48."""

    changed_by_username = serializers.CharField(source="changed_by.username", read_only=True)

    class Meta:
        model = DeliveryStatusHistory
        fields = ["id", "previous_status", "new_status", "changed_by_username", "changed_at"]
        read_only_fields = fields


class UpdateDeliveryStatusSerializer(serializers.Serializer):
    status = serializers.ChoiceField(
        choices=Delivery.Status.choices,
        error_messages={
            "required": "Informe o novo status da entrega.",
            "null": "Informe o novo status da entrega.",
            "invalid_choice": "Status inválido. Use PENDENTE, EM_TRANSPORTE ou ENTREGUE.",
        },
    )


class AssignDriverSerializer(serializers.Serializer):
    driver_id = serializers.IntegerField(min_value=1)

    def validate_driver_id(self, value):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        try:
            driver = User.objects.select_related("profile").get(pk=value, is_active=True)
        except User.DoesNotExist:
            raise serializers.ValidationError("O usuário informado não existe ou está inativo.")
        try:
            if driver.profile.role != UserProfile.Role.MOTORISTA:
                raise serializers.ValidationError("O usuário selecionado não possui perfil Motorista.")
        except UserProfile.DoesNotExist:
            raise serializers.ValidationError("O usuário selecionado não possui perfil Motorista.")
        return driver
