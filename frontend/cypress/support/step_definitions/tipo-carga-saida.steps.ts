import { Given, When, Then } from "@badeball/cypress-cucumber-preprocessor";
import { preencherEntregaUnica, preencherSaida, saidaDaquiA, salvarEntregaPelaInterface } from "../qa-helpers";

// US-16 (FT-117) / RN-09.

Given("preencho origem, destino, tipo de carga e uma saída daqui a 2 dias", () => {
  preencherEntregaUnica();
  cy.get("[data-cy=delivery-cargo-type] option:selected").invoke("text").as("qaCargoTypeLabel");
});

When("salvo a entrega", () => {
  salvarEntregaPelaInterface();
});

// "/" é alternância nas Cucumber Expressions; escapado para casar com o texto literal.
Then("a entrega é gravada com o tipo de carga e a data\\/hora de saída", () => {
  cy.get("@qaDelivery").then((delivery: any) => {
    expect(delivery.cargo_type).to.be.a("number");
    expect(delivery.cargo_type_name).to.be.a("string").and.not.be.empty;
    const horas = (new Date(delivery.departure_at).getTime() - Date.now()) / 3_600_000;
    expect(horas, "saída daqui a ~48 h").to.be.within(47, 49);
    cy.contains("article.delivery-card", delivery.cargo_description).within(() => {
      cy.get("[data-cy=delivery-cargo-departure]")
        .should("contain.text", delivery.cargo_type_name)
        .and("contain.text", "saída em");
    });
  });
  cy.contains("Entrega cadastrada com sucesso").should("be.visible");
});

function preencherComSaida(horas: number) {
  preencherEntregaUnica();
  preencherSaida(saidaDaquiA(horas));
}

Given("preencho a entrega com uma saída daqui a 30 minutos", () => preencherComSaida(0.5));
Given("preencho a entrega com uma saída daqui a 6 dias", () => preencherComSaida(6 * 24));

Given("preencho a entrega sem escolher o tipo de carga", () => {
  preencherEntregaUnica();
  cy.get("[data-cy=delivery-cargo-type]").select("Selecione o tipo de carga");
});

When("tento salvar a entrega com a saída informada", () => {
  cy.intercept("POST", "**/api/deliveries/").as("qaInvalidDeparture");
  cy.contains("button", "Cadastrar entrega").click();
});

function rejeitaCom(mensagem: string) {
  cy.get("[data-cy=delivery-departure]").should("have.attr", "aria-invalid", "true");
  cy.get("[data-cy=delivery-departure-error]").should("be.visible").and("have.text", mensagem);
  cy.get("@qaInvalidDeparture.all").should("have.length", 0);
  cy.contains("Entrega cadastrada com sucesso").should("not.exist");
}

Then("o sistema rejeita e informa que a saída deve ser pelo menos 1 hora à frente", () => {
  rejeitaCom("A saída deve ser pelo menos 1 hora à frente do horário atual.");
});

Then("o sistema rejeita e informa o limite de 5 dias", () => {
  rejeitaCom("A saída deve ser em no máximo 5 dias a partir de agora.");
});

Then("o campo de tipo de carga é indicado como obrigatório", () => {
  cy.get("[data-cy=delivery-cargo-type]").should(($select) => {
    const select = $select[0] as HTMLSelectElement;
    expect(select.validity.valueMissing).to.eq(true);
    expect(select.validationMessage).not.to.be.empty;
  });
  cy.get("@qaInvalidDeparture.all").should("have.length", 0);
  cy.contains("Entrega cadastrada com sucesso").should("not.exist");
});
