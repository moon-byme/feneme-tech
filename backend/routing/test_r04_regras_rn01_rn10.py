"""FT-63 / R04 — validar as regras de seleção de rotas e do cálculo térmico (RN-01 a RN-10).

Cada caso parametrizado devolve a lista de divergências entre o resultado do
sistema e o resultado esperado, que foi definido a partir da regra escrita em
docs/produto/escopo-r3-r4.md (e não a partir do código). Um caso só passa se a
lista estiver vazia. Medida do risco: 100% dos casos (mínimo de 20) corretos.

Fontes dos dados:
* Rotas: coordenadas reais das cidades dos spikes (Campina Grande, João Pessoa
  e Recife) e distâncias/durações nos valores-limite de cada regra. As respostas
  brutas dos spikes não estão versionadas (ficam no .gitignore porque podem
  conter dados da chave), então os cenários do spike 2 foram reproduzidos com
  polilinhas sintéticas sobre os mesmos pares de cidades.
* Temperaturas: séries simuladas; nenhuma chamada real ao Google ou à Open-Meteo.
"""

import math
from datetime import datetime, timedelta
from unittest.mock import patch
from zoneinfo import ZoneInfo

from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework.test import APITestCase

from accounts.models import UserProfile
from catalog.models import CargoType, City
from deliveries.models import Delivery
from deliveries.serializers import DEPARTURE_TOO_FAR, DEPARTURE_TOO_SOON
from routing.models import RouteCache
from routing.service import SHORT_NOTICE, SINGLE_ROUTE_NOTICE, choose
from routing.tests import encode
from routing.thermal import (
    INCOMPLETE_NOTICE,
    highlight_route,
    sample_route_points,
)
from weather.client import HourlyForecast

ZONE = ZoneInfo("America/Sao_Paulo")
CG = (-7.2307, -35.8817)
JP = (-7.1195, -34.845)
RECIFE = (-8.0476, -34.877)
RULES = {"max_overlap": 0.60, "radius_km": 1.0, "max_routes": 3,
         "duration_factor": 1.5, "long_duration_factor": 1.3, "long_km": 300}
KM_PER_DEGREE = 6371 * math.pi / 180  # 111,195 km por grau de latitude

# Três traçados CG → Recife bem separados (spike 2: 3 rotas distintas; aqui 2% a 3% de sobreposição).
RECIFE_PATHS = [
    [CG, (-7.5, -35.5), RECIFE],
    [CG, (-7.0, -35.2), (-7.6, -34.75), RECIFE],
    [CG, (-8.15, -35.9), (-8.3, -35.2), RECIFE],
]


def raw(km, seconds, points, default=False, description="Rodovia de teste"):
    """Item no formato da Google Routes API."""
    return {"distanceMeters": km * 1000, "duration": f"{seconds}s",
            "routeLabels": ["DEFAULT_ROUTE" if default else "DEFAULT_ROUTE_ALTERNATE"],
            "description": description,
            "polyline": {"encodedPolyline": encode(points)}}


def line_samples(count, lon=-35.0, start_lat=-7.0, step_km=3.0):
    """Amostras num meridiano, a cada 3 km (vizinhas ficam a mais de 1 km)."""
    step = step_km / KM_PER_DEGREE
    return [(start_lat - i * step, lon) for i in range(count)]


def candidate(name, seconds, samples, meters=200_000):
    return {"meters": meters, "seconds": seconds, "description": name,
            "encoded_polyline": name, "samples": samples}


def shared_then_far(base, shared):
    """Rota com as `shared` primeiras amostras iguais às de `base` e o resto a ~110 km."""
    far = line_samples(len(base), lon=-34.0)
    return base[:shared] + far[shared:]


def haversine_km(a, b):
    lat1, lon1, lat2, lon2 = map(math.radians, (*a, *b))
    h = (math.sin((lat2 - lat1) / 2) ** 2
         + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2)
    return 2 * 6371 * math.asin(math.sqrt(h))


def linear_weather(base_time, start_c=20.0, slope_per_hour=1.0, hours=200):
    """Previsão que sobe 1 °C por hora a partir de base_time (igual em todos os pontos)."""
    times = tuple(base_time + timedelta(hours=i) for i in range(hours))
    return HourlyForecast(times, tuple(start_c + slope_per_hour * i for i in range(hours)))


