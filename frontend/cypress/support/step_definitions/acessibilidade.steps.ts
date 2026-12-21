// FT-101 — acessibilidade das telas da S5 (login, cadastro, mapa e comparação).
// Rotas e Maps JavaScript API simuladas: nenhum teste chama o Google.
import { Given, Then, When } from "@badeball/cypress-cucumber-preprocessor";

const ROUTES = [
  { id: 1, distance_km: 125.4, duration_minutes: 108.5, description: "BR-230",
    encoded_polyline: "zfck@rc_zE{~Ds_v@_yF_ry@ozDoyo@s`Ag`g@",
    thermal: { max_c: 26, average_c: 25, minutes_above_limit: 70, degree_hours: 2.3 } },
  { id: 2, distance_km: 141.2, duration_minutes: 131, description: "PB-095 e BR-101",
    encoded_polyline: "zfck@rc_zEbpLsbr@ozDoggAoqPovs@cyJwjY",
    thermal: { max_c: 24, average_c: 23.5, minutes_above_limit: 20, degree_hours: 0.4 } },
  { id: 3, distance_km: 152.8, duration_minutes: 140.25, description: "PB-066 e BR-230",
    encoded_polyline: "zfck@rc_zE{oXsnb@otL_ry@nzDojcAzrJg`g@",
    thermal: { max_c: 28, average_c: 26, minutes_above_limit: 90, degree_hours: 4.1 } },
];

const RESPONSE = {
  routes: ROUTES, notice: "", cached: false,
  thermal: {
    limit_c: 23, source: "Open-Meteo", limit_source_name: null, limit_source_url: null,
    limit_reference: null, limit_is_derived: false,
    notice: "Temperatura prevista do ambiente (Open-Meteo), não temperatura medida da carga.",
    comparison_notice: "", highlighted_route_id: 2,
  },
};

// Mesmo substituto mínimo da Maps JavaScript API usado em mapa-rotas.steps.ts.
const FAKE_MAPS_SCRIPT = `
(function () {
  function Overlay(options) { this.options = Object.assign({}, options); }
  Overlay.prototype.setOptions = function (o) { Object.assign(this.options, o); };
  Overlay.prototype.setMap = function (m) { this.options.map = m; };
  Overlay.prototype.addListener = function () {};
  function Map(el) { el.setAttribute("data-fake-map", "true"); }
  Map.prototype.fitBounds = function () {};
  function LatLngBounds() {}
  LatLngBounds.prototype.extend = function () {};
  window.google = { maps: { Map: Map, Polyline: Overlay, Marker: Overlay, LatLngBounds: LatLngBounds,
    SymbolPath: { CIRCLE: 0 }, importLibrary: function () { return Promise.resolve({}); } } };
  window.__fenemeMapsReady();
})();`;

function painel(): Cypress.Chainable<JQuery<HTMLElement>> {
  return cy.get("@qaDelivery").then((delivery: any) => cy.get(`[data-cy=automatic-routes-${delivery.id}]`));
}

function abrir(): void {
  painel().find("[data-cy=routes-announcement]").should("exist").and("have.text", "");
  painel().find("[data-cy=generate-routes]").click();
  cy.wait("@automaticRoutes");
}

Given("que a comparação térmica de 3 rotas é exibida no mapa", () => {
  cy.intercept("GET", "https://maps.googleapis.com/maps/api/js*", {
    statusCode: 200, headers: { "content-type": "text/javascript" }, body: FAKE_MAPS_SCRIPT,
  });
  cy.intercept("POST", "**/api/deliveries/*/automatic-routes/", { statusCode: 200, body: RESPONSE }).as("automaticRoutes");
});

When("o Gestor abre a comparação em viewport de 360 pixels", () => {
  cy.viewport(360, 800);
  abrir();
});

Then("cada rota é identificada pelo número e pelo nome, além da cor", () => {
  painel().find("[data-cy=automatic-route-item]").should("have.length", 3).each(($item, index) => {
    const route = ROUTES[index];
    cy.wrap($item).find(".route-swatch").should("have.text", String(route.id));
    cy.wrap($item).should("contain.text", `Rota ${route.id}`).and("contain.text", route.description);
  });
});

Then("a rota destacada é identificada pelo texto do selo", () => {
  painel().find(".thermal-flag").should("have.length", 1)
    .and("have.text", "Menor exposição ao calor")
    .closest("[data-cy=automatic-route-item]").should("have.attr", "data-route-id", "2");
  painel().find("[data-cy=thermal-recommendation]").should("contain.text", "Escolha a Rota 2");
});

Then("a legenda do mapa descreve as rotas em texto", () => {
  painel().find("[data-cy=map-legend]")
    .should("contain.text", "Rota 1: linha azul com o número 1")
    .and("contain.text", "Rota 2: linha âmbar com o número 2")
    .and("contain.text", "Rota 3: linha roxo com o número 3");
});

