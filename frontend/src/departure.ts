// US-16 (FT-117) / RN-09: data e hora de saída no fuso America/Sao_Paulo.
// O Brasil não adota horário de verão desde 2019, então o deslocamento é fixo.
export const SAO_PAULO_TZ = "America/Sao_Paulo";
const SAO_PAULO_OFFSET = "-03:00";
const MINUTE = 60_000;
const MIN_ADVANCE_MS = 60 * MINUTE; // agora + 1 h
const MAX_ADVANCE_MS = 5 * 24 * 60 * MINUTE; // agora + 5 dias

export const DEPARTURE_REQUIRED = "Informe a data e a hora de saída.";
export const DEPARTURE_TOO_SOON = "A saída deve ser pelo menos 1 hora à frente do horário atual.";
export const DEPARTURE_TOO_FAR = "A saída deve ser em no máximo 5 dias a partir de agora.";

/** Converte um instante para o formato do campo datetime-local, no horário de São Paulo. */
export function toSaoPauloInput(date: Date): string {
  const parts = Object.fromEntries(
    new Intl.DateTimeFormat("en-CA", {
      timeZone: SAO_PAULO_TZ, year: "numeric", month: "2-digit", day: "2-digit",
      hour: "2-digit", minute: "2-digit", hourCycle: "h23",
    }).formatToParts(date).map((part) => [part.type, part.value]),
  );
  return `${parts.year}-${parts.month}-${parts.day}T${parts.hour}:${parts.minute}`;
}

/** Valor do campo ("AAAA-MM-DDTHH:mm", horário de São Paulo) em ISO 8601 com deslocamento. */
export function inputToIso(value: string): string {
  return `${value}:00${SAO_PAULO_OFFSET}`;
}

/** Limites do campo, arredondados para dentro do intervalo aceito pela API. */
export function departureBounds(now = new Date()) {
  const min = new Date(Math.ceil((now.getTime() + MIN_ADVANCE_MS) / MINUTE) * MINUTE);
  const max = new Date(Math.floor((now.getTime() + MAX_ADVANCE_MS) / MINUTE) * MINUTE);
  return { min: toSaoPauloInput(min), max: toSaoPauloInput(max) };
}

/** Mesma regra do back-end; a API continua sendo a validação definitiva. */
export function departureError(value: string, now = new Date()): string {
  if (!value) return DEPARTURE_REQUIRED;
  const departure = new Date(inputToIso(value)).getTime();
  if (Number.isNaN(departure)) return DEPARTURE_REQUIRED;
  if (departure < now.getTime() + MIN_ADVANCE_MS) return DEPARTURE_TOO_SOON;
  if (departure > now.getTime() + MAX_ADVANCE_MS) return DEPARTURE_TOO_FAR;
  return "";
}

export function formatDeparture(iso: string): string {
  return new Intl.DateTimeFormat("pt-BR", {
    timeZone: SAO_PAULO_TZ, day: "2-digit", month: "2-digit", year: "numeric",
    hour: "2-digit", minute: "2-digit",
  }).format(new Date(iso));
}
