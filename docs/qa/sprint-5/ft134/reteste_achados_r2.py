"""FT-134 — reprodução e reteste dos achados QA-R2-01 (FT-142), QA-R2-02 (FT-141) e QA-R2-03 (FT-140).

Uso, com o Django servindo o build do frontend em localhost:8000 e as contas de seed_e2e_users:
    E2E_PASSWORD=<senha> python docs/qa/sprint-5/ft134/reteste_achados_r2.py <pasta_saida>

As respostas da API são interceptadas no navegador (HTTP 500, erro de validação com vários
campos e previsão lenta); o corpo do erro de validação é o retornado pelo backend real
para um cadastro com cinco campos inválidos.
"""
import json
import os
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = os.environ.get("BASE_URL", "http://localhost:8000")
OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
PASSWORD = os.environ["E2E_PASSWORD"]
ERRO_MULTIPLO = {
    "origin_city": ["Cidade inexistente. Selecione uma cidade da lista."],
    "cargo_type": ["Tipo de carga inexistente. Selecione um tipo do catálogo."],
    "departure_at": ["A saída deve ser pelo menos 1 hora à frente do horário atual."],
}
resultado = {}


def login(page):
    page.goto(BASE + "/")
    page.fill("[data-cy=login-username]", "gestor_e2e")
    page.fill("[data-cy=login-password]", PASSWORD)
    page.click("[data-cy=login-submit]")
    page.wait_for_selector("[data-cy=role-chip]")


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    ctx = browser.new_context(viewport={"width": 1280, "height": 900}, locale="pt-BR")
    ctx.route("https://fonts.googleapis.com/**", lambda r, _q=None: r.fulfill(status=200, body="", content_type="text/css"))

    # QA-R2-01 — HTTP 500 na consulta de entregas.
    page = ctx.new_page()
    login(page)
    page.route("**/api/deliveries/", lambda r, _q=None: r.fulfill(status=500, body='{"detail":"Erro interno."}', content_type="application/json")
               if r.request.method == "GET" else r.continue_())
    page.click("button:has-text('Atualizar')")
    page.wait_for_selector("text=Não foi possível consultar as entregas")
    painel = page.locator(".delivery-panel")
    resultado["QA-R2-01"] = {
        "alerta_de_falha": page.locator(".delivery-panel [role=alert]").count() > 0,
        "mostra_nenhuma_entrega_cadastrada": "Nenhuma entrega cadastrada" in painel.inner_text(),
        "texto": painel.locator("[role=alert]").first.inner_text(),
    }
    page.screenshot(path=str(OUT / "qa-r2-01-http-500.png"), full_page=False)
    page.close()

    # QA-R2-01 — falha já na primeira carga, sem dados anteriores (caso do relatório original).
    page = ctx.new_page()
    page.route("**/api/deliveries/", lambda r, _q=None: r.fulfill(status=500, body='{"detail":"Erro interno."}', content_type="application/json")
               if r.request.method == "GET" else r.continue_())
    login(page)
    page.wait_for_selector("text=Não foi possível consultar as entregas")
    painel = page.locator(".delivery-panel")
    resultado["QA-R2-01-primeira-carga"] = {
        "alerta_de_falha": page.locator(".delivery-panel [role=alert]").count() > 0,
        "mostra_nenhuma_entrega_cadastrada": "Nenhuma entrega cadastrada" in painel.inner_text(),
        "orienta_nova_tentativa": "Tente atualizar a consulta" in painel.inner_text(),
        "contador": page.locator(".count-badge").inner_text(),
    }
    page.screenshot(path=str(OUT / "qa-r2-01-primeira-carga.png"), full_page=False)
    page.close()

    # QA-R2-02 — vários campos inválidos devolvidos pela API.
    page = ctx.new_page()
    login(page)
    page.route("**/api/deliveries/", lambda r, _q=None: r.fulfill(status=400, body=json.dumps(ERRO_MULTIPLO), content_type="application/json")
               if r.request.method == "POST" else r.continue_())
    page.select_option("[data-cy=delivery-origin]", index=1)
    page.select_option("[data-cy=delivery-destination]", index=2)
    page.select_option("[data-cy=delivery-cargo-type]", index=1)
    page.eval_on_selector("[data-cy=delivery-departure]", """(el) => {
        Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(el, el.max);
        el.dispatchEvent(new Event('input', {bubbles: true}));}""")
    page.locator("label", has_text="Descrição da carga").locator("textarea").fill("Carga FT-134")
    page.click("button:has-text('Cadastrar entrega')")
    page.wait_for_selector(".global-message.error")
    texto = page.locator(".global-message.error").first.inner_text()
    mensagens = [m for campo in ERRO_MULTIPLO.values() for m in campo]
    resultado["QA-R2-02"] = {"texto": texto, "mensagens_da_api": len(mensagens),
                             "mensagens_exibidas": sum(m in texto for m in mensagens)}
    page.screenshot(path=str(OUT / "qa-r2-02-varios-campos.png"), full_page=False)
    page.close()

    # QA-R2-03 — troca de localidade com a consulta em andamento.
    page = ctx.new_page()
    login(page)
    card = page.locator("[data-cy^=forecast-]").first
    card.locator("[data-cy=forecast-location] option").nth(2).wait_for(state="attached")
    opcoes = card.locator("[data-cy=forecast-location] option").evaluate_all("os => os.slice(1, 3).map(o => [o.value, o.textContent])")
    (slug_a, nome_a), (slug_b, nome_b) = opcoes

    def previsao(route, _q=None):
        slug = route.request.url.split("location=")[1]
        nome = nome_a if slug == slug_a else nome_b
        corpo = {"location": {"slug": slug, "name": nome}, "date": "2026-12-21", "temperature_max": 31.0,
                 "temperature_min": 22.0, "source": "Open-Meteo", "notice": "Temperatura ambiente prevista."}
        if slug == slug_a:
            page.wait_for_timeout(1500)  # resposta lenta da localidade A
        route.fulfill(status=200, body=json.dumps(corpo), content_type="application/json")

    page.route("**/api/weather/forecast/**", previsao)
    card.locator("[data-cy=forecast-location]").select_option(slug_a)
    card.locator("[data-cy=forecast-submit]").click()
    page.wait_for_timeout(200)
    selecao_durante = card.locator("[data-cy=forecast-location]").is_enabled()
    if selecao_durante:
        card.locator("[data-cy=forecast-location]").select_option(slug_b)
    page.wait_for_timeout(2500)
    selecionada = card.locator("[data-cy=forecast-location]").evaluate("el => el.options[el.selectedIndex].textContent")
    exibida = card.locator("[data-cy=forecast-result]").inner_text() if card.locator("[data-cy=forecast-result]").count() else ""
    resultado["QA-R2-03"] = {"localidade_A": nome_a, "localidade_B": nome_b,
                             "seletor_habilitado_durante_consulta": selecao_durante,
                             "selecionada_ao_final": selecionada, "resultado_exibido": exibida,
                             "resultado_de_outra_localidade": bool(exibida) and selecionada not in exibida}
    card.screenshot(path=str(OUT / "qa-r2-03-localidade.png"))
    # Nova consulta da localidade B depois da troca.
    card.locator("[data-cy=forecast-submit]").click()
    card.locator("[data-cy=forecast-result]").wait_for()
    resultado["QA-R2-03"]["nova_consulta_de_B_exibe_B"] = nome_b in card.locator("[data-cy=forecast-result]").inner_text()
    browser.close()

(OUT / "resultado.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1))
print(json.dumps(resultado, ensure_ascii=False, indent=1))
