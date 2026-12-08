import { useMemo, useState } from "react";
import { api, ApiError } from "../api";
import type { AutomaticRoutesResponse, Delivery } from "../types";
import RouteMap, { routeColor } from "./RouteMap";

type Props = {
  delivery: Delivery;
  token: string;
  onSessionExpired: () => void;
};

export default function AutomaticRoutes({ delivery, token, onSessionExpired }: Props) {
  const [result, setResult] = useState<AutomaticRoutesResponse | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  // US-18 (FT-120): rota destacada por clique (fixa) ou por mouse/foco (temporária).
  const [selectedId, setSelectedId] = useState<number | null>(null);
  const [hoveredId, setHoveredId] = useState<number | null>(null);
  const activeId = hoveredId ?? selectedId;
  const needsReview = delivery.needs_review || !delivery.origin_city || !delivery.destination_city;

  const mapRoutes = useMemo(
    () => (result?.routes ?? []).map((route, position) => ({
      id: route.id, polyline: route.encoded_polyline, color: routeColor(position),
    })),
    [result],
  );

  async function generate() {
    setLoading(true);
    setError("");
    setResult(null);
    setSelectedId(null);
    setHoveredId(null);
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

  function toggle(id: number) {
    setSelectedId((current) => (current === id ? null : id));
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
        <div className="automatic-routes-result" aria-live="polite">
          <p className="muted">Fonte: Google Maps{result.cached ? " · Resultado em cache" : ""}</p>
          {result.notice && <p className="message" role="status" data-cy="automatic-route-notice">{result.notice}</p>}
          {result.routes.length > 0 && (
            <RouteMap
              routes={mapRoutes}
              originLabel={delivery.origin}
              destinationLabel={delivery.destination}
              activeId={activeId}
              onHover={setHoveredId}
              onSelect={toggle}
            />
          )}
          {result.routes.length > 1 && (
            <p className="muted route-hint">Passe o mouse, foque ou clique em uma rota para destacá-la.</p>
          )}
          <ol className="route-alternatives-list automatic-route-list">
            {result.routes.map((route, position) => {
              const state = activeId === null ? "" : activeId === route.id ? "is-active" : "is-dimmed";
              return (
                <li key={route.id} data-cy="automatic-route-item" data-route-id={route.id}
                  className={state} style={{ borderLeftColor: routeColor(position) }}>
                  <button type="button" className="route-item-button" data-cy="automatic-route-toggle"
                    aria-pressed={selectedId === route.id}
                    onMouseEnter={() => setHoveredId(route.id)} onMouseLeave={() => setHoveredId(null)}
                    onFocus={() => setHoveredId(route.id)} onBlur={() => setHoveredId(null)}
                    onClick={() => toggle(route.id)}>
                    <span className="route-head">
                      <span className="route-swatch" style={{ background: routeColor(position) }} aria-hidden="true">
                        {route.id}
                      </span>
                      <strong>Rota {route.id}</strong>
                      {selectedId === route.id && <span className="route-flag">destacada</span>}
                    </span>
                    <span data-cy="automatic-route-distance">{route.distance_km.toLocaleString("pt-BR")} km</span>
                    <span data-cy="automatic-route-duration">{route.duration_minutes.toLocaleString("pt-BR")} min</span>
                    <span className="route-roads" data-cy="automatic-route-roads">{route.description}</span>
                  </button>
                </li>
              );
            })}
          </ol>
        </div>
      )}
    </section>
  );
}
