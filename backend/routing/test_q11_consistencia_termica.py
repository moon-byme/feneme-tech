"""FT-79 / Q-11 — Consistência e transparência da comparação térmica.

Universo de medição: 20 casos parametrizados com séries de temperatura
simuladas. Em cada caso a temperatura varia linearmente no tempo ao longo do
trajeto, então os valores esperados foram calculados à mão (fórmulas abaixo),
sem reaproveitar o código de produção:

* máxima = maior temperatura no trajeto;
* média = (inicial + final) / 2;
* minutos acima do limite = parte da duração com T > limite (limite inclusivo);
* grau-hora = área acima do limite, em °C·h.

Um caso só conta como correto se TODOS os itens conferirem: indicadores de
todas as rotas, rota destacada e os campos que a tela usa (limite, fonte,
aviso de transparência e aviso de comparação). Medida:
(casos corretos / 20) × 100, meta 100%.

Para exportar os payloads usados no E2E da tela (cypress/fixtures/q11-casos.json):
    Q11_EXPORT=1 python manage.py test routing.test_q11_consistencia_termica
"""

import json
import os
from dataclasses import dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
from zoneinfo import ZoneInfo

from django.test import SimpleTestCase

from routing.service import add_thermal_comparison
from routing.tests import encode
from routing.thermal import (
    FORECAST_UNAVAILABLE_NOTICE,
    INCOMPLETE_NOTICE,
    MISSING_INPUT_NOTICE,
    THERMAL_NOTICE,
)
from weather.client import ForecastUnavailable, HourlyForecast


ZONE = ZoneInfo("America/Sao_Paulo")
DEPARTURE = datetime(2026, 12, 21, 11, 0, tzinfo=ZONE)
POLYLINE = encode([(-7.23, -35.88), (-7.23, -35.78)])  # ~11 km, 3 pontos amostrados
FIXTURE = Path(__file__).resolve().parents[2] / "frontend" / "cypress" / "fixtures" / "q11-casos.json"
LIMIT_SOURCE_NAME = "Fonte simulada do limite de carga"
LIMIT_SOURCE_URL = "https://example.org/fonte-limite"
LIMIT_REFERENCE = "Referência simulada do limite"


@dataclass
class Rota:
    """Rota simulada: temperatura linear de ``inicio`` a ``fim`` durante o trajeto."""

    duracao_min: float
    inicio: float
    fim: float
    lacuna: bool = False      # uma hora sem temperatura dentro do trajeto
    curta: bool = False       # série termina antes da chegada


@dataclass
class Caso:
    codigo: str
    descricao: str
    limite: float | None
    rotas: list[Rota]
    esperado: list[dict | None]   # indicadores esperados por rota (None = sem indicadores)
    destaque: int | None
    saida: datetime | None = DEPARTURE
    falha_previsao: bool = False
    observacao: str = field(default="")


def ind(maxima, media, minutos, grau_hora):
    return {"max_c": maxima, "average_c": media,
            "minutes_above_limit": minutos, "degree_hours": grau_hora}


