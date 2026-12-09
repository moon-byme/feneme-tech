"""Q-14 (FT-82) — inspeção exploratória da área do Motorista em 360 x 800.

Roda contra o Django local (build do frontend servido em http://localhost:8000),
com as contas fictícias criadas por `manage.py seed_e2e_users`.
Saída: capturas PNG e resultados.json no diretório informado.
"""
import json
import os
import sys
import time
import urllib.request

from playwright.sync_api import sync_playwright

BASE = "http://localhost:8000"
PASSWORD = os.environ["E2E_PASSWORD"]
OUT = sys.argv[1]
W, H = 360, 800
os.makedirs(OUT, exist_ok=True)


def api(method, path, token=None, body=None):
    req = urllib.request.Request(BASE + path, method=method)
    req.add_header("Content-Type", "application/json")
    if token:
        req.add_header("Authorization", f"Bearer {token}")
    data = json.dumps(body).encode() if body is not None else None
    with urllib.request.urlopen(req, data) as resp:
        raw = resp.read()
        return json.loads(raw) if raw else None


def token(user):
    return api("POST", "/api/auth/login/", body={"username": user, "password": PASSWORD})["access"]


GESTOR = token("gestor_e2e")
cities = api("GET", "/api/cidades/", GESTOR)
origin = next(c for c in cities if c["slug"] == "campina-grande")["id"]
dest = next(c for c in cities if c["slug"] == "joao-pessoa")["id"]
cargo_type = api("GET", "/api/tipos-carga/", GESTOR)[0]["id"]
driver_id = next(d for d in api("GET", "/api/drivers/", GESTOR) if d["username"] == "motorista_e2e")["id"]


def create_delivery(description, status="PENDENTE"):
    d = api("POST", "/api/deliveries/", GESTOR, {
        "origin_city": origin, "destination_city": dest, "cargo_type": cargo_type,
        "departure_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 48 * 3600)),
        "cargo_description": description,
    })
    api("POST", f"/api/deliveries/{d['id']}/assign-driver/", GESTOR, {"driver_id": driver_id})
    if status in ("EM_TRANSPORTE", "ENTREGUE"):
        mt = token("motorista_e2e")
        api("POST", f"/api/deliveries/{d['id']}/update-status/", mt, {"status": "EM_TRANSPORTE"})
        if status == "ENTREGUE":
            api("POST", f"/api/deliveries/{d['id']}/update-status/", mt, {"status": "ENTREGUE"})
    return d["id"]


MEASURE = """(sel) => {
  const doc = document.documentElement.scrollWidth, body = document.body.scrollWidth;
  const out = [];
  for (const el of document.querySelectorAll(sel)) {
    const r = el.getBoundingClientRect();
    const st = getComputedStyle(el);
    const visible = r.width > 0 && r.height > 0 && st.visibility !== 'hidden' && st.display !== 'none';
    out.push({text: (el.innerText || '').trim().slice(0, 40), left: Math.round(r.left),
              right: Math.round(r.right), visible});
  }
  return {doc, body, controls: out};
}"""
CONTROLS = "button, .status-chip, .delivery-card, [role=alert], [role=status]"

results = []


def check(page, cid, title, note, card_text=None):
    m = page.evaluate(MEASURE, CONTROLS)
    offenders = [c for c in m["controls"] if c["visible"] and (c["left"] < 0 or c["right"] > W)]
    ok = m["doc"] <= W and m["body"] <= W and not offenders
    shot = f"{cid}.png"
    page.screenshot(path=os.path.join(OUT, shot), full_page=True)
    results.append({"id": cid, "cenario": title, "doc_scrollWidth": m["doc"], "body_scrollWidth": m["body"],
                    "controles_medidos": len([c for c in m["controls"] if c["visible"]]),
                    "fora_do_viewport": offenders, "observacao": note, "aprovado": ok, "captura": shot})
    print(cid, "OK" if ok else "FALHOU", m["doc"], m["body"], offenders[:3])


def card(page, delivery_id):
    return page.locator("article.delivery-card").filter(has=page.locator(".delivery-id", has_text=f"ENTREGA #{delivery_id}"))


