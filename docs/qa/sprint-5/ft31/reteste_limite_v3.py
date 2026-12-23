"""Reteste do limite de empate de 0,50 °C·h da RN-10 (FT-31) na v3.0.0.

Executar na pasta backend, com as dependências instaladas e o histórico do Git disponível:
    python ../docs/qa/sprint-5/ft31/reteste_limite_v3.py

Compara a regra atual com a versão anterior à PR #111. A rota 2 é sempre a mais rápida:
abaixo de 0,50 há empate e ela vence; a partir de 0,50 vence a rota 1, de menor exposição.
"""
import os
import subprocess
import sys
import types

sys.path.insert(0, os.getcwd())
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django

django.setup()
from django.conf import settings
from routing.thermal import highlight_route

ANTES_DA_PR_111 = "2a7effc^1:backend/routing/thermal.py"
fonte = subprocess.run(
    ["git", "show", ANTES_DA_PR_111], capture_output=True, check=True,
).stdout.decode("utf-8")
anterior = types.ModuleType("thermal_anterior")
exec(compile(fonte, "thermal_anterior.py", "exec"), anterior.__dict__)

LIMITE = settings.THERMAL_RULES["tie_degree_hours"]


def rotas(menor, maior):
    return [
        {"id": 1, "duration_minutes": 120, "thermal": {"degree_hours": menor, "average_c": 24}},
        {"id": 2, "duration_minutes": 60, "thermal": {"degree_hours": maior, "average_c": 25}},
    ]


falhas = 0
print(f"Limite configurado: {LIMITE} °C·h")
for diferenca, esperado in ((49, 2), (50, 1), (51, 1)):
    erros_atual, erros_antes = [], []
    for centesimos in range(10001):
        par = round(centesimos / 100, 2), round((centesimos + diferenca) / 100, 2)
        if [highlight_route(rotas(*par), LIMITE) for _ in range(2)] != [esperado] * 2:
            erros_atual.append(par)
        if anterior.highlight_route(rotas(*par)) != esperado:
            erros_antes.append(par)
    falhas += len(erros_atual)
    print(
        f"Diferença 0,{diferenca}: 10001 pares, esperado rota {esperado} | "
        f"erros na versão atual: {len(erros_atual)} | "
        f"erros antes da PR #111: {len(erros_antes)} {erros_antes[:4] or ''}".rstrip()
    )
print("RESULTADO:", "APROVADO" if not falhas else "REPROVADO")
sys.exit(bool(falhas))
