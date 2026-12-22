"""Contas de demonstração do ambiente de homologação (FT-110).

As senhas vêm de variáveis de ambiente configuradas só no provedor; nada fica no
repositório. Sem as variáveis, o comando não cria nada e o deploy continua.
Com uma senha fora da política (AUTH_PASSWORD_VALIDATORS), o comando falha antes
de gravar qualquer conta (FT-138).
"""
import os
from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils import timezone

from accounts.models import UserProfile
from accounts.password_policy import ensure_valid_password
from catalog.models import CargoType
from deliveries.models import Delivery


@transaction.atomic
def completar_entregas_demo():
    tipos = {1: "Tomate (maduro-verde)", 2: "Bovinos zebuínos", 3: "Tomate (maduro-verde)"}
    for entrega in Delivery.objects.select_for_update().filter(pk__in=tipos):
        campos = {}
        if entrega.cargo_type_id is None:
            campos["cargo_type"] = CargoType.objects.get(name=tipos[entrega.pk])
        if entrega.departure_at is None:
            if entrega.status == Delivery.Status.PENDENTE:
                saida = timezone.now() + timedelta(hours=2 + entrega.pk)
            else:
                inicio = entrega.status_history.filter(new_status=Delivery.Status.EM_TRANSPORTE).first()
                saida = inicio.changed_at if inicio else entrega.created_at + (entrega.updated_at - entrega.created_at) / 2
            campos["departure_at"] = saida
        if campos:
            Delivery.objects.filter(pk=entrega.pk).update(**campos)


def renovar_saidas_vencidas():
    """Mantém as entregas pendentes da homologação dentro da previsão do tempo.

    A previsão horária cobre só hoje e os próximos 6 dias, então uma saída vencida
    deixa a entrega sem comparação térmica. Entregas em transporte ou entregues não
    mudam: a saída delas precisa continuar coerente com o histórico de status.
    """
    agora = timezone.now()
    vencidas = Delivery.objects.select_for_update().filter(
        status=Delivery.Status.PENDENTE, departure_at__lt=agora,
    )
    with transaction.atomic():
        total = 0
        for entrega in vencidas:
            # Preserva o horário do dia e cai entre 2 e 3 dias à frente.
            dias = (agora - entrega.departure_at).days + 3
            Delivery.objects.filter(pk=entrega.pk).update(
                departure_at=entrega.departure_at + timedelta(days=dias),
            )
            total += 1
    return total


DEMO_ACCOUNTS = (
    ("gestor_demo", UserProfile.Role.GESTOR, "HOMOLOG_GESTOR_PASSWORD"),
    ("motorista_demo", UserProfile.Role.MOTORISTA, "HOMOLOG_MOTORISTA_PASSWORD"),
)


class Command(BaseCommand):
    help = "Cria ou atualiza as contas de demonstração da homologação a partir de variáveis de ambiente."

    def handle(self, *args, **options):
        User = get_user_model()
        accounts = []
        for username, role, variable in DEMO_ACCOUNTS:
            password = os.getenv(variable, "")
            if not password:
                self.stdout.write(self.style.WARNING(f"{variable} não definida; conta '{username}' ignorada."))
                continue
            # Valida todas antes de gravar: nenhuma conta muda se uma senha for recusada.
            ensure_valid_password(password, username, origin=variable)
            accounts.append((username, role, password))

        with transaction.atomic():
            for username, role, password in accounts:
                user, created = User.objects.get_or_create(username=username)
                user.set_password(password)
                user.save()
                profile, _ = UserProfile.objects.get_or_create(user=user)
                profile.role = role
                profile.save(update_fields=["role"])
                action = "criada" if created else "atualizada"
                self.stdout.write(self.style.SUCCESS(f"Conta '{username}' {action} com perfil {role}."))

        if accounts and os.getenv("RENDER_EXTERNAL_HOSTNAME") == "feneme-homologacao.onrender.com":
            completar_entregas_demo()
            renovadas = renovar_saidas_vencidas()
            self.stdout.write(f"Saídas vencidas renovadas em entregas pendentes: {renovadas}.")
