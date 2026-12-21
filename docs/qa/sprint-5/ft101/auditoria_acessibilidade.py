"""FT-101 — auditoria de acessibilidade (axe-core + teclado + 360 px + escala de cinza).

Uso, na raiz do repositório, com o Django servindo o build do frontend em localhost:8000
(build com VITE_GOOGLE_MAPS_JS_KEY de qualquer valor) e as contas de seed_e2e_users:
    npm install --prefix /tmp/axe axe-core@4
    AXE_PATH=/tmp/axe/node_modules/axe-core/axe.min.js E2E_PASSWORD=<senha> \
        python docs/qa/sprint-5/ft101/auditoria_acessibilidade.py depois /tmp/ft101
"""
import os
import json
import sys
import time
import urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8000"
LABEL, OUT = sys.argv[1], Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
AXE = Path(os.environ["AXE_PATH"]).read_text()
FIXTURE = json.loads(Path("frontend/cypress/fixtures/q11-casos.json").read_text())
CASO = next(c for c in FIXTURE if c["codigo"] == "C12")["resposta"]
CASO = {**CASO, "routes": [{**r, "description": d} for r, d in
                            zip(CASO["routes"], ["BR-230", "PB-095 e BR-101", "PB-066 e BR-230"])],
        "notice": "", "cached": False}
FAKE_MAPS = Path(__file__).with_name("fake_maps.js").read_text()
PASSWORD = os.environ["E2E_PASSWORD"]
report = {"label": LABEL}


def api(path, token=None, data=None):
    req = urllib.request.Request(BASE + path, data=json.dumps(data).encode() if data else None,
                                 headers={"Content-Type": "application/json",
                                          **({"Authorization": f"Bearer {token}"} if token else {})})
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())


def axe(page, name, include=None):
    page.add_script_tag(content=AXE)
    result = page.evaluate("""async (inc) => {
        const r = await axe.run(inc ? document.querySelector(inc) : document,
          {runOnly: {type: 'tag', values: ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
        return r.violations.map(v => ({id: v.id, impact: v.impact, help: v.help,
          nodes: v.nodes.slice(0,6).map(n => n.target.join(' '))}));
    }""", include)
    report.setdefault("axe", {})[name] = result
    return result


FOCUS_JS = """() => {
  const el = document.activeElement;
  if (!el || el === document.body) return null;
  const cs = getComputedStyle(el);
  const outline = cs.outlineStyle !== 'none' && parseFloat(cs.outlineWidth) >= 2;
  const shadow = cs.boxShadow && cs.boxShadow !== 'none';
  const r = el.getBoundingClientRect();
  const name = (el.getAttribute('aria-label') || el.innerText || el.value || el.getAttribute('data-cy') || el.tagName).trim().slice(0, 50);
  return {tag: el.tagName.toLowerCase(), cy: el.getAttribute('data-cy'), name,
          outline, outlineColor: cs.outlineColor, shadow: shadow ? cs.boxShadow : null,
          visible: r.width > 0 && r.height > 0};
}"""


def tab_walk(page, name, limit=80):
    page.evaluate("() => { document.activeElement && document.activeElement.blur(); window.scrollTo(0,0); }")
    seen, steps = [], []
    for _ in range(limit):
        page.keyboard.press("Tab")
        info = page.evaluate(FOCUS_JS)
        if info is None:
            steps.append({"tag": "body"}); break
        key = (info["tag"], info["cy"], info["name"])
        if seen and key == seen[0] and len(seen) > 3:
            break
        seen.append(key); steps.append(info)
    back = []
    for _ in range(3):
        page.keyboard.press("Shift+Tab"); back.append(page.evaluate(FOCUS_JS))
    report.setdefault("teclado", {})[name] = {"passos": steps, "shift_tab": back,
        "sem_indicador_forte": [s for s in steps if s.get("tag") != "body" and not s["outline"]]}


def overflow(page):
    return page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")


