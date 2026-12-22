// FT-57 / US-09 — a API de rotas e a previsão são simuladas para que o E2E
// valide a apresentação sem chamadas externas.
import { Given, Then } from "@badeball/cypress-cucumber-preprocessor";

const ROUTES = [
  { id: 1, distance_km: 125.4, duration_minutes: 108.5, description: "BR-230",
    encoded_polyline: "zfck@rc_zE{~Ds_v@_yF_ry@ozDoyo@s`Ag`g@" },
  { id: 2, distance_km: 141.2, duration_minutes: 131, description: "PB-095 e BR-101",
    encoded_polyline: "zfck@rc_zEbpLsbr@ozDoggAoqPovs@cyJwjY" },
  { id: 3, distance_km: 152.8, duration_minutes: 140.25, description: "PB-066 e BR-230",
    encoded_polyline: "zfck@rc_zE{oXsnb@otL_ry@nzDojcAzrJg`g@" },
];

const THERMAL = [
  { max_c: 26.0, average_c: 25.0, minutes_above_limit: 70, degree_hours: 2.3 },
  { max_c: 24.0, average_c: 23.5, minutes_above_limit: 20, degree_hours: 0.4 },
  { max_c: 28.0, average_c: 26.0, minutes_above_limit: 90, degree_hours: 4.1 },
];

function panel(): Cypress.Chainable<JQuery<HTMLElement>> {
  return cy.get("@qaDelivery").then((delivery: any) => cy.get(`[data-cy=automatic-routes-${delivery.id}]`));
}

Given("que a comparação térmica encontrou indicadores para 3 rotas", () => {
  cy.intercept("POST", "**/api/deliveries/*/automatic-routes/", {
    statusCode: 200,
    body: {
      routes: ROUTES.map((route, index) => ({ ...route, thermal: THERMAL[index] })),
      notice: "",
      cached: false,
      thermal: {
        limit_c: 23,
        source: "Open-Meteo",
        limit_source_name: "Embrapa Suínos e Aves, IT 37",
        limit_source_url: "https://example.org/fonte-limite",
        limit_reference: "Faixa de conforto térmico de 20–23 °C",
        limit_is_derived: false,
        notice: "Temperatura prevista do ambiente (Open-Meteo), não temperatura medida da carga.",
        comparison_notice: "",
        highlighted_route_id: 2,
      },
    },
  }).as("automaticRoutes");
});

Given("que a comparação térmica está incompleta", () => {
  cy.intercept("POST", "**/api/deliveries/*/automatic-routes/", {
    statusCode: 200,
    body: {
      routes: ROUTES.map((route) => ({ ...route, thermal: null })),
      notice: "",
      cached: false,
      thermal: {
        limit_c: 23,
        source: "Open-Meteo",
        notice: "Temperatura prevista do ambiente (Open-Meteo), não temperatura medida da carga.",
        comparison_notice: "Não foi possível indicar a melhor rota: faltam previsões de temperatura para uma ou mais rotas.",
        highlighted_route_id: null,
      },
    },
  }).as("automaticRoutes");
});

Given("que a previsão do tempo falhou somente na rota 2", () => {
  cy.intercept("POST", "**/api/deliveries/*/automatic-routes/", {
    statusCode: 200,
    body: {
      routes: ROUTES.map((route, index) => ({
        ...route,
        thermal: route.id === 2 ? null : THERMAL[index],
        thermal_notice: route.id === 2 ? "Previsão do tempo indisponível no momento." : "",
      })),
      notice: "",
      cached: false,
      thermal: {
        limit_c: 23,
        source: "Open-Meteo",
        notice: "Temperatura prevista do ambiente (Open-Meteo), não temperatura medida da carga.",
        comparison_notice: "Não foi possível indicar a melhor rota: o serviço de previsão do tempo está indisponível no momento. Tente gerar as rotas novamente em alguns minutos.",
        highlighted_route_id: null,
      },
    },
  }).as("automaticRoutes");
});

