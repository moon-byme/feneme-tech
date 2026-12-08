// US-18 (FT-120) — Visualizar as rotas no mapa.
// O endpoint de rotas automáticas (US-17) e o script da Maps JavaScript API são
// simulados com cy.intercept; o mapa falso registra em window.__fenemeFakeMaps
// as polilinhas e os marcadores que a tela criaria no mapa do Google.
import { Given, When, Then } from "@badeball/cypress-cucumber-preprocessor";

type FakeOverlay = { options: Record<string, any> };
type FakeMaps = { maps: number; polylines: FakeOverlay[]; markers: FakeOverlay[] };

// Polilinhas fictícias entre Campina Grande e João Pessoa (formato Encoded Polyline).
const ROTAS = [
  { id: 1, distance_km: 125.4, duration_minutes: 108.5, description: "BR-230",
    encoded_polyline: "zfck@rc_zE{~Ds_v@_yF_ry@ozDoyo@s`Ag`g@" },
  { id: 2, distance_km: 141.2, duration_minutes: 131, description: "PB-095 e BR-101",
    encoded_polyline: "zfck@rc_zEbpLsbr@ozDoggAoqPovs@cyJwjY" },
  { id: 3, distance_km: 152.8, duration_minutes: 140.25, description: "PB-066 e BR-230",
    encoded_polyline: "zfck@rc_zE{oXsnb@otL_ry@nzDojcAzrJg`g@" },
];

// Substituto mínimo da Maps JavaScript API: mesma interface usada pelo RouteMap.
const FAKE_MAPS_SCRIPT = `
(function () {
  var record = window.__fenemeFakeMaps = { maps: 0, polylines: [], markers: [] };
  function Overlay(list, options) { this.options = Object.assign({}, options); this.listeners = {}; list.push(this); }
  Overlay.prototype.setOptions = function (o) { Object.assign(this.options, o); };
  Overlay.prototype.setMap = function (m) { this.options.map = m; };
  Overlay.prototype.addListener = function (name, fn) { this.listeners[name] = fn; };
  function Polyline(o) { Overlay.call(this, record.polylines, o); }
  Polyline.prototype = Object.create(Overlay.prototype);
  function Marker(o) { Overlay.call(this, record.markers, o); }
  Marker.prototype = Object.create(Overlay.prototype);
  function Map(el) { record.maps += 1; el.setAttribute("data-fake-map", "true"); }
  Map.prototype.fitBounds = function () {};
  function LatLngBounds() {}
  LatLngBounds.prototype.extend = function () {};
  window.google = { maps: { Map: Map, Polyline: Polyline, Marker: Marker, LatLngBounds: LatLngBounds,
    SymbolPath: { CIRCLE: 0 }, importLibrary: function () { return Promise.resolve({}); } } };
  window.__fenemeMapsReady();
})();`;

function simularMapa(): void {
  cy.intercept("GET", "https://maps.googleapis.com/maps/api/js*", {
    statusCode: 200, headers: { "content-type": "text/javascript" }, body: FAKE_MAPS_SCRIPT,
  }).as("mapsScript");
}

function simularRotas(routes: typeof ROTAS, notice = ""): void {
  cy.intercept("POST", "**/api/deliveries/*/automatic-routes/", {
    statusCode: 200, body: { routes, notice, cached: false },
  }).as("automaticRoutes");
}

function painel(): Cypress.Chainable<JQuery<HTMLElement>> {
  return cy.get("@qaDelivery").then((delivery: any) => cy.get(`[data-cy=automatic-routes-${delivery.id}]`));
}

function mapaFalso(): Cypress.Chainable<FakeMaps> {
  return cy.window().its("__fenemeFakeMaps") as unknown as Cypress.Chainable<FakeMaps>;
}

function abrirComparacao(): void {
  painel().find("[data-cy=generate-routes]").click();
  cy.wait("@automaticRoutes");
}

function conferirMapaMontado(): void {
  painel().find("[data-cy=map-unavailable]").should(($aviso) => {
    expect($aviso, "mapa montado (o build precisa de VITE_GOOGLE_MAPS_JS_KEY com qualquer valor)").to.have.length(0);
  });
  painel().find("[data-cy=route-map]").should("have.attr", "data-fake-map", "true");
}