Then("o guia explica os indicadores em texto", () => {
  cy.get("[data-cy=thermal-explanation]").first().within(() => {
    cy.get("summary").should("contain.text", "Como interpretar");
    for (const termo of ["Máxima (°C)", "Média (°C)", "Minutos acima do limite", "Grau-hora (°C·h)", "menor grau-hora"]) {
      cy.root().should("contain.text", termo);
    }
  });
});

Then("os controles da comparação são botões nativos sem ordem de tabulação forçada", () => {
  cy.document().then((doc) => {
    const positivos = Array.from(doc.querySelectorAll("[tabindex]")).filter((el) => Number(el.getAttribute("tabindex")) > 0);
    expect(positivos, "sem tabindex positivo").to.have.length(0);
  });
  painel().find("[data-cy=generate-routes], [data-cy=automatic-route-toggle]").each(($el) => {
    expect($el.prop("tagName")).to.eq("BUTTON");
    expect($el.attr("type")).to.eq("button");
  });
});

Then("a rota selecionada informa o estado pressionado", () => {
  painel().find("[data-cy=automatic-route-toggle]").eq(1).click()
    .should("have.attr", "aria-pressed", "true").and("contain.text", "destacada");
  painel().find("[data-cy=automatic-route-toggle]").eq(0).should("have.attr", "aria-pressed", "false");
});

Then("os controles mostram contorno de foco", () => {
  // Regra :focus-visible presente e com contraste suficiente; a navegação real
  // com Tab está no relatório da FT-101.
  cy.document().then((doc) => {
    const regras = Array.from(doc.styleSheets).flatMap((sheet) => {
      try { return Array.from(sheet.cssRules).map((rule) => rule.cssText); } catch { return []; }
    });
    const foco = regras.filter((texto) => texto.includes(":focus-visible") && texto.includes("outline: rgb(26, 115, 232) solid 3px"));
    expect(foco.length, "regra de foco visível").to.be.greaterThan(0);
    expect(foco.join(" "), "cobre botões e campos").to.include("button").and.to.include("select");
  });
});

When("envio o cadastro com destino igual à origem", () => {
  cy.get("[data-cy=delivery-origin] option").eq(1).invoke("text").then((cidade) => {
    cy.get("[data-cy=delivery-origin]").select(cidade);
    cy.get("[data-cy=delivery-destination]").select(cidade);
  });
  cy.get("[data-cy=delivery-cargo-type]").select(1);
  // O máximo permitido (agora + 5 dias) é um horário válido para a RN-09.
  cy.get("[data-cy=delivery-departure]").invoke("attr", "max").then((max) => {
    const valor = String(max);
    cy.get("[data-cy=delivery-departure]").then(($input) => {
      const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value")!.set!;
      setter.call($input[0], valor);
      $input[0].dispatchEvent(new Event("input", { bubbles: true }));
    });
  });
  cy.contains("label", "Descrição da carga").find("textarea").type("Carga FT-101");
  cy.contains("button", "Cadastrar entrega").click();
});

Then("o foco vai para o campo de destino", () => {
  cy.focused().should("have.attr", "data-cy", "delivery-destination");
});

Then("o campo de destino aponta para a mensagem de erro anunciada", () => {
  cy.get("[data-cy=delivery-destination]").should("have.attr", "aria-invalid", "true")
    .and("have.attr", "aria-describedby", "destination-error");
  cy.get("#destination-error").should("have.attr", "role", "alert")
    .and("have.text", "O destino deve ser diferente da origem.");
});

Then("a região de status anuncia o total de rotas e a rota indicada", () => {
  painel().find("[data-cy=routes-announcement]")
    .should("have.attr", "role", "status")
    .and("contain.text", "3 rotas encontradas")
    .and("contain.text", "Rota 2 indicada: menor exposição ao calor.");
});

When("a busca de rotas falha", () => {
  cy.intercept("POST", "**/api/deliveries/*/automatic-routes/", { statusCode: 503, body: { detail: "falha" } }).as("a11yRoutesFail");
  painel().find("[data-cy=generate-routes]").click();
  cy.wait("@a11yRoutesFail");
});

Then("a falha é exibida em uma mensagem de alerta", () => {
  painel().find("[data-cy=automatic-route-error]").should("have.attr", "role", "alert")
    .and("contain.text", "Não foi possível obter as rotas agora");
});

Then("a página não rola na horizontal", () => {
  cy.window().then((win) => {
    expect(win.document.documentElement.scrollWidth, "largura da página").to.be.at.most(win.innerWidth);
  });
});

Then("a lista de rotas, o selo e a legenda continuam visíveis", () => {
  painel().find("[data-cy=automatic-route-item]").should("have.length", 3).each(($item) => {
    const box = $item[0].getBoundingClientRect();
    expect(box.left, "item dentro do viewport").to.be.at.least(0);
    expect(box.right, "item dentro do viewport").to.be.at.most(360);
  });
  painel().find(".thermal-flag").should("be.visible");
  painel().find("[data-cy=map-legend]").should("be.visible");
});