CASOS = [
    Caso("C01", "Rota única, tudo abaixo do limite", 23,
         [Rota(60, 20, 22)], [ind(22, 21, 0, 0)], 1),
    Caso("C02", "3 rotas dentro do limite: vence a menor média (limite inclusivo na R3)", 23,
         [Rota(100, 20, 22), Rota(120, 18, 20), Rota(90, 21, 23)],
         [ind(22, 21, 0, 0), ind(20, 19, 0, 0), ind(23, 22, 0, 0)], 2),
    Caso("C03", "Dentro do limite com média empatada: vence a mais rápida", 23,
         [Rota(100, 20, 22), Rota(90, 21, 21)],
         [ind(22, 21, 0, 0), ind(21, 21, 0, 0)], 2),
    Caso("C04", "Empate em média e duração: vence o menor id", 23,
         [Rota(90, 20, 22), Rota(90, 22, 20)],
         [ind(22, 21, 0, 0), ind(22, 21, 0, 0)], 1),
    Caso("C05", "Temperatura constante acima do limite", 23,
         [Rota(60, 25, 25), Rota(60, 24, 24)],
         [ind(25, 25, 60, 2.0), ind(24, 24, 60, 1.0)], 2),
    Caso("C06", "Cruzamento ascendente do limite", 23,
         [Rota(120, 20, 26)], [ind(26, 23, 60, 1.5)], 1),
    Caso("C07", "Cruzamento descendente do limite", 23,
         [Rota(120, 26, 20)], [ind(26, 23, 60, 1.5)], 1),
    Caso("C08", "Empate técnico (diferença 0,2 °C·h): vence a mais rápida", 23,
         [Rota(60, 25, 25), Rota(180, 23.6, 23.6)],
         [ind(25, 25, 60, 2.0), ind(23.6, 23.6, 180, 1.8)], 1),
    Caso("C09", "Diferença de exatamente 0,5 °C·h não é empate", 23,
         [Rota(60, 25, 25), Rota(90, 24, 24)],
         [ind(25, 25, 60, 2.0), ind(24, 24, 90, 1.5)], 2),
    Caso("C10", "Diferença de 0,49 °C·h é empate: vence a mais rápida", 23,
         [Rota(60, 24.99, 24.99), Rota(90, 24, 24)],
         [ind(25.0, 25.0, 60, 1.99), ind(24, 24, 90, 1.5)], 1),
    Caso("C11", "Uma rota sem exposição contra outra exposta", 23,
         [Rota(120, 22, 22), Rota(60, 25, 25)],
         [ind(22, 22, 0, 0), ind(25, 25, 60, 2.0)], 1),
    Caso("C12", "3 rotas com exposições diferentes (inteira, cruzamento e início no limite)", 23,
         [Rota(90, 24, 26), Rota(60, 22, 24), Rota(120, 23, 27)],
         [ind(26, 25, 90, 3.0), ind(24, 23, 30, 0.25), ind(27, 25, 120, 4.0)], 2),
    Caso("C13", "Outro tipo de carga (limite 30 °C)", 30,
         [Rota(60, 28, 32), Rota(30, 29, 29)],
         [ind(32, 30, 30, 0.5), ind(29, 29, 0, 0)], 2),
    Caso("C14", "Limite com casa decimal (23,5 °C)", 23.5,
         [Rota(120, 24.5, 24.5), Rota(60, 25, 25)],
         [ind(24.5, 24.5, 120, 2.0), ind(25, 25, 60, 1.5)], 2),
    Caso("C15", "Saída fora da hora cheia (11h30)", 23,
         [Rota(120, 20, 26)], [ind(26, 23, 60, 1.5)], 1,
         saida=DEPARTURE + timedelta(minutes=30)),
    Caso("C16", "Previsão ausente (lacuna) em uma rota: sem destaque", 23,
         [Rota(60, 25, 25), Rota(120, 24, 24, lacuna=True), Rota(60, 22, 22)],
         [ind(25, 25, 60, 2.0), None, ind(22, 22, 0, 0)], None),
    Caso("C17", "Previsão não cobre a chegada em uma rota: sem destaque", 23,
         [Rota(60, 25, 25), Rota(600, 24, 24, curta=True)],
         [ind(25, 25, 60, 2.0), None], None),
    Caso("C18", "Open-Meteo indisponível: rotas mantidas, sem destaque", 23,
         [Rota(60, 25, 25), Rota(90, 24, 24)], [None, None], None, falha_previsao=True),
    Caso("C19", "Entrega sem tipo de carga: aviso de dados faltantes", None,
         [Rota(60, 25, 25), Rota(90, 24, 24)], [None, None], None),
    Caso("C20", "Entrega sem horário de saída: aviso de dados faltantes", 23,
         [Rota(60, 25, 25), Rota(90, 24, 24)], [None, None], None, saida=None),
]


def serie(rota: Rota, saida: datetime) -> HourlyForecast:
    """Série horária cobrindo o trajeto, linear no tempo (interpolação exata)."""
    horas = rota.duracao_min / 60
    inicio = saida.replace(minute=0) - timedelta(hours=1)
    total = int(horas) + 3 if not rota.curta else 3
    tempos = tuple(inicio + timedelta(hours=i) for i in range(total))
    valores = []
    for i, instante in enumerate(tempos):
        decorrido = (instante - saida).total_seconds() / 3600
        valor = rota.inicio + (rota.fim - rota.inicio) * decorrido / horas
        valores.append(None if rota.lacuna and i == 2 else round(valor, 6))
    return HourlyForecast(tempos, tuple(valores))


