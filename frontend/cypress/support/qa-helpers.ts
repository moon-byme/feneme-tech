// Funções compartilhadas pelos cenários de regressão da Sprint 1.

export function senhaE2E(): string {
  const senha = Cypress.env("E2E_PASSWORD") as string | undefined;
  if (!senha) {
    throw new Error("Defina CYPRESS_E2E_PASSWORD com a senha das contas fictícias de teste.");
  }
  return senha;
}

export function autenticarComoGestor(): void {
  cy.clearAllSessionStorage();
  cy.visit("/");
  cy.get("[data-cy=login-page]").should("be.visible");
  cy.get("[data-cy=login-username]").clear().type("gestor_e2e");
  cy.get("[data-cy=login-password]").clear().type(senhaE2E(), { log: false });
  cy.get("[data-cy=login-submit]").click();
  cy.get("[data-cy=role-chip]").should("have.text", "Gestor");
}

export function autenticarComoMotorista(): void {
  cy.clearAllSessionStorage();
  cy.visit("/");
  cy.get("[data-cy=login-page]").should("be.visible");
  cy.get("[data-cy=login-username]").clear().type("motorista_e2e");
  cy.get("[data-cy=login-password]").clear().type(senhaE2E(), { log: false });
  cy.get("[data-cy=login-submit]").click();
  cy.get("[data-cy=role-chip]").should("have.text", "Motorista");
}

// US-14 (FT-113): origem e destino vêm da lista fechada de cidades, então não
// identificam uma entrega. A descrição da carga, única por execução, identifica
// o cartão; o alias "qaOrigin" foi mantido para os passos existentes.
export const ORIGEM_TESTE = "Campina Grande - PB";
export const DESTINO_TESTE = "João Pessoa - PB";

// US-16 (FT-117): tipo de carga do catálogo e saída entre agora + 1 h e agora + 5 dias.
const SAO_PAULO_OFFSET_MS = 3 * 60 * 60 * 1000; // America/Sao_Paulo, sem horário de verão

/** Valor do campo datetime-local (horário de São Paulo) para daqui a `horas` horas. */
export function saidaDaquiA(horas: number): string {
  const local = new Date(Date.now() + horas * 60 * 60 * 1000 - SAO_PAULO_OFFSET_MS);
  return local.toISOString().slice(0, 16);
}

export function preencherSaida(valor: string): void {
  // datetime-local não aceita digitação parcial de forma confiável; define o valor e dispara o evento do React.
  cy.get("[data-cy=delivery-departure]").then(($input) => {
    const input = $input[0] as HTMLInputElement;
    const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, "value")!.set!;
    setter.call(input, valor);
    input.dispatchEvent(new Event("input", { bubbles: true }));
  });
}

export function preencherEntregaUnica(): void {
  const carga = `Carga QA ${Date.now()}`;
  cy.wrap(carga).as("qaOrigin");
  cy.contains("label", "Origem").find("select").select(ORIGEM_TESTE);
  cy.contains("label", "Destino").find("select").select(DESTINO_TESTE);
  cy.get("[data-cy=delivery-cargo-type] option").should("have.length.greaterThan", 1);
  cy.get("[data-cy=delivery-cargo-type]").select(1);
  preencherSaida(saidaDaquiA(48));
  cy.contains("label", "Descrição da carga").find("textarea").clear().type(carga);
}

/** IDs das cidades, do tipo de carga e uma saída válida para cadastros feitos pela API. */
export function cidadesDeTeste(token: string) {
  return cy.request({
    method: "GET",
    url: "/api/cidades/",
    headers: { Authorization: `Bearer ${token}` },
  }).then(({ body }: { body: Array<{ id: number; slug: string }> }) => {
    const origem = body.find((city) => city.slug === "campina-grande");
    const destino = body.find((city) => city.slug === "joao-pessoa");
    expect(origem, "Campina Grande na lista de cidades").to.exist;
    expect(destino, "João Pessoa na lista de cidades").to.exist;
    return cy.request({
      method: "GET",
      url: "/api/tipos-carga/",
      headers: { Authorization: `Bearer ${token}` },
    }).then(({ body: tipos }: { body: Array<{ id: number }> }) => {
      expect(tipos, "catálogo de tipos de carga").to.have.length.greaterThan(0);
      return {
        origin_city: origem!.id,
        destination_city: destino!.id,
        cargo_type: tipos[0].id,
        departure_at: new Date(Date.now() + 48 * 60 * 60 * 1000).toISOString(),
      };
    });
  });
}

export function salvarEntregaPelaInterface(): void {
  cy.intercept("POST", "**/api/deliveries/").as("createDelivery");
  cy.contains("button", "Cadastrar entrega").click();
  cy.wait("@createDelivery").then(({ response }) => {
    expect(response?.statusCode).to.eq(201);
    expect(response?.body?.id).to.be.a("number");
    cy.wrap(response?.body).as("qaDelivery");
  });
}
