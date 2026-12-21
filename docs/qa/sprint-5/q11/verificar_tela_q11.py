"""FT-79 / Q-11 — verificação local da tela (espelha q11-consistencia-termica.steps.ts).

Uso, com o Django servindo o build do frontend em localhost:8000 e as contas
de seed_e2e_users criadas:
    python verificar_tela_q11.py frontend/cypress/fixtures/q11-casos.json <senha_e2e> <pasta_capturas>
"""
import json
import sys
import time
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8000"
casos = json.load(open(sys.argv[1], encoding="utf-8"))
senha = sys.argv[2]
shots = sys.argv[3]


def num(v, casas=1):
    s = f"{round(v, casas):.{casas}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


resultados = []
with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", args=["--no-sandbox"])
    page = browser.new_page(viewport={"width": 1280, "height": 900}, locale="pt-BR")
    page.route("https://maps.googleapis.com/**", lambda r: r.fulfill(status=200, body="", content_type="text/javascript"))
    page.goto(BASE + "/")
    page.fill("[data-cy=login-username]", "gestor_e2e")
    page.fill("[data-cy=login-password]", senha)
    page.click("[data-cy=login-submit]")
    page.wait_for_selector("[data-cy=role-chip]:has-text('Gestor')")
    # Cadastra uma entrega pela interface (mesmo passo do Contexto do Cypress).
    carga = f"Carga QA Q-11 {int(time.time())}"
    page.locator("label", has_text="Origem").locator("select").select_option(label="Campina Grande - PB")
    page.locator("label", has_text="Destino").locator("select").select_option(label="João Pessoa - PB")
    page.select_option("[data-cy=delivery-cargo-type]", index=1)
    page.eval_on_selector("[data-cy=delivery-departure]", """(el) => {
        const d = new Date(Date.now() + 48*3600e3 - 3*3600e3).toISOString().slice(0,16);
        Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(el,d);
        el.dispatchEvent(new Event('input',{bubbles:true}));}""")
    page.locator("label", has_text="Descrição da carga").locator("textarea").fill(carga)
    with page.expect_response(lambda r: r.url.endswith("/api/deliveries/") and r.request.method == "POST") as resp:
        page.click("button:has-text('Cadastrar entrega')")
    delivery_id = resp.value.json()["id"]
    painel = page.locator(f"[data-cy=automatic-routes-{delivery_id}]")

    for caso in casos:
        erros = []
        corpo = json.dumps({**caso["resposta"], "cached": False})
        page.unroute("**/automatic-routes/")
        page.route("**/automatic-routes/", lambda r, _req=None, c=corpo: r.fulfill(status=200, body=c, content_type="application/json"))
        painel.locator("[data-cy=generate-routes]").click()
        painel.locator("[data-cy=thermal-summary]").wait_for()
        t = caso["resposta"]["thermal"]
        resumo = painel.locator("[data-cy=thermal-summary]").inner_text()
        if t["limit_c"] is None:
            if "Limite de referência da carga:" in resumo or painel.locator("[data-cy=thermal-limit]").count():
                erros.append("limite exibido sem dados")
        else:
            limite = painel.locator("[data-cy=thermal-limit]")
            if f"Limite de referência da carga: {num(t['limit_c'])} °C" not in resumo or not limite.count():
                erros.append("limite ausente/incorreto")
            if t["limit_reference"] and t["limit_reference"] not in limite.inner_text():
                erros.append("referência do limite ausente")
            if t["limit_is_derived"] and "limite derivado" not in limite.inner_text():
                erros.append("limite derivado não identificado")
            if t["limit_is_derived"] is False and "limite derivado" in limite.inner_text():
                erros.append("limite identificado incorretamente como derivado")
            if t["limit_source_name"] and t["limit_source_url"]:
                link = limite.locator("a")
                if link.count() != 1 or link.inner_text() != t["limit_source_name"] or link.get_attribute("href") != t["limit_source_url"]:
                    erros.append("fonte do limite ausente/incorreta")
            elif limite.locator("a").count():
                erros.append("fonte do limite exibida sem metadados")
        fonte_previsao = painel.locator("[data-cy=forecast-source]").inner_text()
        if fonte_previsao != f"Fonte da previsão: {t['source']}.":
            erros.append("fonte da previsão ausente/incorreta")
        aviso_termico = (painel.locator("[data-cy=thermal-missing-input]") if t["limit_c"] is None
                         else page.locator("[data-cy=thermal-notice]"))
        if aviso_termico.inner_text().strip() != t["notice"]:
            erros.append("aviso de transparência")
        aviso = painel.locator("[data-cy=thermal-comparison-notice]")
        if t["comparison_notice"]:
            if t["comparison_notice"] not in aviso.inner_text():
                erros.append("aviso de comparação ausente")
        elif aviso.count():
            erros.append("aviso de comparação indevido")
        for rota in caso["resposta"]["routes"]:
            m = painel.locator(f"[data-cy=automatic-route-item][data-route-id='{rota['id']}'] [data-cy=route-thermal-metrics]")
            th = rota["thermal"]
            if th is None:
                if m.count():
                    erros.append(f"rota {rota['id']} mostra indicadores sem dados")
                continue
            texto = m.inner_text()
            for trecho in (f"Máx. {num(th['max_c'])} °C", f"média {num(th['average_c'])} °C",
                           f"Acima do limite: {num(th['minutes_above_limit'])} min",
                           f"{num(th['degree_hours'], 2)} °C·h"):
                if trecho not in texto:
                    erros.append(f"rota {rota['id']}: falta '{trecho}'")
        destaque = caso["destaque"]
        flags = painel.locator(".thermal-flag")
        rec = painel.locator("[data-cy=thermal-recommendation]")
        if destaque is None:
            if flags.count() or rec.count():
                erros.append("destaque indevido")
        else:
            if flags.count() != 1:
                erros.append(f"{flags.count()} selos de destaque")
            item = painel.locator(f"[data-cy=automatic-route-item][data-route-id='{destaque}']").text_content()
            if "Menor exposição ao calor" not in item:
                erros.append("selo na rota errada")
            if f"Escolha a Rota {destaque}" not in rec.inner_text():
                erros.append("recomendação incorreta")
            guia = page.locator("[data-cy=thermal-explanation]")
            if guia.get_attribute("open") is None:
                guia.locator("summary").click()
            exp = guia.inner_text()
            for trecho in ("menor grau-hora", "0,5 °C·h", "menor média"):
                if trecho not in exp:
                    erros.append(f"motivo sem '{trecho}'")
        painel.screenshot(path=f"{shots}/{caso['codigo']}.png")
        resultados.append((caso["codigo"], erros))
    browser.close()

ok = sum(1 for _, e in resultados if not e)
for codigo, erros in resultados:
    print(codigo, "OK" if not erros else "FALHA: " + "; ".join(erros))
print(f"Tela Q-11: {ok}/{len(resultados)} = {ok / len(resultados) * 100:.0f}%")
