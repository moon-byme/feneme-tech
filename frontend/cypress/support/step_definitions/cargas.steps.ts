import { When, Then } from "@badeball/cypress-cucumber-preprocessor";

When("consulto o catálogo de tipos de carga", () => {
  cy.get("[data-cy=cargo-catalog-panel]").scrollIntoView().should("be.visible");
});

Then("vejo os 7 tipos de carga com categoria, limite e fonte", () => {
  cy.get("[data-cy=cargo-type-row]").should("have.length", 7);
  cy.contains("[data-cy=cargo-type-row]", "Tomate (maduro-verde)")
    .should("contain.text", "Hortifrúti")
    .and("contain.text", "27,0 °C")
    .find("a[href^='https://']")
    .should("have.attr", "target", "_blank");
});

Then("o limite derivado aparece identificado", () => {
  cy.get("[data-cy=derived-limit]").should("have.length", 1);
  cy.contains("[data-cy=cargo-type-row]", "Cosméticos e produtos de higiene")
    .find("[data-cy=derived-limit]")
    .should("contain.text", "limite derivado");
});

// FT-129 — a tabela rola dentro de .table-scroll; a página não pode ganhar rolagem horizontal.
When("consulto o catálogo de tipos de carga em viewport de 360 pixels", () => {
  cy.viewport(360, 800);
  cy.get("[data-cy=cargo-catalog-panel]").scrollIntoView().should("be.visible");
  cy.get("[data-cy=cargo-type-row]").should("have.length", 7);
});

Then("a página não tem rolagem horizontal", () => {
  cy.document().should((doc) => {
    const root = doc.documentElement;
    expect(root.scrollWidth, "largura rolável da página").to.be.at.most(root.clientWidth);
  });
});

Then("a tabela do catálogo continua rolável dentro do próprio contêiner", () => {
  cy.get("[data-cy=cargo-catalog]").parent(".table-scroll").should(($scroll) => {
    const scroll = $scroll[0];
    expect(getComputedStyle(scroll).overflowX).to.eq("auto");
    expect(scroll.scrollWidth, "tabela mais larga que o contêiner").to.be.greaterThan(scroll.clientWidth);
  });
});
