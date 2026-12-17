from datetime import timedelta

from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken

from accounts.models import UserProfile

PASSWORD = "Logout-Teste-Seguro-123!"


class LogoutRefreshTokenTests(APITestCase):
    login_url = "/api/auth/login/"
    logout_url = "/api/auth/logout/"
    refresh_url = "/api/auth/refresh/"

    def setUp(self):
        self.user = User.objects.create_user(username="logout_gestor", password=PASSWORD)
        self.user.profile.role = UserProfile.Role.GESTOR
        self.user.profile.save(update_fields=["role"])
        response = self.client.post(
            self.login_url, {"username": self.user.username, "password": PASSWORD}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.access = response.data["access"]
        self.refresh = response.data["refresh"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.access}")

    def test_logout_revoga_refresh_mantem_access_atual_e_permite_novo_login(self):
        response = self.client.post(self.logout_url, {"refresh": self.refresh}, format="json")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(response.content, b"")

        renovacao = self.client.post(
            self.refresh_url, {"refresh": self.refresh}, format="json"
        )
        self.assertEqual(renovacao.status_code, status.HTTP_401_UNAUTHORIZED)

        # O access já emitido não é revogado pela blacklist e segue válido até expirar.
        self.assertEqual(self.client.get("/api/drivers/").status_code, status.HTTP_200_OK)

        novo_login = self.client.post(
            self.login_url, {"username": self.user.username, "password": PASSWORD}, format="json"
        )
        self.assertEqual(novo_login.status_code, status.HTTP_200_OK)
        nova_renovacao = self.client.post(
            self.refresh_url, {"refresh": novo_login.data["refresh"]}, format="json"
        )
        self.assertEqual(nova_renovacao.status_code, status.HTTP_200_OK)

    def test_logout_exige_autenticacao(self):
        self.client.credentials()
        response = self.client.post(self.logout_url, {"refresh": self.refresh}, format="json")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_logout_rejeita_token_ausente_invalido_expirado_e_revogado(self):
        casos = [
            {},
            {"refresh": "nao-e-um-jwt"},
        ]
        for payload in casos:
            with self.subTest(payload=payload):
                response = self.client.post(self.logout_url, payload, format="json")
                self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertNotIn(self.refresh, response.content.decode())

        expirado = RefreshToken.for_user(self.user)
        expirado.set_exp(lifetime=-timedelta(seconds=1))
        response = self.client.post(
            self.logout_url, {"refresh": str(expirado)}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

        self.assertEqual(
            self.client.post(self.logout_url, {"refresh": self.refresh}, format="json").status_code,
            status.HTTP_204_NO_CONTENT,
        )
        repetido = self.client.post(
            self.logout_url, {"refresh": self.refresh}, format="json"
        )
        self.assertEqual(repetido.status_code, status.HTTP_400_BAD_REQUEST)

    def test_logout_nao_revoga_refresh_de_outro_usuario(self):
        outro = User.objects.create_user(username="outro_gestor", password=PASSWORD)
        outro.profile.role = UserProfile.Role.GESTOR
        outro.profile.save(update_fields=["role"])
        refresh_outro = str(RefreshToken.for_user(outro))
        response = self.client.post(
            self.logout_url, {"refresh": refresh_outro}, format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            self.client.post(self.refresh_url, {"refresh": refresh_outro}, format="json").status_code,
            status.HTTP_200_OK,
        )
