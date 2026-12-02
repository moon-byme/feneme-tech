import { useState } from "react";
import { api, ApiError } from "../api";
import type { AutomaticRoutesResponse, Delivery } from "../types";

type Props = {
  delivery: Delivery;
  token: string;
  onSessionExpired: () => void;
};

export default function AutomaticRoutes({ delivery, token, onSessionExpired }: Props) {
  const [result, setResult] = useState<AutomaticRoutesResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const needsReview = delivery.needs_review || !delivery.origin_city || !delivery.destination_city;

  async function generate() {
    setLoading(true);
    setError("");
    setResult(null);
    try {
      setResult(await api.generateAutomaticRoutes(token, delivery.id));
    } catch (e) {
      if (e instanceof ApiError && e.status === 401) {
        onSessionExpired();
        return;
      }
      setError("Não foi possível obter as rotas agora; tente novamente.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="route-alternatives" data-cy={`automatic-routes-${delivery.id}`} aria-label="Rotas automáticas">
      <div className="route-alternatives-heading"><small>ROTAS AUTOMÁTICAS</small></div>
      <button type="button" className="button-secondary" data-cy="generate-routes"
        disabled={loading || needsReview} onClick={() => void generate()}>
        {loading ? "Buscando rotas..." : "Gerar rotas"}
      </button>
      {needsReview && <p className="muted">Revise as cidades antes de gerar rotas.</p>}
      {error && <p className="message error" role="alert" data-cy="automatic-route-error">{error}</p>}
      {result && (
        <div aria-live="polite">
          <p className="muted">Fonte: Google Maps{result.cached ? " · Resultado em cache" : ""}</p>
          {result.notice && <p className="message" role="status" data-cy="automatic-route-notice">{result.notice}</p>}
          <ol className="route-alternatives-list">
            {result.routes.map(route => (
              <li key={route.id} data-cy="automatic-route-item">
                <strong>Rota {route.id}</strong>
                <span>{route.distance_km.toLocaleString("pt-BR")} km</span>
                <span>{route.duration_minutes.toLocaleString("pt-BR")} min</span>
                <span>{route.description}</span>
              </li>
            ))}
          </ol>
        </div>
      )}
    </section>
  );
}
