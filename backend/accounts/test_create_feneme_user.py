"""FT-96: política de senhas no provisionamento administrativo."""
from io import StringIO
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase

from accounts.models import UserProfile


class CreateFenemeUserTests(TestCase):
    command = "create_feneme_user"
    getpass_path = "accounts.management.commands.create_feneme_user.getpass"
    valid_password = "Vento!Roxo_2048"

    def execute(self, username, role, password, confirmation):
        output = StringIO()
        with patch(self.getpass_path, side_effect=[password, confirmation]):
            call_command(self.command, username=username, role=role, stdout=output)
        return output.getvalue()

    def assert_not_created(self, username):
        self.assertFalse(get_user_model().objects.filter(username=username).exists())
        self.assertFalse(UserProfile.objects.filter(user__username=username).exists())

    def test_rejects_passwords_disallowed_by_configured_validators(self):
        username = "gestor_politica"
        cases = {
            "comum": "password",
            "curta": "x!2",
            "numerica": "928374651028",
            "similar_ao_usuario": username,
        }
        for label, password in cases.items():
            with self.subTest(case=label):
                with self.assertRaisesMessage(CommandError, "Senha inválida:"):
                    self.execute(username, "GESTOR", password, password)
                self.assert_not_created(username)

    def test_creates_valid_users_with_hash_and_correct_profile(self):
        for role in (UserProfile.Role.GESTOR, UserProfile.Role.MOTORISTA):
            with self.subTest(role=role):
                username = "conta_" + role.lower()
                output = self.execute(
                    username, role, self.valid_password, self.valid_password,
                )
                user = get_user_model().objects.get(username=username)
                self.assertTrue(user.check_password(self.valid_password))
                self.assertNotEqual(user.password, self.valid_password)
                self.assertEqual(user.profile.role, role)
                self.assertEqual(UserProfile.objects.filter(user=user).count(), 1)
                self.assertIn("criada com perfil", output)
                self.assertNotIn(self.valid_password, output)

    def test_rejects_mismatched_passwords(self):
        username = "motorista_divergente"
        with self.assertRaisesMessage(CommandError, "As senhas estão vazias ou não conferem."):
            self.execute(username, "MOTORISTA", self.valid_password, "Outra!Senha_2048")
        self.assert_not_created(username)

    def test_rejects_empty_passwords(self):
        username = "gestor_vazio"
        with self.assertRaisesMessage(CommandError, "As senhas estão vazias ou não conferem."):
            self.execute(username, "GESTOR", "", "")
        self.assert_not_created(username)

    def test_existing_username_is_not_modified(self):
        User = get_user_model()
        original = User.objects.create_user(username="conta_existente", password=self.valid_password)
        original_hash = original.password
        with patch(self.getpass_path) as prompt:
            with self.assertRaisesMessage(CommandError, "já existe"):
                call_command(self.command, username=original.username, role="GESTOR")
            prompt.assert_not_called()
        original.refresh_from_db()
        self.assertEqual(original.password, original_hash)
        self.assertEqual(original.profile.role, UserProfile.Role.MOTORISTA)

    def test_rolls_back_account_if_profile_update_fails(self):
        username = "gestor_rollback"
        # O signal de criação também usa save(); falhamos apenas na alteração
        # explícita do perfil, depois da criação da conta.
        original_save = UserProfile.save

        def fail_role_update(profile, *args, **kwargs):
            if kwargs.get("update_fields") == ["role"]:
                raise RuntimeError("Falha simulada ao atualizar perfil")
            return original_save(profile, *args, **kwargs)

        with patch.object(UserProfile, "save", fail_role_update):
            with self.assertRaisesMessage(RuntimeError, "Falha simulada"):
                self.execute(username, "GESTOR", self.valid_password, self.valid_password)
        self.assert_not_created(username)
