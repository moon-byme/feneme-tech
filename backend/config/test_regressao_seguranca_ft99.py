"""FT-99 — Regressão de segurança e autorização dos fluxos da Release 3.

Consolida, num único ponto, os controles que a R3 não pode ter quebrado:
matriz de perfis por endpoint, operações proibidas, acesso cruzado, alteração
de entrega conforme status, robustez do JWT e não exposição de dados em erros
e logs. Não substitui os testes próprios de cada US (FT-29, FT-30, FT-33,
FT-48, FT-60, FT-61, FT-96); usa apenas contas e dados fictícios.
"""
import base64
import json
import logging
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.test import override_settings
from rest_framework.test import APIClient, APITestCase
from rest_framework_simplejwt.tokens import AccessToken, RefreshToken

from accounts.models import UserProfile
from catalog.models import City
from deliveries.models import Delivery, DeliveryStatusHistory
from deliveries.test_support import cargo_and_departure

User = get_user_model()
SENHA_FICTICIA = "Ft99-Regressao-Ficticia!"


class RegressaoBase(APITestCase):
    def make_user(self, username, role=None):
        user = User.objects.create_user(username=username, password=SENHA_FICTICIA)
        if role is None:
            user.profile.delete()
            user = User.objects.get(pk=user.pk)
        else:
            user.profile.role = role
            user.profile.save(update_fields=["role"])
        return user

    def setUp(self):
        self.gestor = self.make_user("ft99_gestor", UserProfile.Role.GESTOR)
        self.motorista_a = self.make_user("ft99_motorista_a", UserProfile.Role.MOTORISTA)
        self.motorista_b = self.make_user("ft99_motorista_b", UserProfile.Role.MOTORISTA)
        self.sem_perfil = self.make_user("ft99_sem_perfil")
        self.entrega_a = self.make_delivery(self.motorista_a)
        self.entrega_b = self.make_delivery(self.motorista_b)
        self.entrega_livre = self.make_delivery(None)

    def make_delivery(self, driver, **kwargs):
        return Delivery.objects.create(**{
            "origin": "Campina Grande", "destination": "João Pessoa",
            "cargo_description": "Carga fictícia FT-99",
            "created_by": self.gestor, "assigned_driver": driver, **kwargs,
        })

    def client_for(self, user):
        client = APIClient()
        if user is not None:
            client.credentials(HTTP_AUTHORIZATION=f"Bearer {AccessToken.for_user(user)}")
        return client

    def call(self, client, method, url, data=None):
        return getattr(client, method)(url, data, format="json")


class MatrizDePerfisTests(RegressaoBase):
    """Cenário 1: cada endpoint só atende o perfil previsto."""

    def gestor_only(self):
        e = self.entrega_a.pk
        return [
            ("get", "/api/drivers/", None),
            ("post", "/api/deliveries/", {"origin": "X", "destination": "Y",
                                          "cargo_description": "Z"}),
            ("post", f"/api/deliveries/{e}/assign-driver/", {"driver_id": self.motorista_b.pk}),
            ("get", f"/api/deliveries/{e}/status-history/", None),
            ("post", f"/api/deliveries/{e}/automatic-routes/", None),
            ("get", "/api/weather/locations/", None),
            ("get", "/api/weather/forecast/", None),
        ]

    def authenticated_any_role(self):
        return [
            ("get", "/api/deliveries/", None),
            ("get", f"/api/deliveries/{self.entrega_a.pk}/", None),
            ("get", "/api/cidades/", None),
            ("get", "/api/tipos-carga/", None),
        ]

    def test_anonimo_recebe_401_em_toda_a_api_protegida(self):
        rotas = self.gestor_only() + self.authenticated_any_role() + [
            ("post", f"/api/deliveries/{self.entrega_a.pk}/update-status/",
             {"status": "EM_TRANSPORTE"}),
        ]
        for method, url, data in rotas:
            with self.subTest(method=method, url=url):
                self.assertEqual(self.call(self.client_for(None), method, url, data).status_code, 401)

    def test_motorista_nao_executa_operacao_exclusiva_do_gestor(self):
        antes = (Delivery.objects.count(), self.entrega_a.assigned_driver_id)
        for method, url, data in self.gestor_only():
            with self.subTest(method=method, url=url):
                response = self.call(self.client_for(self.motorista_a), method, url, data)
                self.assertEqual(response.status_code, 403)
                self.assertNotIn("ft99_motorista_b", response.content.decode())
        self.entrega_a.refresh_from_db()
        self.assertEqual((Delivery.objects.count(), self.entrega_a.assigned_driver_id), antes)

    def test_usuario_sem_perfil_e_negado_em_todos_os_fluxos(self):
        rotas = self.gestor_only() + self.authenticated_any_role() + [
            ("post", f"/api/deliveries/{self.entrega_a.pk}/update-status/",
             {"status": "EM_TRANSPORTE"}),
        ]
        for method, url, data in rotas:
            with self.subTest(method=method, url=url):
                self.assertEqual(
                    self.call(self.client_for(self.sem_perfil), method, url, data).status_code, 403,
                )

    def test_gestor_nao_altera_status_operacional(self):
        response = self.client_for(self.gestor).post(
            f"/api/deliveries/{self.entrega_a.pk}/update-status/",
            {"status": "EM_TRANSPORTE"}, format="json",
        )
        self.assertEqual(response.status_code, 403)
        self.entrega_a.refresh_from_db()
        self.assertEqual(self.entrega_a.status, Delivery.Status.PENDENTE)


