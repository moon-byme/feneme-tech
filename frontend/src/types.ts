export type UserRole = "GESTOR" | "MOTORISTA";
export type DeliveryStatus = "PENDENTE" | "EM_TRANSPORTE" | "ENTREGUE";

export const DELIVERY_STATUS_LABELS: Record<DeliveryStatus, string> = {
  PENDENTE: "Pendente",
  EM_TRANSPORTE: "Em transporte",
  ENTREGUE: "Entregue",
};

export interface AuthUser {
  id: number;
  username: string;
  role: UserRole;
}

export interface LoginResponse {
  access: string;
  refresh: string;
  user: AuthUser;
}

export interface DriverOption {
  id: number;
  username: string;
}

export interface Delivery {
  id: number;
  /** Texto "Cidade - UF"; nas entregas anteriores à US-14 pode ser texto livre. */
  origin: string;
  destination: string;
  origin_city: number | null;
  destination_city: number | null;
  /** Entrega anterior à lista de cidades cuja origem ou destino não foi reconhecido. */
  needs_review: boolean;
  cargo_description: string;
  /** US-16 (FT-117): nulos apenas nas entregas cadastradas antes da US-16. */
  cargo_type: number | null;
  cargo_type_name: string | null;
  cargo_type_limit_c: number | null;
  /** ISO 8601; exibido no horário de São Paulo. */
  departure_at: string | null;
  assigned_driver: number | null;
  assigned_driver_username: string | null;
  created_by_username: string;
  status: DeliveryStatus;
  created_at: string;
  updated_at: string;
}

export interface DeliveryStatusChange {
  id: number;
  previous_status: DeliveryStatus;
  new_status: DeliveryStatus;
  changed_by_username: string;
  changed_at: string;
}

export interface DeliveryStatusHistoryResponse {
  delivery_id: number;
  current_status: DeliveryStatus;
  history: DeliveryStatusChange[];
}

export interface ReferenceLocation {
  slug: string;
  name: string;
}

export interface DailyForecast {
  location: ReferenceLocation;
  date: string;
  temperature_max: number;
  temperature_min: number;
  unit: string;
  source: string;
  notice: string;
}

/** US-15 / FT-114: tipo de carga com limite de temperatura de referência e fonte. */
export interface CargoType {
  id: number;
  name: string;
  category: string;
  limit_c: number;
  reference: string;
  source_name: string;
  source_url: string;
  source_type: string;
  is_derived: boolean;
}

/** US-14 / FT-113: cidade da lista fechada, a mesma do cadastro e do clima. */
export interface City {
  id: number;
  name: string;
  uf: string;
  label: string;
  slug: string;
  latitude: number;
  longitude: number;
}


/** FT-118: rota automática retornada pelo backend; polilinha para FT-120. */
export interface AutomaticRoute {
  id: number;
  distance_km: number;
  duration_minutes: number;
  description: string;
  encoded_polyline: string;
  /** FT-57: nulo quando a previsão necessária não está disponível. */
  thermal: RouteThermal | null;
  /** Motivo da ausência de indicadores nesta rota; vazio quando não se aplica. */
  thermal_notice?: string;
}

export interface RouteThermal {
  max_c: number;
  average_c: number;
  minutes_above_limit: number;
  degree_hours: number;
}

export interface ThermalComparison {
  limit_c: number | null;
  source: string;
  limit_source_name: string | null;
  limit_source_url: string | null;
  limit_reference: string | null;
  limit_is_derived: boolean | null;
  notice: string;
  comparison_notice: string;
  highlighted_route_id: number | null;
}

export interface AutomaticRoutesResponse {
  routes: AutomaticRoute[];
  notice: string;
  thermal: ThermalComparison;
  cached: boolean;
}