Given("que a comparação térmica não tem tipo de carga ou horário de saída", () => {
  cy.intercept("POST", "**/api/deliveries/*/automatic-routes/", {
    statusCode: 200,
    body: {
      routes: ROUTES.map((route) => ({ ...route, thermal: null })),
      notice: "",
      cached: false,
      thermal: {
        limit_c: null,
        source: "Open-Meteo",
        notice: "Informe o tipo de carga e o horário de saída para comparar a exposição térmica.",
        comparison_notice: "",
        highlighted_route_id: null,
      },
    },
  }).as("automaticRoutes");
});

Then("cada rota exibe seus indicadores térmicos", () => {
  panel().find("[data-cy=route-thermal-metrics]").should("have.length", 3)
    .first().should("contain.text", "Máx. 26 °C")
    .and("contain.text", "2,3 °C·h");
  panel().find("[data-cy=forecast-source]").should("contain.text", "Open-Meteo");
  cy.get("[data-cy=thermal-notice]")
    .should("contain.text", "Temperatura prevista do ambiente")
    .and("contain.text", "não temperatura medida da carga");
  cy.get("[data-cy=thermal-explanation]").should("have.length", 1).then(($guide) => {
    if (!$guide.prop("open")) cy.wrap($guide).find("summary").click();
  });
  cy.get("[data-cy=thermal-explanation]")
    .should("contain.text", "menor grau-hora")
    .and("contain.text", "0,5 °C·h")
    .and("contain.text", "a mais rápida")
    .and("contain.text", "menor média")
    .and("contain.text", "Grau-hora")
    .and("contain.text", "Minutos acima do limite");
  panel().find("[data-cy=thermal-limit]")
    .should("contain.text", "23 °C")
    .and("contain.text", "Faixa de conforto térmico de 20–23 °C")
    .find("a").should("have.attr", "href", "https://example.org/fonte-limite")
    .and("contain.text", "Embrapa Suínos e Aves, IT 37");
});

Then("a rota 2 recebe o selo de menor exposição ao calor", () => {
  panel().find("[data-cy=thermal-recommendation]")
    .should("be.visible").and("contain.text", "Escolha a Rota 2");
  panel().find("[data-cy=automatic-route-item][data-route-id=2]")
    .should("contain.text", "Menor exposição ao calor");
  panel().find("[data-cy=automatic-route-item][data-route-id=1]")
    .should("not.contain.text", "Menor exposição ao calor");
});

Then("as rotas 1 e 3 exibem seus indicadores térmicos", () => {
  [1, 3].forEach((id) => {
    panel().find(`[data-cy=automatic-route-item][data-route-id=${id}]`)
      .find("[data-cy=route-thermal-metrics]").should("be.visible");
  });
  panel().find("[data-cy=route-thermal-missing]").should("have.length", 1);
});

Then("a rota 2 informa que a previsão do tempo está indisponível", () => {
  panel().find("[data-cy=automatic-route-item][data-route-id=2]")
    .should("contain.text", "Previsão do tempo indisponível no momento.")
    .find("[data-cy=route-thermal-metrics]").should("not.exist");
  panel().find("[data-cy=thermal-comparison-notice]")
    .should("be.visible").and("contain.text", "indisponível");
});

Then("o painel informa que a comparação térmica está incompleta", () => {
  panel().find("[data-cy=thermal-comparison-notice]")
    .should("be.visible").and("contain.text", "melhor rota")
    .and("contain.text", "faltam previsões");
});

Then("nenhuma rota recebe o selo de menor exposição ao calor", () => {
  panel().find(".thermal-flag").should("not.exist");
});

Then("o painel térmico informa que faltam dados para a comparação", () => {
  panel().find("[data-cy=thermal-summary]").should("be.visible")
    .and("contain.text", "Informe o tipo de carga e o horário de saída")
    .and("not.contain.text", "Limite da carga:");
});