class R04RegrasRN01aRN10Tests(APITestCase):
    def setUp(self):
        user = get_user_model().objects.create_user(username="qa_r04")
        user.profile.role = UserProfile.Role.GESTOR
        user.profile.save(update_fields=["role"])
        self.client.force_authenticate(user)
        self.user = user
        self.cg = City.objects.get(slug="campina-grande")
        self.jp = City.objects.get(slug="joao-pessoa")
        self.recife = City.objects.get(slug="recife")
        self.cargo = CargoType.objects.order_by("position", "id").first()

    # ------------------------------------------------------------ utilidades
    def delivery(self, destination=None, cargo=None, departure=None):
        return Delivery.objects.create(
            origin_city=self.cg, destination_city=destination or self.recife,
            cargo_description="Carga QA R04", created_by=self.user,
            cargo_type=cargo, departure_at=departure,
        )

    def routes(self, delivery):
        return self.client.post(f"/api/deliveries/{delivery.pk}/automatic-routes/")

    def generate(self, raw_routes, destination=None, waypoints=()):
        """Chama a API com a resposta simulada do Google; sem cidades de passagem por padrão."""
        RouteCache.objects.all().delete()
        with patch("routing.service.compute_routes", return_value=raw_routes) as fetch, \
                patch("routing.service.waypoints", return_value=list(waypoints)):
            response = self.routes(self.delivery(destination))
        return response, fetch

    @staticmethod
    def check(errors, label, got, expected):
        if got != expected:
            errors.append(f"{label}: obtido {got!r}, esperado {expected!r}")

    # ---------------------------------------------------------------- RN-01
    def rn01(self, km, expect_short):
        response, _ = self.generate([raw(km, 3600, RECIFE_PATHS[0], default=True),
                                     raw(km + 5, 4000, RECIFE_PATHS[1]),
                                     raw(km + 8, 4200, RECIFE_PATHS[2])])
        errors = []
        self.check(errors, "status", response.status_code, 200)
        self.check(errors, "nº de rotas", len(response.data["routes"]), 1 if expect_short else 3)
        self.check(errors, "aviso", response.data["notice"], SHORT_NOTICE if expect_short else "")
        return errors

    def caso_rn01_49km(self):
        return self.rn01(49, True)

    def caso_rn01_50km(self):
        return self.rn01(50, False)

    def caso_rn01_51km(self):
        return self.rn01(51, False)

    def caso_rn01_rota_padrao_define(self):
        # A rota marcada como padrão pelo Google (49 km) decide, mesmo vindo depois.
        response, _ = self.generate([raw(60, 3000, RECIFE_PATHS[1]),
                                     raw(49, 3600, RECIFE_PATHS[0], default=True)])
        errors = []
        self.check(errors, "nº de rotas", len(response.data["routes"]), 1)
        self.check(errors, "aviso", response.data["notice"], SHORT_NOTICE)
        self.check(errors, "rota exibida (km)", response.data["routes"][0]["distance_km"], 49.0)
        return errors

    # ---------------------------------------------------------------- RN-02
    def rn02(self, fastest_km, factor, expect_kept):
        fastest = 7200
        response, _ = self.generate([
            raw(fastest_km, fastest, RECIFE_PATHS[0], default=True),
            raw(fastest_km + 20, round(fastest * factor), RECIFE_PATHS[1]),
        ])
        errors = []
        self.check(errors, "nº de rotas", len(response.data["routes"]), 2 if expect_kept else 1)
        self.check(errors, "1ª rota é a mais rápida",
                   response.data["routes"][0]["duration_minutes"], 120.0)
        return errors

    def caso_rn02_149x_ate_300km(self):
        return self.rn02(200, 1.49, True)

    def caso_rn02_150x_inclusivo(self):
        return self.rn02(200, 1.50, True)

    def caso_rn02_151x_ate_300km(self):
        return self.rn02(200, 1.51, False)

    def caso_rn02_300km_usa_15x(self):
        return self.rn02(300, 1.45, True)

    def caso_rn02_301km_129x(self):
        return self.rn02(301, 1.29, True)

    def caso_rn02_301km_131x(self):
        return self.rn02(301, 1.31, False)

    # ---------------------------------------------------------------- RN-03
    def rn03(self, shared, expect_kept):
        base = line_samples(100)
        chosen = choose([candidate("A", 3600, base),
                         candidate("B", 3700, shared_then_far(base, shared))], RULES)
        errors = []
        self.check(errors, "rotas escolhidas", [r["description"] for r in chosen],
                   ["A", "B"] if expect_kept else ["A"])
        return errors

    def caso_rn03_59pct(self):
        return self.rn03(59, True)

    def caso_rn03_60pct_inclusivo(self):
        return self.rn03(60, True)

    def caso_rn03_61pct(self):
        return self.rn03(61, False)

    def caso_rn03_spike_joao_pessoa(self):
        # Spike 2: CG → JP só pela BR-230; as alternativas repetem a maior parte do
        # trajeto (aqui 70% e 100% de sobreposição; no spike, 77% a 88%) e são
        # descartadas, sobrando 1 rota (RN-03 + RN-06).
        mid = (-7.17, -35.36)
        br230 = [CG, mid, JP]
        alt_77 = [CG, mid, (-7.16, -35.15), (-7.20, -35.0), JP]
        alt_88 = [CG, mid, (-7.13, -35.0), JP]
        response, _ = self.generate([raw(127.1, 6600, br230, default=True),
                                     raw(131, 7200, alt_77), raw(129, 6900, alt_88)],
                                    destination=self.jp)
        errors = []
        self.check(errors, "nº de rotas", len(response.data["routes"]), 1)
        self.check(errors, "aviso", response.data["notice"], SINGLE_ROUTE_NOTICE)
        return errors

    def caso_rn03_spike_recife_3_distintas(self):
        # Spike 2: CG → Recife devolve 3 rotas distintas, todas exibidas.
        response, _ = self.generate([raw(193.7, 9000, RECIFE_PATHS[0], default=True),
                                     raw(205.0, 9600, RECIFE_PATHS[1]),
                                     raw(211.0, 9900, RECIFE_PATHS[2])])
        errors = []
        self.check(errors, "nº de rotas", len(response.data["routes"]), 3)
        self.check(errors, "aviso", response.data["notice"], "")
        return errors

    # ---------------------------------------------------------------- RN-04
    def rn04_expected_vias(self, origin, destination, first_side):
        """Oráculo independente: cidades com desvio ≤ 1,4×, alternando os lados da reta."""
        start, end = (origin.latitude, origin.longitude), (destination.latitude, destination.longitude)
        direct = haversine_km(start, end)
        sides = {True: [], False: []}
        for city in City.objects.exclude(pk__in=[origin.pk, destination.pk]):
            p = (city.latitude, city.longitude)
            detour = (haversine_km(start, p) + haversine_km(p, end)) / direct
            if detour <= 1.4:
                cross = ((end[1] - start[1]) * (p[0] - start[0])
                         - (end[0] - start[0]) * (p[1] - start[1]))
                sides[cross > 0].append((detour, city.slug, p))
        for side in sides.values():
            side.sort()
        result, side = [], first_side
        while len(result) < 3 and (sides[True] or sides[False]):
            if sides[side]:
                result.append(sides[side].pop(0)[2])
            side = not side
        return result

    def rn04(self, destination, expected_extra):
        # Com menos de 3 rotas: até 3 chamadas extras por cidades da lista com
        # desvio ≤ 1,4× a linha reta, alternando os lados da reta.
        RouteCache.objects.all().delete()
        calls = []

        def fake(start, end, via=None, timeout=None):
            calls.append(via)
            return [raw(500, 25000, [start, end], default=True)]

        with patch("routing.service.compute_routes", side_effect=fake):
            response = self.routes(self.delivery(destination))
        errors = []
        self.check(errors, "status", response.status_code, 200)
        self.check(errors, "1ª chamada sem passagem", calls[0] if calls else "sem chamadas", None)
        self.check(errors, "nº de chamadas extras", len(calls) - 1, expected_extra)
        options = [self.rn04_expected_vias(self.cg, destination, side) for side in (True, False)]
        if calls[1:] not in options:
            errors.append(f"passagens {calls[1:]} fora do esperado {options}")
        return errors

    def caso_rn04_cg_petrolina_3_passagens(self):
        return self.rn04(City.objects.get(slug="petrolina"), 3)

    def caso_rn04_cg_recife_nenhuma_cidade_elegivel(self):
        # Caruaru (1,66×) e João Pessoa (1,52×) passam de 1,4×: nenhuma chamada extra.
        return self.rn04(self.recife, 0)

    def caso_rn04_sem_passagem_com_3_rotas(self):
        # Com 3 rotas diretas, não há chamada extra.
        RouteCache.objects.all().delete()
        three = [raw(193.7, 9000, RECIFE_PATHS[0], default=True),
                 raw(205.0, 9600, RECIFE_PATHS[1]), raw(211.0, 9900, RECIFE_PATHS[2])]
        with patch("routing.service.compute_routes", return_value=three) as fetch:
            self.routes(self.delivery())
        errors = []
        self.check(errors, "chamadas ao Google", fetch.call_count, 1)
        return errors

    # ---------------------------------------------------------------- RN-05
    def rn05_candidates(self):
        base = line_samples(100)
        return [
            candidate("F", 3600, base),                         # mais rápida
            candidate("Z", 3650, base),                         # cópia de F
            candidate("Y", 3700, shared_then_far(base, 30)),    # 30% sobre F
            candidate("X", 4000, line_samples(100, lon=-36.0)), # 0% sobre F
        ]

    def caso_rn05_ordem_de_selecao(self):
        chosen = choose(self.rn05_candidates(), RULES)
        errors = []
        self.check(errors, "seleção", [r["description"] for r in chosen], ["F", "X", "Y"])
        return errors

    def caso_rn05_deterministica(self):
        first = [r["description"] for r in choose(self.rn05_candidates(), RULES)]
        second = [r["description"] for r in choose(list(reversed(self.rn05_candidates())), RULES)]
        errors = []
        self.check(errors, "mesma seleção com entrada invertida", second, first)
        return errors

    def caso_rn05_temperatura_nao_influi(self):
        # A rota 3 é a mais fria, mas a seleção e a ordem não mudam com a temperatura.
        three = [raw(193.7, 9000, RECIFE_PATHS[0], default=True),
                 raw(205.0, 9600, RECIFE_PATHS[1]), raw(211.0, 9900, RECIFE_PATHS[2])]
        departure = timezone.now() + timedelta(days=1)
        temps = iter((30.0, 28.0, 21.0))

        def weather(points):
            value = next(temps)
            base = departure.astimezone(ZONE).replace(minute=0, second=0, microsecond=0)
            series = HourlyForecast(tuple(base - timedelta(hours=1) + timedelta(hours=i)
                                          for i in range(8)), tuple(value for _ in range(8)))
            return [series for _ in points]

        RouteCache.objects.all().delete()
        with patch("routing.service.compute_routes", return_value=three), \
                patch("routing.service.fetch_hourly_forecasts", side_effect=weather):
            with_temp = self.routes(self.delivery(cargo=self.cargo, departure=departure))
        RouteCache.objects.all().delete()
        with patch("routing.service.compute_routes", return_value=three):
            without = self.routes(self.delivery())
        errors = []
        strip = lambda data: [{k: v for k, v in r.items() if k != "thermal"} for r in data["routes"]]
        self.check(errors, "rotas (sem campos térmicos)", strip(with_temp.data), strip(without.data))
        self.check(errors, "destaque da rota mais fria",
                   with_temp.data["thermal"]["highlighted_route_id"], 3)
        return errors

    # ---------------------------------------------------------------- RN-06
    def caso_rn06_duas_rotas(self):
        response, _ = self.generate([raw(193.7, 9000, RECIFE_PATHS[0], default=True),
                                     raw(205.0, 9600, RECIFE_PATHS[1])])
        errors = []
        self.check(errors, "nº de rotas", len(response.data["routes"]), 2)
        self.check(errors, "aviso", response.data["notice"],
                   "Foram encontradas apenas 2 rotas significativamente diferentes.")
        return errors

    def caso_rn06_uma_rota(self):
        response, _ = self.generate([raw(193.7, 9000, RECIFE_PATHS[0], default=True)])
        errors = []
        self.check(errors, "nº de rotas", len(response.data["routes"]), 1)
        self.check(errors, "aviso", response.data["notice"], SINGLE_ROUTE_NOTICE)
        return errors

    # ---------------------------------------------------------------- RN-07
    def caso_rn07_cache_reaproveita_e_recalcula_temperatura(self):
        three = [raw(193.7, 9000, RECIFE_PATHS[0], default=True),
                 raw(205.0, 9600, RECIFE_PATHS[1]), raw(211.0, 9900, RECIFE_PATHS[2])]
        base = (timezone.now() + timedelta(days=1)).astimezone(ZONE).replace(
            minute=0, second=0, microsecond=0)
        weather = lambda points: [linear_weather(base - timedelta(hours=2)) for _ in points]
        RouteCache.objects.all().delete()
        with patch("routing.service.compute_routes", return_value=three) as fetch, \
                patch("routing.service.fetch_hourly_forecasts", side_effect=weather):
            first = self.routes(self.delivery(cargo=self.cargo, departure=base))
            second = self.routes(self.delivery(cargo=self.cargo, departure=base + timedelta(hours=10)))
        errors = []
        self.check(errors, "chamadas ao Google", fetch.call_count, 1)
        self.check(errors, "2ª consulta do cache", second.data["cached"], True)
        self.check(errors, "mesmas rotas",
                   [r["encoded_polyline"] for r in second.data["routes"]],
                   [r["encoded_polyline"] for r in first.data["routes"]])
        # Saída 10 h depois com previsão subindo 1 °C/h → média 10 °C maior.
        diff = round(second.data["routes"][0]["thermal"]["average_c"]
                     - first.data["routes"][0]["thermal"]["average_c"], 1)
        self.check(errors, "temperatura recalculada (diferença da média)", diff, 10.0)
        return errors

    def rn07_age(self, age, expect_cached):
        three = [raw(193.7, 9000, RECIFE_PATHS[0], default=True),
                 raw(205.0, 9600, RECIFE_PATHS[1]), raw(211.0, 9900, RECIFE_PATHS[2])]
        RouteCache.objects.all().delete()
        with patch("routing.service.compute_routes", return_value=three) as fetch:
            self.routes(self.delivery())
            RouteCache.objects.update(created_at=timezone.now() - age)
            response = self.routes(self.delivery())
        errors = []
        self.check(errors, "cache usado", response.data["cached"], expect_cached)
        self.check(errors, "chamadas ao Google", fetch.call_count, 1 if expect_cached else 2)
        return errors

    def caso_rn07_cache_23h59(self):
        return self.rn07_age(timedelta(hours=23, minutes=59), True)

    def caso_rn07_cache_24h_expira(self):
        return self.rn07_age(timedelta(hours=24), False)

    # ---------------------------------------------------------------- RN-08
    def caso_rn08_amostra_a_cada_10km(self):
        span = 25 / KM_PER_DEGREE  # 25 km num meridiano
        samples = sample_route_points([(-7.0, -35.0), (-7.0 - span, -35.0)])
        fractions = [round(s[2], 3) for s in samples]
        errors = []
        self.check(errors, "frações (km/total)", fractions, [0.0, 0.4, 0.8, 1.0])
        return errors

    def caso_rn08_maximo_60_pontos(self):
        span = 1000 / KM_PER_DEGREE  # 1000 km → passo cresce para caber em 60 pontos
        samples = sample_route_points([(-5.0, -35.0), (-5.0 - span, -35.0)])
        errors = []
        self.check(errors, "nº de pontos", len(samples), 60)
        self.check(errors, "origem e destino", (samples[0][2], samples[-1][2]), (0.0, 1.0))
        steps = {round(b[2] - a[2], 6) for a, b in zip(samples, samples[1:])}
        self.check(errors, "passo uniforme", steps, {round(1 / 59, 6)})
        return errors

    # ---------------------------------------------------------------- RN-09
    def rn09(self, delta, expected_error):
        now = timezone.now()
        payload = {
            "origin_city": self.cg.id, "destination_city": self.recife.id,
            "cargo_description": "Carga QA R04 RN-09", "cargo_type": self.cargo.id,
            "departure_at": (now + delta).isoformat(),
        }
        with patch("deliveries.serializers.timezone.now", return_value=now):
            response = self.client.post("/api/deliveries/", payload, format="json")
        errors = []
        if expected_error is None:
            self.check(errors, "status", response.status_code, 201)
        else:
            self.check(errors, "status", response.status_code, 400)
            self.check(errors, "mensagem", response.data.get("departure_at"), [expected_error])
        return errors

    def caso_rn09_59min_rejeitada(self):
        return self.rn09(timedelta(minutes=59), DEPARTURE_TOO_SOON)

    def caso_rn09_1h_aceita(self):
        return self.rn09(timedelta(hours=1), None)

    def caso_rn09_120h_aceita(self):
        return self.rn09(timedelta(hours=120), None)

    def caso_rn09_120h01_rejeitada(self):
        return self.rn09(timedelta(hours=120, minutes=1), DEPARTURE_TOO_FAR)

    # ---------------------------------------------------------------- RN-10
    @staticmethod
    def route(route_id, degree_hours, average_c, duration):
        return {"id": route_id, "duration_minutes": duration,
                "thermal": {"degree_hours": degree_hours, "average_c": average_c}}

    def caso_rn10_menor_grau_hora(self):
        errors = []
        self.check(errors, "destaque", highlight_route([
            self.route(1, 3.0, 26, 90), self.route(2, 0.25, 23, 60), self.route(3, 4.0, 25, 120),
        ]), 2)
        return errors

    def caso_rn10_empate_menor_que_05(self):
        errors = []
        self.check(errors, "destaque", highlight_route([
            self.route(1, 2.0, 25, 60), self.route(2, 1.8, 23.6, 180),
        ]), 1)
        return errors

    def caso_rn10_nenhuma_acima_menor_media(self):
        errors = []
        self.check(errors, "destaque", highlight_route([
            self.route(1, 0, 21, 100), self.route(2, 0, 19, 120), self.route(3, 0, 22, 90),
        ]), 2)
        return errors

    def caso_rn10_previsao_ausente(self):
        three = [raw(193.7, 9000, RECIFE_PATHS[0], default=True),
                 raw(205.0, 9600, RECIFE_PATHS[1]), raw(211.0, 9900, RECIFE_PATHS[2])]
        departure = (timezone.now() + timedelta(days=1)).astimezone(ZONE)
        calls = iter(range(3))

        def weather(points):
            index = next(calls)
            series = linear_weather(departure.replace(minute=0, second=0, microsecond=0)
                                    - timedelta(hours=2))
            if index == 1:  # lacuna na rota 2
                temps = list(series.temperatures)
                temps[3] = None
                series = HourlyForecast(series.times, tuple(temps))
            return [series for _ in points]

        RouteCache.objects.all().delete()
        with patch("routing.service.compute_routes", return_value=three), \
                patch("routing.service.fetch_hourly_forecasts", side_effect=weather):
            response = self.routes(self.delivery(cargo=self.cargo, departure=departure))
        errors = []
        self.check(errors, "rotas mantidas", len(response.data["routes"]), 3)
        self.check(errors, "destaque", response.data["thermal"]["highlighted_route_id"], None)
        self.check(errors, "aviso", response.data["thermal"]["comparison_notice"], INCOMPLETE_NOTICE)
        return errors

    # ------------------------------------------------------------ execução
    def test_casos_parametrizados_rn01_a_rn10(self):
        cases = sorted(name for name in dir(self) if name.startswith("caso_"))
        rules = {name.split("_")[1].upper().replace("RN", "RN-") for name in cases}
        self.assertGreaterEqual(len(cases), 20)
        self.assertEqual(rules, {f"RN-{i:02d}" for i in range(1, 11)})
        passed = 0
        for name in cases:
            errors = getattr(self, name)()
            with self.subTest(caso=name):
                self.assertEqual(errors, [])
            passed += not errors
            print(f"  {'OK   ' if not errors else 'FALHA'} {name}" + ("" if not errors else f" — {errors}"))
        print(f"\nR04: {passed}/{len(cases)} casos corretos = {passed / len(cases) * 100:.0f}% (meta 100%)")
