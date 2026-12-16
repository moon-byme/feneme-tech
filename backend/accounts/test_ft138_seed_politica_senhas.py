"""FT-138: comandos de provisionamento aplicam a política de senhas (achado A1 da FT-99)."""
import os
from io import StringIO
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase, override_settings

from accounts.models import UserProfile

User = get_user_model()
VALIDA_G = "Laranja-Ponte-Ft138!"
VALIDA_M = "Caju-Estrada-Ft138!"


class SeedHomologacaoPoliticaTests(TestCase):
    def run_seed(self, gestor, motorista):
        env = {"HOMOLOG_GESTOR_PASSWORD": gestor, "HOMOLOG_MOTORISTA_PASSWORD": motorista}
        with mock.patch.dict(os.environ, env):
            call_command("seed_homologacao", stdout=StringIO())

    def test_senha_fraca_comum_numerica_ou_parecida_e_recusada_sem_criar_conta(self):
        for fraca in ("123", "password", "12345678901", "gestor_demo1"):
            with self.subTest(senha=fraca):
                with self.assertRaises(CommandError) as ctx:
                    self.run_seed(fraca, VALIDA_M)
                self.assertIn("HOMOLOG_GESTOR_PASSWORD", str(ctx.exception))
                self.assertNotIn(fraca, str(ctx.exception).split(":", 1)[0])
                self.assertFalse(User.objects.filter(username__endswith="_demo").exists())

    def test_uma_senha_recusada_nao_grava_a_outra_conta(self):
        with self.assertRaises(CommandError):
            self.run_seed(VALIDA_G, "123")
        self.assertFalse(User.objects.filter(username__endswith="_demo").exists())

    def test_conta_existente_mantem_senha_anterior_quando_nova_e_fraca(self):
        self.run_seed(VALIDA_G, VALIDA_M)
        with self.assertRaises(CommandError):
            self.run_seed("123", VALIDA_M)
        gestor = User.objects.get(username="gestor_demo")
        self.assertTrue(gestor.check_password(VALIDA_G))
        self.assertFalse(gestor.check_password("123"))

    def test_senhas_validas_criam_contas_com_perfil_correto(self):
        self.run_seed(VALIDA_G, VALIDA_M)
        self.assertEqual(User.objects.get(username="gestor_demo").profile.role, UserProfile.Role.GESTOR)
        self.assertEqual(User.objects.get(username="motorista_demo").profile.role,
                         UserProfile.Role.MOTORISTA)

    def test_mensagem_nao_ecoa_a_senha(self):
        with self.assertRaises(CommandError) as ctx:
            self.run_seed("qwerty123", VALIDA_M)
        self.assertNotIn("qwerty123", str(ctx.exception))


@override_settings(DEBUG=True)
class SeedE2EPoliticaTests(TestCase):
    def test_senha_fraca_recusada(self):
        with mock.patch.dict(os.environ, {"E2E_PASSWORD": "123"}):
            with self.assertRaises(CommandError):
                call_command("seed_e2e_users", stdout=StringIO())
        self.assertFalse(User.objects.filter(username__endswith="_e2e").exists())

    def test_senha_do_ci_continua_aceita(self):
        with mock.patch.dict(os.environ, {"E2E_PASSWORD": "feneme-e2e-ci-only"}):
            call_command("seed_e2e_users", stdout=StringIO())
        self.assertEqual(User.objects.filter(username__endswith="_e2e").count(), 3)