Given("que o sistema encontrou 3 rotas para a entrega", () => {
  simularMapa();
  simularRotas(ROTAS);
});

When("o Gestor abre a comparação", () => {
  abrirComparacao();
});

Then("o mapa mostra as 3 rotas em cores diferentes e os marcadores de origem e destino", () => {
  conferirMapaMontado();
  mapaFalso().should((fake) => {
    expect(fake.maps, "um único mapa criado").to.eq(1);
    const visiveis = fake.polylines.filter((line) => line.options.map);
    expect(visiveis, "polilinhas no mapa").to.have.length(3);
    const cores = new Set(visiveis.map((line) => line.options.strokeColor));
    expect(cores.size, "uma cor por rota").to.eq(3);
    const rotulos = fake.markers.filter((m) => m.options.map).map((m) =>
      typeof m.options.label === "string" ? m.options.label : m.options.label?.text);
    expect(rotulos, "marcadores A, B e números das rotas").to.include.members(["A", "B", "1", "2", "3"]);
  });
});

Then("a lista ao lado mostra km, minutos e rodovias de cada rota", () => {
  painel().find("[data-cy=automatic-route-item]").should("have.length", 3).each(($item, index) => {
    const rota = ROTAS[index];
    cy.wrap($item).should("contain.text", `Rota ${rota.id}`)
      .and("contain.text", `${rota.distance_km.toLocaleString("pt-BR")} km`)
      .and("contain.text", `${rota.duration_minutes.toLocaleString("pt-BR")} min`)
      .and("contain.text", rota.description);
  });
});

Given("que o mapa exibe 3 rotas", () => {
  simularMapa();
  simularRotas(ROTAS);
  abrirComparacao();
  conferirMapaMontado();
  mapaFalso().its("polylines").should("have.length", 3);
});

When("o Gestor seleciona a rota 2 na lista", () => {
  painel().find("[data-cy=automatic-route-item][data-route-id=2] [data-cy=automatic-route-toggle]").click();
});

Then("a rota 2 fica destacada e as demais ficam esmaecidas", () => {
  painel().find("[data-cy=automatic-route-item][data-route-id=2]").should("have.class", "is-active")
    .find("[data-cy=automatic-route-toggle]").should("have.attr", "aria-pressed", "true");
  painel().find("[data-cy=automatic-route-item][data-route-id=1]").should("have.class", "is-dimmed");
  painel().find("[data-cy=automatic-route-item][data-route-id=3]").should("have.class", "is-dimmed");
  mapaFalso().should((fake) => {
    const [r1, r2, r3] = fake.polylines.map((line) => line.options);
    expect(r2.strokeOpacity, "rota 2 destacada").to.eq(1);
    expect(r2.strokeWeight).to.be.greaterThan(r1.strokeWeight);
    expect(r1.strokeOpacity, "rota 1 esmaecida").to.be.lessThan(0.5);
    expect(r3.strokeOpacity, "rota 3 esmaecida").to.be.lessThan(0.5);
  });
});

Given("que a Maps JavaScript API não carregou", () => {
  cy.intercept("GET", "https://maps.googleapis.com/maps/api/js*", { forceNetworkError: true }).as("mapsScript");
  simularRotas(ROTAS);
});

Then("a lista de rotas continua disponível com aviso de mapa indisponível", () => {
  painel().find("[data-cy=map-unavailable]").should("be.visible").and("contain.text", "Mapa indisponível");
  painel().find("[data-cy=automatic-route-item]").should("have.length", 3);
  painel().find("[data-cy=automatic-route-error]").should("not.exist");
});

Given("que o sistema encontrou {int} rotas e o aviso {string}", (quantidade: number, aviso: string) => {
  simularMapa();
  simularRotas(ROTAS.slice(0, quantidade), aviso);
});

Then("o painel mostra o aviso {string}", (aviso: string) => {
  painel().find("[data-cy=automatic-route-notice]").should("have.text", aviso);
});

Then("o mapa e a lista mostram {int} rotas", (quantidade: number) => {
  conferirMapaMontado();
  painel().find("[data-cy=automatic-route-item]").should("have.length", quantidade);
  mapaFalso().should((fake) => {
    expect(fake.polylines.filter((line) => line.options.map)).to.have.length(quantidade);
  });
});