with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome")
    for width, height, tag in ((1280, 900, "desktop"), (360, 800, "360px")):
        ctx = browser.new_context(viewport={"width": width, "height": height}, locale="pt-BR")
        page = ctx.new_page()
        page.route("https://maps.googleapis.com/**", lambda r, _q=None: r.fulfill(status=200, body=FAKE_MAPS, content_type="text/javascript"))
        page.route("https://fonts.googleapis.com/**", lambda r, _q=None: r.fulfill(status=200, body="", content_type="text/css"))
        page.goto(BASE + "/")
        page.wait_for_selector("[data-cy=login-username]")
        axe(page, f"login-{tag}")
        if tag == "desktop":
            tab_walk(page, "login")
            page.click("[data-cy=login-submit]")
            report["login_vazio_foco"] = page.evaluate("() => document.activeElement.getAttribute('data-cy')")
            page.fill("[data-cy=login-username]", "gestor_e2e"); page.fill("[data-cy=login-password]", "senha-errada")
            page.click("[data-cy=login-submit]"); page.wait_for_selector("[data-cy=login-error]")
            report["login_erro"] = page.evaluate("""() => { const e = document.querySelector('[data-cy=login-error]');
                const u = document.querySelector('[data-cy=login-username]');
                return {role: e.getAttribute('role'), foco: document.activeElement.getAttribute('data-cy'),
                        describedby: u.getAttribute('aria-describedby'), invalid: u.getAttribute('aria-invalid')}; }""")
        report[f"overflow_login_{tag}"] = overflow(page)
        page.fill("[data-cy=login-username]", "gestor_e2e"); page.fill("[data-cy=login-password]", PASSWORD)
        page.click("[data-cy=login-submit]"); page.wait_for_selector("[data-cy=role-chip]")
        token = page.evaluate("() => JSON.parse(sessionStorage.getItem('feneme-session')).access")
        cities = api("/api/cidades/", token); cargos = api("/api/tipos-carga/", token)
        city = {c["label"]: c["id"] for c in cities}
        dep = time.strftime("%Y-%m-%dT%H:00:00-03:00", time.gmtime(time.time() + 2 * 86400 - 3 * 3600))
        d = api("/api/deliveries/", token, {"origin_city": city["Campina Grande - PB"], "destination_city": city["João Pessoa - PB"],
                "cargo_description": f"Carga FT-101 {tag}", "cargo_type": cargos[0]["id"], "departure_at": dep})
        page.reload(); page.wait_for_selector(f"[data-cy=automatic-routes-{d['id']}]")
        painel = page.locator(f"[data-cy=automatic-routes-{d['id']}]")
        report[f"live_antes_do_resultado_{tag}"] = painel.evaluate(
            "el => [...el.querySelectorAll('[aria-live],[role=status],[role=alert]')].map(n => n.outerHTML.slice(0,120))")
        page.route("**/automatic-routes/", lambda r, _q=None: r.fulfill(status=200, body=json.dumps(CASO), content_type="application/json"))
        painel.locator("[data-cy=generate-routes]").click()
        painel.locator("[data-cy=thermal-summary]").wait_for()
        page.wait_for_timeout(300)
        axe(page, f"painel-{tag}")
        report[f"overflow_painel_{tag}"] = overflow(page)
        painel.scroll_into_view_if_needed()
        painel.screenshot(path=str(OUT / f"comparacao-{tag}.png"))
        page.emulate_media(color_scheme="light")
        page.add_style_tag(content="html{filter:grayscale(100%)}")
        painel.screenshot(path=str(OUT / f"comparacao-{tag}-cinza.png"))
        page.add_style_tag(content="html{filter:none}")
        if tag == "desktop":
            tab_walk(page, "painel-gestor", limit=200)
            # Cadastro: origem = destino.
            page.select_option("[data-cy=delivery-origin]", label="Campina Grande - PB")
            page.select_option("[data-cy=delivery-destination]", label="Campina Grande - PB")
            page.select_option("[data-cy=delivery-cargo-type]", index=1)
            page.eval_on_selector("[data-cy=delivery-departure]", """(el) => {
                Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(el, el.min.slice(0,11) + '23:59');
                el.dispatchEvent(new Event('input',{bubbles:true}));}""")
            page.locator("label", has_text="Descrição da carga").locator("textarea").fill("teste")
            page.click("button:has-text('Cadastrar entrega')")
            page.wait_for_timeout(300)
            report["cadastro_origem_igual_destino"] = page.evaluate("""() => { const f = document.querySelector('[data-cy=delivery-destination]');
                return {foco: document.activeElement.getAttribute('data-cy'), invalid: f.getAttribute('aria-invalid'),
                        describedby: f.getAttribute('aria-describedby'),
                        descricao: (f.getAttribute('aria-describedby')||'').split(' ').map(id => document.getElementById(id)?.textContent).join(' | ')}; }""")
            page.select_option("[data-cy=delivery-destination]", label="João Pessoa - PB")
            page.eval_on_selector("[data-cy=delivery-departure]", """(el) => {
                const d = new Date(Date.now() + 10*60e3 - 3*3600e3).toISOString().slice(0,16);
                Object.getOwnPropertyDescriptor(HTMLInputElement.prototype,'value').set.call(el, d);
                el.dispatchEvent(new Event('input',{bubbles:true}));}""")
            page.click("button:has-text('Cadastrar entrega')")
            page.wait_for_timeout(300)
            report["cadastro_saida_invalida"] = page.evaluate("""() => { const f = document.querySelector('[data-cy=delivery-departure]');
                return {foco: document.activeElement.getAttribute('data-cy'), invalid: f.getAttribute('aria-invalid'),
                        describedby: f.getAttribute('aria-describedby'),
                        descricao: (f.getAttribute('aria-describedby')||'').split(' ').map(id => document.getElementById(id)?.textContent).join(' | ')}; }""")
            # Falha da API de rotas.
            page.unroute("**/automatic-routes/")
            page.route("**/automatic-routes/", lambda r, _q=None: r.fulfill(status=503, body='{"detail":"x"}', content_type="application/json"))
            painel.locator("[data-cy=generate-routes]").click()
            painel.locator("[data-cy=automatic-route-error]").wait_for()
            report["falha_api_rotas"] = painel.evaluate("""el => [...el.querySelectorAll('[role=alert],[aria-live]')]
                .map(n => ({role: n.getAttribute('role'), live: n.getAttribute('aria-live'), texto: n.textContent.slice(0,90)}))""")
        ctx.close()
    browser.close()

(OUT / "relatorio.json").write_text(json.dumps(report, ensure_ascii=False, indent=1))
print(json.dumps({k: (v if k not in ("axe", "teclado") else None) for k, v in report.items()}, ensure_ascii=False, indent=1)[:3000])
for name, viol in report["axe"].items():
    print("AXE", name, [(v["id"], v["impact"], len(v["nodes"])) for v in viol])
for name, t in report["teclado"].items():
    print("TAB", name, "paradas:", len(t["passos"]), "sem contorno forte:", len(t["sem_indicador_forte"]))
    for s in t["sem_indicador_forte"][:25]:
        print("    ", s["tag"], s["cy"], "|", s["name"][:40], "| shadow:", s["shadow"])
