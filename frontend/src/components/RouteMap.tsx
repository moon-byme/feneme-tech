import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { loadGoogleMaps, mapsKey, onMapsAuthFailure } from "../maps";
import type { GoogleMaps } from "../maps";
import { decodePolyline, pointAt } from "../polyline";

/** Cores das rotas 1, 2 e 3. Todas com contraste ≥ 4,5:1 para o número em branco. */
export const ROUTE_COLORS = ["#1a73e8", "#b45309", "#9334e6"];
/** FT-101: nome de cada cor, para a legenda textual do mapa. */
export const ROUTE_COLOR_NAMES = ["azul", "âmbar", "roxo"];

export function routeColor(position: number): string {
  return ROUTE_COLORS[position % ROUTE_COLORS.length];
}

export type MapRoute = { id: number; polyline: string; color: string };

type Props = {
  routes: MapRoute[];
  originLabel: string;
  destinationLabel: string;
  /** Rota destacada (mouse, foco ou seleção na lista); null = nenhuma. */
  activeId: number | null;
  onHover: (id: number | null) => void;
  onSelect: (id: number) => void;
};

// Posições dos números das rotas ao longo do traçado, para não se sobreporem.
const BADGE_AT = [0.5, 0.32, 0.68];

/** US-18 (FT-120): rotas desenhadas no mapa do Google. Sem chave ou com falha
 *  da Maps JavaScript API, mostra o aviso e a lista de rotas continua disponível. */
export default function RouteMap(props: Props) {
  const key = mapsKey();
  const [failed, setFailed] = useState(false);
  const fail = useCallback(() => setFailed(true), []);

  useEffect(() => onMapsAuthFailure(fail), [fail]);

  if (!key || failed) {
    return (
      <div className="map-unavailable" role="status" data-cy="map-unavailable">
        <strong>Mapa indisponível no momento.</strong>
        <span>A lista de rotas abaixo continua disponível com distância, tempo e rodovias.</span>
      </div>
    );
  }
  return <GoogleRouteMap {...props} mapKey={key} onFail={fail} />;
}

function GoogleRouteMap({
  routes, originLabel, destinationLabel, activeId, onHover, onSelect, mapKey, onFail,
}: Props & { mapKey: string; onFail: () => void }) {
  const container = useRef<HTMLDivElement>(null);
  const mapRef = useRef<GoogleMaps>(null);
  const overlays = useRef<GoogleMaps[]>([]);
  const lines = useRef<Map<number, GoogleMaps>>(new Map());
  const handlers = useRef({ onHover, onSelect });
  handlers.current = { onHover, onSelect };
  const [maps, setMaps] = useState<GoogleMaps>(null);

  const paths = useMemo(
    () => routes.map((route) => ({ route, path: decodePolyline(route.polyline) }))
      .filter(({ path }) => path.length >= 2),
    [routes],
  );

  useEffect(() => {
    let cancelled = false;
    loadGoogleMaps(mapKey)
      .then((loaded) => { if (!cancelled) setMaps(loaded); })
      .catch(() => { if (!cancelled) onFail(); });
    return () => { cancelled = true; };
  }, [mapKey, onFail]);

  // O mapa é criado uma única vez por exibição: cada criação conta como um carregamento.
  useEffect(() => {
    if (!maps || !container.current || mapRef.current) return;
    try {
      mapRef.current = new maps.Map(container.current, {
        center: paths[0]?.path[0] ?? { lat: -7.2, lng: -35.9 },
        zoom: 7,
        mapTypeControl: false,
        streetViewControl: false,
        fullscreenControl: true,
        clickableIcons: false,
      });
    } catch {
      onFail();
    }
  }, [maps, paths, onFail]);

  useEffect(() => {
    const map = mapRef.current;
    if (!maps || !map) return;
    overlays.current.forEach((overlay) => overlay.setMap(null));
    overlays.current = [];
    lines.current = new Map();
    if (!paths.length) return;
    const bounds = new maps.LatLngBounds();
    paths.forEach(({ route, path }, position) => {
      path.forEach((point) => bounds.extend(point));
      const line = new maps.Polyline({
        path, map, strokeColor: route.color, strokeOpacity: 0.85, strokeWeight: 5, zIndex: 10 - position,
      });
      line.addListener("mouseover", () => handlers.current.onHover(route.id));
      line.addListener("mouseout", () => handlers.current.onHover(null));
      line.addListener("click", () => handlers.current.onSelect(route.id));
      overlays.current.push(line);
      lines.current.set(route.id, line);
      // O número da rota no traçado: a informação não depende só da cor.
      if (paths.length > 1) {
        overlays.current.push(new maps.Marker({
          position: pointAt(path, BADGE_AT[position % BADGE_AT.length]), map, zIndex: 50,
          title: `Rota ${route.id}`,
          label: { text: String(route.id), color: "#ffffff", fontWeight: "700", fontSize: "12px" },
          icon: {
            path: maps.SymbolPath.CIRCLE, scale: 11, fillColor: route.color, fillOpacity: 1,
            strokeColor: "#ffffff", strokeWeight: 2,
          },
        }));
      }
    });
    const first = paths[0].path;
    for (const [letter, position, label] of [
      ["A", first[0], `Origem: ${originLabel}`],
      ["B", first[first.length - 1], `Destino: ${destinationLabel}`],
    ] as const) {
      overlays.current.push(new maps.Marker({ position, map, label: letter, title: label, zIndex: 60 }));
    }
    map.fitBounds(bounds, 32);
  }, [maps, paths, originLabel, destinationLabel]);

  useEffect(() => {
    lines.current.forEach((line, id) => {
      const active = activeId === id;
      const dimmed = activeId !== null && !active;
      line.setOptions({
        strokeOpacity: dimmed ? 0.25 : active ? 1 : 0.85,
        strokeWeight: active ? 7 : 5,
        zIndex: active ? 30 : 10 - routes.findIndex((route) => route.id === id),
      });
    });
  }, [activeId, maps, paths, routes]);

  return (
    <figure className="map-frame">
      <div
        ref={container}
        className="map-canvas"
        data-cy="route-map"
        aria-label="Mapa com as rotas encontradas. A lista abaixo traz as mesmas informações em texto."
        role="region"
      />
      {!maps && <p className="map-loading" role="status">Carregando o mapa...</p>}
      <figcaption>
        <span className="map-pin">A</span> {originLabel} <span aria-hidden="true">→</span>{" "}
        <span className="map-pin">B</span> {destinationLabel}
        {/* FT-101: legenda textual; cada rota tem o número no traçado e na lista, não só a cor. */}
        <span className="map-legend" data-cy="map-legend">
          {routes.map((route, position) => (
            <span key={route.id}>
              <i aria-hidden="true" style={{ background: route.color }}>{route.id}</i>
              Rota {route.id}: linha {ROUTE_COLOR_NAMES[position % ROUTE_COLOR_NAMES.length]}{routes.length > 1 ? ` com o número ${route.id}` : ""}
            </span>
          ))}
        </span>
      </figcaption>
    </figure>
  );
}