class OperacoesProibidasTests(RegressaoBase):
    """Edição/exclusão direta de entregas não existe na API para nenhum perfil."""

    def test_put_patch_delete_nao_alteram_entregas(self):
        url = f"/api/deliveries/{self.entrega_a.pk}/"
        payload = {"status": "ENTREGUE", "assigned_driver": self.motorista_b.pk,
                   "cargo_description": "adulterada"}
        for user in (self.gestor, self.motorista_a, self.motorista_b):
            for method in ("put", "patch", "delete"):
                with self.subTest(user=user.username, method=method):
                    response = self.call(self.client_for(user), method, url, payload)
                    self.assertIn(response.status_code, (403, 404, 405))
        self.entrega_a.refresh_from_db()
        self.assertEqual(self.entrega_a.status, Delivery.Status.PENDENTE)
        self.assertEqual(self.entrega_a.assigned_driver_id, self.motorista_a.pk)
        self.assertEqual(self.entrega_a.cargo_description, "Carga fictícia FT-99")

    def test_campos_somente_leitura_ignorados_no_cadastro(self):
        response = self.client_for(self.gestor).post("/api/deliveries/", {
            "origin_city": City.objects.get(slug="campina-grande").id,
            "destination_city": City.objects.get(slug="recife").id,
            "cargo_description": "Carga fictícia", "status": "ENTREGUE",
            "created_by": self.motorista_a.pk, **cargo_and_departure(),
        }, format="json")
        self.assertEqual(response.status_code, 201, response.content)
        criada = Delivery.objects.get(pk=response.data["id"])
        self.assertEqual(criada.status, Delivery.Status.PENDENTE)
        self.assertEqual(criada.created_by_id, self.gestor.pk)

    def test_usuario_nao_ativo_nao_atribuivel(self):
        self.motorista_b.is_active = False
        self.motorista_b.save(update_fields=["is_active"])
        response = self.client_for(self.gestor).post(
            f"/api/deliveries/{self.entrega_livre.pk}/assign-driver/",
            {"driver_id": self.motorista_b.pk}, format="json",
        )
        self.assertEqual(response.status_code, 400)
        self.entrega_livre.refresh_from_db()
        self.assertIsNone(self.entrega_livre.assigned_driver_id)


