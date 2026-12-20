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

  function formatNumber(value: number, maximumFractionDigits = 1): string {
    return value.toLocaleString("pt-BR", { maximumFractionDigits });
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
          {result.thermal && (
            <div className="thermal-summary" data-cy="thermal-summary">
              <strong>Recomendação térmica</strong>
              {result.thermal.limit_c !== null && result.thermal.limit_c !== undefined && (
                <div className="thermal-limit" data-cy="thermal-limit">
                  <span>Limite de referência da carga: {formatNumber(result.thermal.limit_c)} °C
                    {result.thermal.limit_is_derived ? " (limite derivado)" : ""}.</span>
                  {result.thermal.limit_reference && <span>{result.thermal.limit_reference}</span>}
                  {result.thermal.limit_source_name && result.thermal.limit_source_url && (
                    <span>Fonte do limite: <a href={result.thermal.limit_source_url} target="_blank" rel="noopener noreferrer">
                      {result.thermal.limit_source_name}
                    </a></span>
                  )}
                </div>
              )}
              <span className="thermal-notice" data-cy="thermal-notice">{result.thermal.notice}</span>
              <span className="thermal-notice" data-cy="forecast-source">Fonte da previsão: {result.thermal.source}.</span>
              {result.thermal.highlighted_route_id !== null && (
                <span className="thermal-recommendation" data-cy="thermal-recommendation">
                  Escolha a Rota {result.thermal.highlighted_route_id}: menor exposição ao calor.
                </span>
              )}
              {result.thermal.limit_c !== null && result.thermal.limit_c !== undefined && (
                <div className="thermal-explanation" data-cy="thermal-explanation">
                  <strong>Como interpretar</strong>
                  <span>Máxima: maior temperatura prevista nos pontos da rota. Média: temperatura média ponderada pelo tempo de percurso.</span>
                  <span>Minutos acima do limite: tempo estimado em que a temperatura supera o limite de referência da carga.</span>
                  <span>Grau-hora: exposição acumulada acima do limite, em °C·h; quanto menor, melhor.</span>
                  <span>A rota indicada é a de menor grau-hora. Se a diferença for menor que 0,5 °C·h, vence a mais rápida; se todas ficarem dentro do limite, vence a de menor média.</span>
                </div>
              )}
              {result.thermal.comparison_notice && (
                <span className="message" role="status" data-cy="thermal-comparison-notice">
                  {result.thermal.comparison_notice}
                </span>
              )}
            </div>
          )}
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
                      {result.thermal?.highlighted_route_id === route.id && (
                        <span className="route-flag thermal-flag">Menor exposição ao calor</span>
                      )}
                      {selectedId === route.id && <span className="route-flag">destacada</span>}
                    </span>
                    <span data-cy="automatic-route-distance">{route.distance_km.toLocaleString("pt-BR")} km</span>
                    <span data-cy="automatic-route-duration">{route.duration_minutes.toLocaleString("pt-BR")} min</span>
                    <span className="route-roads" data-cy="automatic-route-roads">{route.description}</span>
                    {route.thermal && (
                      <span className="route-thermal-metrics" data-cy="route-thermal-metrics">
                        Máx. {formatNumber(route.thermal.max_c)} °C · média {formatNumber(route.thermal.average_c)} °C
                        <br />
                        Acima do limite: {formatNumber(route.thermal.minutes_above_limit)} min · {formatNumber(route.thermal.degree_hours, 2)} °C·h
                      </span>
                    )}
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