def executar(caso: Caso) -> dict:
    payload = {"routes": [
        {"id": i, "distance_km": 11.04, "duration_minutes": rota.duracao_min,
         "description": f"Rota simulada {i}", "encoded_polyline": POLYLINE}
        for i, rota in enumerate(caso.rotas, 1)
    ], "notice": ""}
    chamadas = iter(caso.rotas)

    def previsao(pontos):
        if caso.falha_previsao:
            raise ForecastUnavailable("timeout")
        rota = next(chamadas)
        return [serie(rota, caso.saida) for _ in pontos]

    cargo = None if caso.limite is None else SimpleNamespace(
        limit_c=caso.limite,
        source_name=LIMIT_SOURCE_NAME,
        source_url=LIMIT_SOURCE_URL,
        reference=LIMIT_REFERENCE,
        is_derived=False,
    )
    # Relógio fixo na data dos casos: a janela da previsão depende do dia atual.
    with patch("routing.service.fetch_hourly_forecasts", side_effect=previsao), \
            patch("routing.service.timezone.now", return_value=DEPARTURE):
        return add_thermal_comparison(payload, caso.saida, cargo)


def divergencias(caso: Caso, resultado: dict) -> list[str]:
    erros = []
    faltam_dados = caso.limite is None or caso.saida is None
    incompleto = not faltam_dados and any(e is None for e in caso.esperado)
    termico = resultado["thermal"]

    for rota, esperado in zip(resultado["routes"], caso.esperado):
        if rota["thermal"] != esperado:
            erros.append(f"rota {rota['id']}: {rota['thermal']} != {esperado}")
    if termico["highlighted_route_id"] != caso.destaque:
        erros.append(f"destaque {termico['highlighted_route_id']} != {caso.destaque}")
    # Campos da tela: limite, origem do limite, previsão, transparência e avisos.
    limite = None if faltam_dados else float(caso.limite)
    if termico["limit_c"] != limite:
        erros.append(f"limite {termico['limit_c']} != {limite}")
    metadados_limite = {
        "limit_source_name": None if faltam_dados else LIMIT_SOURCE_NAME,
        "limit_source_url": None if faltam_dados else LIMIT_SOURCE_URL,
        "limit_reference": None if faltam_dados else LIMIT_REFERENCE,
        "limit_is_derived": None if faltam_dados else False,
    }
    for campo, esperado in metadados_limite.items():
        if termico[campo] != esperado:
            erros.append(f"{campo} {termico[campo]} != {esperado}")
    if termico["source"] != "Open-Meteo":
        erros.append(f"fonte {termico['source']}")
    aviso = MISSING_INPUT_NOTICE if faltam_dados else THERMAL_NOTICE
    if termico["notice"] != aviso:
        erros.append("aviso de transparência incorreto")
    aviso_falha = FORECAST_UNAVAILABLE_NOTICE if caso.falha_previsao else INCOMPLETE_NOTICE
    comparacao = aviso_falha if incompleto else ""
    if termico["comparison_notice"] != comparacao:
        erros.append("aviso de comparação incorreto")
    return erros


class Q11ConsistenciaTermicaTests(SimpleTestCase):
    def test_universo_tem_20_casos_incluindo_empate_e_previsao_ausente(self):
        self.assertEqual(len(CASOS), 20)
        self.assertEqual(len({caso.codigo for caso in CASOS}), 20)

    def test_casos_parametrizados(self):
        corretos = 0
        exportados = []
        for caso in CASOS:
            resultado = executar(caso)
            erros = divergencias(caso, resultado)
            with self.subTest(caso=caso.codigo, descricao=caso.descricao):
                self.assertEqual(erros, [])
            corretos += not erros
            exportados.append({"codigo": caso.codigo, "descricao": caso.descricao,
                               "destaque": caso.destaque, "resposta": resultado})
        print(f"\nQ-11: {corretos}/{len(CASOS)} casos corretos = "
              f"{corretos / len(CASOS) * 100:.0f}% (meta 100%)")
        if os.getenv("Q11_EXPORT"):
            FIXTURE.parent.mkdir(parents=True, exist_ok=True)
            FIXTURE.write_text(json.dumps(exportados, ensure_ascii=False, indent=2) + "\n",
                               encoding="utf-8")
