// FT-119: verifica que o cadastro/comparação manuais foram retirados
// depois da integração da US-18 (FT-120).
import { Given, When, Then } from "@badeball/cypress-cucumber-preprocessor";

function deliveryId(): Cypress.Chainable<number> {
  return cy.get("@qaDelivery").then((delivery: any) => Number(delivery.id));
}

function sessionToken(): Cypress.Chainable<string> {
  return cy.window().then((win) => {
    const raw = win.sessionStorage.getItem("feneme-session");
    expect(raw, "sessão do Gestor").to.be.a("string");
    return JSON.parse(raw as string).access as string;
  });
}

let legacyGetStatus = 0;
let legacyPostStatus = 0;

When("consulto os endpoints antigos de alternativas manuais", () => {
  deliveryId().then((id) => sessionToken().then((token) => {
    const url = `/api/deliveries/${id}/route-alternatives/`;
    cy.request({
      url, headers: { Authorization: `Bearer ${token}` }, failOnStatusCode: false,
    }).then((response) => { legacyGetStatus = response.status; });
    cy.request({
      method: "POST", url, headers: { Authorization: `Bearer ${token}` },
      body: { distance_km: 100, duration_minutes: 90 }, failOnStatusCode: false,
    }).then((response) => { legacyPostStatus = response.status; });
  }));
});

Then("a API rejeita a consulta e o cadastro manual", () => {
  cy.then(() => {
    expect(legacyGetStatus, "GET legado").to.eq(404);
    expect(legacyPostStatus, "POST legado").to.eq(404);
  });
});

Then("a interface oferece somente a geração automática de rotas", () => {
  deliveryId().then((id) => {
    cy.get(`[data-cy=route-alternatives-${id}]`).should("not.exist");
    cy.get(`[data-cy=automatic-routes-${id}]`)
      .should("exist")
      .find("[data-cy=generate-routes]").should("be.visible");
  });
});
