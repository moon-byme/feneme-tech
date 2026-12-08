/** US-18 (FT-120): decodifica o formato Encoded Polyline devolvido pela Routes API.
 *  Retorna lista vazia quando o texto é inválido, para que uma polilinha ruim
 *  não derrube a tela (a lista de rotas continua valendo). */
export type LatLng = { lat: number; lng: number };

export function decodePolyline(encoded: string): LatLng[] {
  if (typeof encoded !== "string" || !encoded) return [];
  const points: LatLng[] = [];
  let index = 0;
  let lat = 0;
  let lng = 0;
  while (index < encoded.length) {
    const deltas: number[] = [];
    for (let axis = 0; axis < 2; axis += 1) {
      let result = 0;
      let shift = 0;
      let byte: number;
      do {
        if (index >= encoded.length || shift > 30) return [];
        byte = encoded.charCodeAt(index++) - 63;
        if (byte < 0 || byte > 63) return [];
        result |= (byte & 0x1f) << shift;
        shift += 5;
      } while (byte >= 0x20);
      deltas.push(result & 1 ? ~(result >> 1) : result >> 1);
    }
    lat += deltas[0];
    lng += deltas[1];
    if (Math.abs(lat) > 9_000_000 || Math.abs(lng) > 18_000_000) return [];
    points.push({ lat: lat / 1e5, lng: lng / 1e5 });
  }
  return points.length >= 2 ? points : [];
}

/** Ponto aproximado na fração `fraction` do percurso (0 = início, 1 = fim). */
export function pointAt(path: LatLng[], fraction: number): LatLng {
  const position = Math.round((path.length - 1) * Math.min(1, Math.max(0, fraction)));
  return path[position];
}