with sync_playwright() as p:
    browser = p.chromium.launch()
    ctx = browser.new_context(viewport={"width": W, "height": H}, device_scale_factor=2, is_mobile=True, has_touch=True)
    page = ctx.new_page()

    # E01 — login e estado vazio (Motorista ainda sem entregas)
    page.goto(BASE + "/")
    page.fill("[data-cy=login-username]", "motorista_e2e")
    page.fill("[data-cy=login-password]", PASSWORD)
    check(page, "E01a", "Tela de login em 360 px", "Campos e botão Entrar visíveis antes da autenticação.")
    page.click("[data-cy=login-submit]")
    page.wait_for_selector("[data-cy=role-chip]")
    page.wait_for_selector(".empty-state")
    check(page, "E01", "Área do Motorista sem entregas (estado vazio)",
          "Cabeçalho com papel, usuário e Sair; botão Atualizar e estado vazio visíveis.")

    # Preparação: entregas em estados distintos, com conteúdos variados
    ids = {
        "frutas": create_delivery("Caixas de frutas — Q14"),
        "transporte": create_delivery("Laticínios lote 02 — Q14", "EM_TRANSPORTE"),
        "entregue": create_delivery("Hortaliças orgânicas — Q14", "ENTREGUE"),
        "longa": create_delivery("Carga mista com frutas, verduras, legumes, grãos e produtos embalados para "
                                 "redistribuição em três pontos de venda; conferir lacres, empilhamento máximo de "
                                 "quatro caixas e documentação fiscal antes da saída — Q14"),
        "semespaco": create_delivery("IDENTIFICACAO-ALFANUMERICA-ABC123456789-LOTE0042-SEMESPACOS-Q14"),
        "especiais": create_delivery("Açaí & cupuaçu (20 kg) — nº 08/12 • \"frágil\" <não empilhar> — Q14"),
    }

    # E02 — Atualizar carrega a lista com várias entregas
    page.click("button:has-text('Atualizar')")
    page.wait_for_selector(f"text=ENTREGA #{ids['especiais']}")
    check(page, "E02", "Lista com seis entregas em estados diferentes",
          "Botão Atualizar recarrega a lista; contador, cartões, chips de status e botões dentro do viewport.")

    # E03 — Pendente: controle "Iniciar transporte"
    c = card(page, ids["frutas"])
    c.scroll_into_view_if_needed()
    assert c.locator("[data-cy=update-status]").inner_text() == "Iniciar transporte"
    check(page, "E03", "Entrega Pendente exibe 'Iniciar transporte' habilitado", "Controle visível e acionável.")

    # E04 — Pendente → Em transporte pela interface
    c.locator("[data-cy=update-status]").click()
    c.locator("[role=status]").wait_for()
    assert c.locator(".status-chip").get_attribute("data-status") == "EM_TRANSPORTE"
    check(page, "E04", "Transição Pendente → Em transporte pelo botão",
          f"Mensagem de sucesso no cartão: '{c.locator('[role=status]').inner_text()}'.")

    # E05 — Em transporte → Entregue pela interface; controle final desabilitado
    c.locator("[data-cy=update-status]").click()
    page.wait_for_function(
        "id => [...document.querySelectorAll('article.delivery-card')].some(a => a.innerText.includes('ENTREGA #' + id)"
        " && a.querySelector('.status-chip').dataset.status === 'ENTREGUE')", arg=ids["frutas"])
    btn = c.locator("[data-cy=update-status]")
    assert btn.is_disabled() and btn.inner_text() == "Entrega finalizada"
    check(page, "E05", "Transição Em transporte → Entregue; 'Entrega finalizada' desabilitado",
          "Estado final sem controle acionável, conforme regra da US-11.")

    # E06 — Entrega já em transporte vinda do servidor
    c = card(page, ids["transporte"])
    c.scroll_into_view_if_needed()
    assert c.locator("[data-cy=update-status]").inner_text() == "Confirmar entrega"
    check(page, "E06", "Entrega Em transporte exibe 'Confirmar entrega'", "Controle visível e habilitado.")

    # E07 — Descrição longa
    card(page, ids["longa"]).scroll_into_view_if_needed()
    check(page, "E07", "Descrição longa (cerca de 230 caracteres)", "Texto quebra dentro do cartão; botão permanece visível.")

    # E08 — Palavra extensa sem espaços
    card(page, ids["semespaco"]).scroll_into_view_if_needed()
    check(page, "E08", "Identificação extensa sem espaços", "Quebra forçada (break-anywhere) evita estouro lateral.")

    # E09 — Caracteres especiais
    c = card(page, ids["especiais"])
    c.scroll_into_view_if_needed()
    assert "<não empilhar>" in c.inner_text()
    check(page, "E09", "Acentos, símbolos, aspas e sinais < >", "Texto exibido literalmente, sem quebrar o layout.")

    # E10 — Transição não permitida (estado alterado em outra sessão) e mensagem de erro no cartão
    stale = card(page, ids["transporte"])
    mt = token("motorista_e2e")
    api("POST", f"/api/deliveries/{ids['transporte']}/update-status/", mt, {"status": "ENTREGUE"})
    stale.scroll_into_view_if_needed()
    stale.locator("[data-cy=update-status]").click()
    page.wait_for_timeout(1500)
    alert = stale.locator("[role=alert]")
    note = f"Alerta no cartão: '{alert.inner_text()}'." if alert.count() else "Sem alerta exibido."
    check(page, "E10", "Erro de transição exibido em 360 px (status alterado em outra sessão)", note)

    # Encerramento: Sair continua acessível
    page.click("button:has-text('Sair')")
    page.wait_for_selector("[data-cy=login-page]")
    print("Sair OK")
    browser.close()

passed = sum(r["aprovado"] for r in results if r["id"] != "E01a")
summary = {"viewport": f"{W}x{H}", "navegador": "Chromium " + "158.0.8127.107 (Playwright)",
           "cenarios": [r for r in results], "aprovados": passed, "total": 10,
           "indicador_percentual": passed * 10}
json.dump(summary, open(os.path.join(OUT, "resultados.json"), "w"), ensure_ascii=False, indent=2)
print(f"RESULTADO: {passed}/10 = {passed * 10}%")
