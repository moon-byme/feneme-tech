import os
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django
django.setup()

import pytest
from copy import deepcopy
from django.conf import settings
from routing.test_q11_consistencia_termica import CASOS, executar, divergencias
from routing.test_r04_regras_rn01_rn10 import candidate, line_samples, shared_then_far
from routing.service import choose, is_short_route
from routing.thermal import highlight_route


@pytest.mark.parametrize("caso", CASOS, ids=lambda caso: caso.codigo)
def test_series_termicas_duas_execucoes(caso):
    first = executar(caso)
    second = executar(caso)
    assert first == second
    assert divergencias(caso, first) == []
    assert divergencias(caso, second) == []


@pytest.mark.parametrize("factor, expected", [(1.49, True), (1.50, True), (1.51, False)])
def test_rn02_limite_duas_execucoes(factor, expected):
    base = line_samples(100)
    routes = [candidate("A", 3600, base), candidate("B", 3600 * factor, line_samples(100, lon=-34))]
    original = deepcopy(routes)
    results = [[r["description"] for r in choose(routes, settings.ROUTE_RULES)] for _ in range(2)]
    assert results == [["A", "B"] if expected else ["A"]] * 2
    assert routes == original


@pytest.mark.parametrize("shared, expected", [(59, True), (60, True), (61, False)])
def test_rn03_limite_duas_execucoes(shared, expected):
    base = line_samples(100)
    routes = [candidate("A", 3600, base), candidate("B", 3700, shared_then_far(base, shared))]
    original = deepcopy(routes)
    results = [[r["description"] for r in choose(routes, settings.ROUTE_RULES)] for _ in range(2)]
    assert results == [["A", "B"] if expected else ["A"]] * 2
    assert routes == original


@pytest.mark.parametrize("higher, expected", [(1.59, 2), (1.60, 1), (1.61, 1)])
def test_rn10_empate_decimal_duas_execucoes(higher, expected):
    routes = [{"id": 1, "duration_minutes": 120, "thermal": {"degree_hours": 1.1, "average_c": 24}},
              {"id": 2, "duration_minutes": 60, "thermal": {"degree_hours": higher, "average_c": 25}}]
    original = deepcopy(routes)
    assert [highlight_route(routes, settings.THERMAL_RULES["tie_degree_hours"]) for _ in range(2)] == [expected, expected]
    assert routes == original


@pytest.mark.parametrize("km, expected", [(49, True), (50, False), (51, False)])
def test_rn01_limite_duas_execucoes(km, expected):
    route = {"meters": km * 1000}
    assert [is_short_route(route, settings.ROUTE_RULES) for _ in range(2)] == [expected, expected]
    assert route == {"meters": km * 1000}
