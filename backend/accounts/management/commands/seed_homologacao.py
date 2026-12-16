"""Contas de demonstração do ambiente de homologação (FT-110).

As senhas vêm de variáveis de ambiente configuradas só no provedor; nada fica no
repositório. Sem as variáveis, o comando não cria nada e o deploy continua.
Com uma senha fora da política (AUTH_PASSWORD_VALIDATORS), o comando falha antes
de gravar qualquer conta (FT-138).
"""
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.db import transaction

from accounts.models import UserProfile
from accounts.password_policy import ensure_valid_password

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