class AcessoCruzadoTests(RegressaoBase):
    def test_motorista_nao_ve_nem_altera_entrega_alheia(self):
        client = self.client_for(self.motorista_a)
        ids = {item["id"] for item in client.get("/api/deliveries/").data}
        self.assertEqual(ids, {self.entrega_a.pk})
        for entrega in (self.entrega_b, self.entrega_livre):
            with self.subTest(entrega=entrega.pk):
                detalhe = client.get(f"/api/deliveries/{entrega.pk}/")
                self.assertEqual(detalhe.status_code, 404)
                self.assertNotIn("ft99_motorista_b", detalhe.content.decode())
                status = client.post(f"/api/deliveries/{entrega.pk}/update-status/",
                                     {"status": "EM_TRANSPORTE"}, format="json")
                self.assertEqual(status.status_code, 404)
        self.entrega_b.refresh_from_db()
        self.assertEqual(self.entrega_b.status, Delivery.Status.PENDENTE)
        self.assertFalse(DeliveryStatusHistory.objects.exists())

    def test_inexistente_e_alheia_respondem_igual(self):
        client = self.client_for(self.motorista_a)
        alheia = client.get(f"/api/deliveries/{self.entrega_b.pk}/")
        inexistente = client.get("/api/deliveries/999999/")
        self.assertEqual((alheia.status_code, alheia.data), (inexistente.status_code, inexistente.data))

    def test_reatribuicao_revoga_acesso_do_motorista_anterior(self):
        self.client_for(self.gestor).post(
            f"/api/deliveries/{self.entrega_a.pk}/assign-driver/",
            {"driver_id": self.motorista_b.pk}, format="json",
        )
        antigo = self.client_for(self.motorista_a)
        self.assertEqual(antigo.get(f"/api/deliveries/{self.entrega_a.pk}/").status_code, 404)
        self.assertEqual(antigo.post(f"/api/deliveries/{self.entrega_a.pk}/update-status/",
                                     {"status": "EM_TRANSPORTE"}, format="json").status_code, 404)


class AlteracaoConformeStatusTests(RegressaoBase):
    def test_fluxo_unico_e_entregue_final(self):
        client = self.client_for(self.motorista_a)
        url = f"/api/deliveries/{self.entrega_a.pk}/update-status/"
        self.assertEqual(client.post(url, {"status": "ENTREGUE"}, format="json").status_code, 400)
        self.assertEqual(client.post(url, {"status": "EM_TRANSPORTE"}, format="json").status_code, 200)
        self.assertEqual(client.post(url, {"status": "PENDENTE"}, format="json").status_code, 400)
        self.assertEqual(client.post(url, {"status": "ENTREGUE"}, format="json").status_code, 200)
        for novo in ("PENDENTE", "EM_TRANSPORTE", "ENTREGUE", "CANCELADA", ""):
            with self.subTest(novo=novo):
                self.assertEqual(client.post(url, {"status": novo}, format="json").status_code, 400)
        self.assertEqual(self.entrega_a.status_history.count(), 2)


class AutenticacaoJwtTests(RegressaoBase):
    def assert_401(self, header):
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION=header)
        self.assertEqual(client.get("/api/deliveries/").status_code, 401)

    def test_tokens_malformados_adulterados_ou_sem_assinatura(self):
        token = str(AccessToken.for_user(self.motorista_a))
        head, body, sig = token.split(".")
        claims = json.loads(base64.urlsafe_b64decode(body + "=" * (-len(body) % 4)))
        claims["role"] = "GESTOR"
        claims["user_id"] = str(self.gestor.pk)
        forged = base64.urlsafe_b64encode(json.dumps(claims).encode()).rstrip(b"=").decode()
        none_head = base64.urlsafe_b64encode(b'{"alg":"none","typ":"JWT"}').rstrip(b"=").decode()
        for header in (
            "Bearer", "Bearer abc.def.ghi", f"Token {token}",
            f"Bearer {head}.{forged}.{sig}", f"Bearer {none_head}.{forged}.",
            f"Bearer {RefreshToken.for_user(self.motorista_a)}",
        ):
            with self.subTest(header=header[:20]):
                self.assert_401(header)

    def test_token_expirado_rejeitado(self):
        token = AccessToken.for_user(self.gestor)
        token.set_exp(lifetime=-__import__("datetime").timedelta(seconds=1))
        self.assert_401(f"Bearer {token}")

    def test_conta_desativada_perde_acesso_e_renovacao(self):
        access = AccessToken.for_user(self.gestor)
        refresh = RefreshToken.for_user(self.gestor)
        self.gestor.is_active = False
        self.gestor.save(update_fields=["is_active"])
        self.assert_401(f"Bearer {access}")
        response = APIClient().post("/api/auth/refresh/", {"refresh": str(refresh)}, format="json")
        self.assertEqual(response.status_code, 401)

    def test_perfil_decidido_pelo_banco_e_nao_pela_claim(self):
        token = AccessToken.for_user(self.motorista_a)
        token["role"] = UserProfile.Role.GESTOR  # assinado, mas a claim não concede acesso
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")
        self.assertEqual(client.get("/api/drivers/").status_code, 403)

    def test_rebaixamento_de_perfil_vale_na_proxima_requisicao(self):
        client = self.client_for(self.gestor)
        self.assertEqual(client.get("/api/drivers/").status_code, 200)
        self.gestor.profile.role = UserProfile.Role.MOTORISTA
        self.gestor.profile.save(update_fields=["role"])
        self.assertEqual(client.get("/api/drivers/").status_code, 403)


