// FT-134 — reteste dos achados QA-R2-01, QA-R2-02 e QA-R2-03.
import { Given, Then, When } from "@badeball/cypress-cucumber-preprocessor";

const ERROS = {
  origin_city: ["Cidade inexistente. Selecione uma cidade da lista."],
  cargo_type: ["Tipo de carga inexistente. Selecione um tipo do catálogo."],
  departure_at: ["A saída deve ser pelo menos 1 hora à frente do horário atual."],
};
const ROTULOS = ["Origem", "Tipo de carga", "Data e hora de saída"];

function cartaoPrevisao(): Cypress.Chainable<JQuery<HTMLElement>> {
  return cy.get("@qaDelivery").then((delivery: any) => cy.get(`[data-cy=forecast-${delivery.id}]`));
}

Given("que a consulta de entregas falha com HTTP 500", () => {
  cy.intercept("GET", "**/api/deliveries/", { statusCode: 500, body: { detail: "Erro interno." } }).as("listaFalhou");
});

When("o painel de entregas é carregado novamente", () => {
  cy.reload();
  cy.wait("@listaFalhou");
});

Then("o painel informa a falha da consulta", () => {
  cy.get(".delivery-panel [role=alert]").should("contain.text", "Não foi possível consultar as entregas");
});

Then("o painel não afirma que não há entregas cadastradas", () => {
  cy.get(".delivery-panel").should("not.contain.text", "Nenhuma entrega cadastrada");
  cy.get(".delivery-panel .count-badge").should("have.text", "—");
  cy.get(".delivery-panel").should("contain.text", "Tente atualizar a consulta");
});

Given("que a API recusa o cadastro em três campos", () => {
  cy.intercept("POST", "**/api/deliveries/", { statusCode: 400, body: ERROS }).as("cadastroRecusado");
});

When("envio o cadastro recusado", () => {
  cy.contains("button", "Cadastrar entrega").click();
  cy.wait("@cadastroRecusado");
});

Then("a mensagem de erro informa os três campos e suas mensagens", () => {
  cy.get(".global-message.error").should(($erro) => {
    const texto = $erro.text();
    for (const rotulo of ROTULOS) expect(texto).to.contain(`${rotulo}:`);
    for (const mensagem of Object.values(ERROS).flat()) expect(texto).to.contain(mensagem);
  });
});

Given("que a previsão da primeira localidade demora a responder", () => {
  cartaoPrevisao().find("[data-cy=forecast-location] option").should("have.length.greaterThan", 2);
  cartaoPrevisao().find("[data-cy=forecast-location] option").then(($opcoes) => {
    const [a, b] = [$opcoes.eq(1), $opcoes.eq(2)];
    cy.wrap({ slugA: a.val(), nomeA: a.text(), slugB: b.val(), nomeB: b.text() }).as("localidades");
    cy.intercept("GET", "**/api/weather/forecast/*", (req) => {
      const slug = new URL(req.url).searchParams.get("location");
      const nome = slug === a.val() ? a.text() : b.text();
      req.reply({
        statusCode: 200,
        delay: slug === a.val() ? 1500 : 0,
        body: {
          location: { slug, name: nome }, date: "2026-12-21", temperature_max: 31, temperature_min: 22,
          source: "Open-Meteo", notice: "Temperatura ambiente prevista.",
        },
      });
    }).as("previsao");
  });
});

When("consulto a primeira localidade e troco para a segunda antes da resposta", () => {
  cy.get("@localidades").then((l: any) => {
    cartaoPrevisao().find("[data-cy=forecast-location]").select(l.slugA);
    cartaoPrevisao().find("[data-cy=forecast-submit]").click();
    cartaoPrevisao().find("[data-cy=forecast-location]").select(l.slugB);
    cy.wait("@previsao");
  });
});

Then("nenhuma previsão da primeira localidade é exibida", () => {
  cy.wait(300);
  cartaoPrevisao().find("[data-cy=forecast-result]").should("not.exist");
});

Then("a nova consulta mostra a previsão da segunda localidade", () => {
  cy.get("@localidades").then((l: any) => {
    cartaoPrevisao().find("[data-cy=forecast-submit]").should("be.enabled").click();
    cartaoPrevisao().find("[data-cy=forecast-result]").should("contain.text", l.nomeB).and("not.contain.text", l.nomeA);
  });
});
