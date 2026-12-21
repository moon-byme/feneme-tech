import type {
  AutomaticRoutesResponse,
  CargoType,
  City,
  DailyForecast,
  Delivery,
  DeliveryStatus,
  DeliveryStatusHistoryResponse,
  DriverOption,
  LoginResponse,
  ReferenceLocation,
} from "./types";

const API_BASE =
  import.meta.env.VITE_API_BASE_URL ||
  (import.meta.env.DEV ? "http://localhost:8000/api" : "/api");

export class ApiError extends Error {
  constructor(message: string, public status?: number) {
    super(message);
    this.name = "ApiError";
  }
}

// FT-134 / QA-R2-02: nomes dos campos usados quando a API recusa mais de um campo.
const FIELD_LABELS: Record<string, string> = {
  origin_city: "Origem",
  destination_city: "Destino",
  cargo_description: "Descrição da carga",
  cargo_type: "Tipo de carga",
  departure_at: "Data e hora de saída",
  driver_id: "Motorista",
  status: "Status",
};

function messagesOf(value: unknown): string[] {
  if (typeof value === "string") return [value];
  if (Array.isArray(value)) return value.flatMap(messagesOf);
  if (value && typeof value === "object") return Object.values(value).flatMap(messagesOf);
  return [];
}

function errorMessage(data: unknown): string {
  if (typeof data === "string") return data;
  if (data && typeof data === "object") {
    const record = data as Record<string, unknown>;
    if (typeof record.detail === "string") return record.detail;
    // QA-R2-02: mostra todas as mensagens, não só a do primeiro campo.
    const fields = Object.entries(record)
      .map(([field, value]) => [field, messagesOf(value)] as const)
      .filter(([, messages]) => messages.length > 0);
    if (fields.length === 1) return fields[0][1].join(" ");
    if (fields.length > 1) {
      return fields
        .map(([field, messages]) => (FIELD_LABELS[field] ? `${FIELD_LABELS[field]}: ` : "") + messages.join(" "))
        .join(" ");
    }
  }
  return "Não foi possível concluir a operação. Tente novamente.";
}

async function request<T>(path: string, token?: string, init: RequestInit = {}): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`${API_BASE}${path}`, {
      ...init,
      headers: {
        "Content-Type": "application/json",
        ...(token ? { Authorization: `Bearer ${token}` } : {}),
        ...init.headers,
      },
    });
  } catch {
    throw new ApiError("Não foi possível conectar à API. Confira se o back-end está em execução.");
  }
  const data = response.status === 204 ? null : await response.json().catch(() => null);
  if (!response.ok) throw new ApiError(errorMessage(data), response.status);
  return data as T;
}

export const api = {
  logout(access: string, refresh: string) {
    return request<void>("/auth/logout/", access, {
      method: "POST",
      body: JSON.stringify({ refresh }),
    });
  },
  login(username: string, password: string) {
    return request<LoginResponse>("/auth/login/", undefined, {
      method: "POST",
      body: JSON.stringify({ username, password }),
    });
  },
  listDeliveries(token: string, signal?: AbortSignal) {
    return request<Delivery[]>("/deliveries/", token, { signal });
  },
  getDeliveryStatusHistory(token: string, deliveryId: number) {
    return request<DeliveryStatusHistoryResponse>(
      `/deliveries/${deliveryId}/status-history/`, token,
    );
  },
  listCargoTypes(token: string, signal?: AbortSignal) {
    return request<CargoType[]>("/tipos-carga/", token, { signal });
  },
  listDrivers(token: string) {
    return request<DriverOption[]>("/drivers/", token);
  },
  updateDeliveryStatus(token: string, deliveryId: number, status: DeliveryStatus) {
    return request<Delivery>(`/deliveries/${deliveryId}/update-status/`, token, {
      method: "POST",
      body: JSON.stringify({ status }),
    });
  },
  listCities(token: string) {
    return request<City[]>("/cidades/", token);
  },
  createDelivery(
    token: string,
    input: {
      origin_city: number;
      destination_city: number;
      cargo_description: string;
      cargo_type: number;
      departure_at: string;
    },
  ) {
    return request<Delivery>("/deliveries/", token, {
      method: "POST",
      body: JSON.stringify(input),
    });
  },
  assignDriver(token: string, deliveryId: number, driverId: number) {
    return request<Delivery>(`/deliveries/${deliveryId}/assign-driver/`, token, {
      method: "POST",
      body: JSON.stringify({ driver_id: driverId }),
    });
  },
  listReferenceLocations(token: string) {
    return request<ReferenceLocation[]>("/weather/locations/", token);
  },
  getForecast(token: string, location: string) {
    return request<DailyForecast>(`/weather/forecast/?location=${encodeURIComponent(location)}`, token);
  },
  generateAutomaticRoutes(token: string, deliveryId: number) {
    return request<AutomaticRoutesResponse>(`/deliveries/${deliveryId}/automatic-routes/`, token, {
      method: "POST",
    });
  },
};