class ExposicaoEmErrosELogsTests(RegressaoBase):
    """DA-SEG-JA-01 / FT-33 revalidado após a R3."""

    def test_login_nao_permite_enumerar_usuarios_nem_ecoa_senha(self):
        client = APIClient()
        errada = client.post("/api/auth/login/", {"username": "ft99_gestor",
                                                  "password": "Senha-Errada-FT99"}, format="json")
        inexistente = client.post("/api/auth/login/", {"username": "ninguem_ft99",
                                                       "password": "Senha-Errada-FT99"}, format="json")
        self.assertEqual(errada.status_code, 401)
        self.assertEqual((errada.status_code, errada.data), (inexistente.status_code, inexistente.data))
        self.assertNotIn("Senha-Errada-FT99", errada.content.decode())

    def test_login_falho_nao_registra_senha_em_log(self):
        with self.assertLogs(level=logging.DEBUG) as captured:
            logging.getLogger("ft99").debug("marcador")
            APIClient().post("/api/auth/login/", {"username": "ft99_gestor",
                                                  "password": "Senha-Errada-FT99"}, format="json")
        self.assertNotIn("Senha-Errada-FT99", "\n".join(captured.output))

    def test_login_bem_sucedido_nao_devolve_dados_sensiveis(self):
        response = APIClient().post("/api/auth/login/", {"username": "ft99_motorista_a",
                                                         "password": SENHA_FICTICIA}, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(set(response.data["user"]), {"id", "username", "role"})
        texto = response.content.decode()
        self.assertNotIn(SENHA_FICTICIA, texto)
        self.assertNotIn("pbkdf2", texto)

    def test_lista_de_motoristas_nao_expoe_hash_email_ou_flags(self):
        dados = self.client_for(self.gestor).get("/api/drivers/").data
        self.assertTrue(dados)
        for item in dados:
            self.assertEqual(set(item), {"id", "username"})

    @override_settings(DEBUG=False)
    def test_erro_interno_nao_expoe_traceback(self):
        client = self.client_for(self.gestor)
        client.raise_request_exception = False
        with patch("deliveries.views.DeliveryViewSet.get_queryset",
                   side_effect=RuntimeError("segredo-interno-ft99")), \
                self.assertLogs("django.request", level="ERROR"):
            response = client.get("/api/deliveries/")
        self.assertEqual(response.status_code, 500)
        corpo = response.content.decode()
        self.assertNotIn("segredo-interno-ft99", corpo)
        self.assertNotIn("Traceback", corpo)

    def test_admin_django_recusa_contas_sem_is_staff(self):
        response = self.client.post("/admin/login/?next=/admin/", {
            "username": "ft99_gestor", "password": SENHA_FICTICIA,
        })
        self.assertEqual(response.status_code, 200)  # permanece no formulário
        self.assertEqual(self.client.get("/admin/").status_code, 302)
