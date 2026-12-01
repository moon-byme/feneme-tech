"""Geometria pura para RN-03/RN-04. Adaptada das regras do spike 2."""
import math
from collections import defaultdict


def haversine(a, b):
    lat1, lon1, lat2, lon2 = map(math.radians, (*a, *b))
    h = math.sin((lat2 - lat1) / 2) ** 2 + (
        math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    )
    return 12742.0 * math.asin(math.sqrt(min(1.0, h)))


def decode_polyline(encoded):
    points = []
    i = lat = lng = 0
    if not isinstance(encoded, str) or not encoded or len(encoded) > 500000:
        raise ValueError("Polilinha inválida")
    while i < len(encoded):
        deltas = []
        for _ in range(2):
            value = shift = 0
            while True:
                if i >= len(encoded) or shift > 30:
                    raise ValueError("Polilinha incompleta")
                byte = ord(encoded[i]) - 63
                i += 1
                if not 0 <= byte <= 63:
                    raise ValueError("Polilinha inválida")
                value |= (byte & 31) << shift
                shift += 5
                if byte < 32:
                    break
            deltas.append(~(value >> 1) if value & 1 else value >> 1)
        lat += deltas[0]
        lng += deltas[1]
        if abs(lat) > 9000000 or abs(lng) > 18000000:
            raise ValueError("Coordenadas inválidas")
        points.append((lat / 1e5, lng / 1e5))
    if len(points) < 2:
        raise ValueError("Polilinha insuficiente")
    return points


def sample(points, step):
    """Interpola pontos a cada km, inclusive em segmentos longos."""
    result = [points[0]]
    remaining = step
    for start, end in zip(points, points[1:]):
        length = haversine(start, end)
        if not length:
            continue
        while remaining <= length:
            fraction = remaining / length
            result.append(tuple(a + (b - a) * fraction for a, b in zip(start, end)))
            remaining += step
            if len(result) > 20000:
                raise ValueError("Polilinha extensa demais")
        remaining -= length
    if result[-1] != points[-1]:
        result.append(points[-1])
    return result


def xyz(point):
    lat, lon = map(math.radians, point)
    return (6371 * math.cos(lat) * math.cos(lon),
            6371 * math.cos(lat) * math.sin(lon), 6371 * math.sin(lat))


def directed_overlap(samples, other, radius):
    """Grade 3D para consultar vizinhos a até radius km sem comparação quadrática."""
    grid = defaultdict(list)
    def cell(p):
        return tuple(math.floor(v / radius) for v in xyz(p))
    for point in other:
        grid[cell(point)].append(point)
    count = 0
    for point in samples:
        x, y, z = cell(point)
        if any(haversine(point, q) <= radius
               for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)
               for q in grid.get((x+i, y+j, z+k), ())):
            count += 1
    return count / len(samples)


def overlap(a, b, radius):
    # Conservador: o maior dos dois percentuais evita aceitar uma rota
    # curta totalmente contida numa rota longa.
    return max(directed_overlap(a, b, radius), directed_overlap(b, a, radius))


def waypoints(origin, destination, cities, rules):
    direct = haversine(origin, destination)
    if direct == 0:
        return []
    sides = {1: [], -1: []}
    for city in cities:
        p = (city.latitude, city.longitude)
        if p == origin or p == destination:
            continue
        factor = (haversine(origin, p) + haversine(p, destination)) / direct
        if factor > rules["max_detour"]:
            continue
        cross = ((destination[1] - origin[1]) * (p[0] - origin[0])
                 - (destination[0] - origin[0]) * (p[1] - origin[1]))
        sides[1 if cross > 0 else -1].append((factor, city.slug, p))
    for side in sides.values():
        side.sort()
    result = []
    while len(result) < rules["max_extra_calls"] and any(sides.values()):
        for sign in (1, -1):
            if sides[sign] and len(result) < rules["max_extra_calls"]:
                result.append(sides[sign].pop(0)[2])
    return result
