// FT-79 / Q-11 — confere na tela os 20 casos parametrizados da comparação
// térmica. A resposta da API é a do teste Django (fixture q11-casos.json), então
// o E2E mede a apresentação sem chamadas ao Google ou à Open-Meteo.
import { Given, Then } from "@badeball/cypress-cucumber-preprocessor";

type Termico = { max_c: number; average_c: number; minutes_above_limit: number; degree_hours: number };
type Caso = {
  codigo: string;
  destaque: number | null;
  resposta: {
    routes: Array<{ id: number; thermal: Termico | null }>;
    thermal: {
      limit_c: number | null;
      source: string;
      limit_source_name: string | null;
      limit_source_url: string | null;
      limit_reference: string | null;
      limit_is_derived: boolean | null;
      notice: string;
      comparison_notice: string;
      highlighted_route_id: number | null;
    };
  };
};

const numero = (valor: number, casas = 1) => valor.toLocaleString("pt-BR", { maximumFractionDigits: casas });

function painel(): Cypress.Chainable<JQuery<HTMLElement>> {
  return cy.get("@qaDelivery").then((delivery: any) => cy.get(`[data-cy=automatic-routes-${delivery.id}]`));
}

function casoAtual(): Cypress.Chainable<Caso> {
  return cy.get<Caso>("@q11Caso");
}

Given("que a comparação térmica retorna o caso {string} do Q-11", (codigo: string) => {
  cy.fixture("q11-casos.json").then((casos: Caso[]) => {
    const caso = casos.find((item) => item.codigo === codigo);
    expect(caso, `caso ${codigo} na fixture`).to.exist;
    cy.wrap(caso).as("q11Caso");
    cy.intercept("POST", "**/api/deliveries/*/automatic-routes/", {
      statusCode: 200,
      body: { ...caso!.resposta, cached: false },
    }).as("automaticRoutes");
  });
});

Then("a tela mostra limite, fonte e avisos do caso", () => {
  casoAtual().then(({ resposta: { thermal } }) => {
    const resumo = painel().find("[data-cy=thermal-summary]").should("be.visible");
    if (thermal.limit_c === null) {
      resumo.and("not.contain.text", "Limite de referência da carga:");
      painel().find("[data-cy=thermal-limit]").should("not.exist");
    } else {
      resumo.and("contain.text", `Limite de referência da carga: ${numero(thermal.limit_c)} °C`);
      const limite = painel().find("[data-cy=thermal-limit]").should("be.visible");
      if (thermal.limit_reference) limite.and("contain.text", thermal.limit_reference);
      if (thermal.limit_is_derived) {
        limite.and("contain.text", "limite derivado");
      } else {
        limite.and("not.contain.text", "limite derivado");
      }
      if (thermal.limit_source_name && thermal.limit_source_url) {
        limite.find("a").should("have.text", thermal.limit_source_name)
          .and("have.attr", "href", thermal.limit_source_url);
      }
    }
    painel().find("[data-cy=forecast-source]")
      .should("contain.text", `Fonte da previsão: ${thermal.source}.`);
    const aviso = thermal.limit_c === null
      ? painel().find("[data-cy=thermal-missing-input]")
      : cy.get("[data-cy=thermal-notice]");
    aviso.should("have.text", thermal.notice);
    if (thermal.comparison_notice) {
      painel().find("[data-cy=thermal-comparison-notice]").should("be.visible")
        .and("contain.text", thermal.comparison_notice);
    } else {
      painel().find("[data-cy=thermal-comparison-notice]").should("not.exist");
    }
  });
});

Then("a tela mostra os indicadores de cada rota do caso", () => {
  casoAtual().then(({ resposta: { routes } }) => {
    routes.forEach((rota) => {
      const item = painel().find(`[data-cy=automatic-route-item][data-route-id=${rota.id}]`);
      if (!rota.thermal) {
        item.find("[data-cy=route-thermal-metrics]").should("not.exist");
        return;
      }
      item.find("[data-cy=route-thermal-metrics]")
        .should("contain.text", `Máx. ${numero(rota.thermal.max_c)} °C`)
        .and("contain.text", `média ${numero(rota.thermal.average_c)} °C`)
        .and("contain.text", `Acima do limite: ${numero(rota.thermal.minutes_above_limit)} min`)
        .and("contain.text", `${numero(rota.thermal.degree_hours, 2)} °C·h`);
    });
  });
});

Then("a tela destaca somente a rota esperada e explica o motivo", () => {
  casoAtual().then(({ destaque, resposta: { routes, thermal } }) => {
    if (destaque === null) {
      painel().find(".thermal-flag").should("not.exist");
      painel().find("[data-cy=thermal-recommendation]").should("not.exist");
      return;
    }
    painel().find("[data-cy=thermal-recommendation]").should("be.visible")
      .and("contain.text", `Escolha a Rota ${destaque}`)
      .and("contain.text", "menor exposição ao calor");
    painel().find(".thermal-flag").should("have.length", 1);
    painel().find(`[data-cy=automatic-route-item][data-route-id=${destaque}]`)
      .should("contain.text", "Menor exposição ao calor");
    if (thermal.limit_c !== null) {
      cy.get("[data-cy=thermal-explanation]").should("have.length", 1).then(($guide) => {
        if (!$guide.prop("open")) cy.wrap($guide).find("summary").click();
      });
      cy.get("[data-cy=thermal-explanation]").should("be.visible")
        .and("contain.text", "menor grau-hora")
        .and("contain.text", "0,5 °C·h")
        .and("contain.text", "menor média");
    }
    expect(routes.some((rota) => rota.id === destaque), "rota destacada existe").to.eq(true);
  });
});
