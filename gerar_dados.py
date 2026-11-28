"""Gera um dataset FICTÍCIO de KPIs de uma operação de atendimento.
Nenhum dado real de empresa é usado. Rode: python gerar_dados.py
"""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)

datas = pd.bdate_range("2026-01-01", "2026-06-30")  # dias úteis
equipes = {"A": 0.00, "B": 0.01, "C": 0.04, "D": 0.02, "E": 0.00}  # "penalidade" de ABS por equipe

linhas = []
for data in datas:
    for equipe, extra_abs in equipes.items():
        escalados = int(rng.integers(18, 26))
        abs_base = 0.06 + extra_abs + (0.04 if data.dayofweek == 0 else 0)  # segunda-feira pesa mais
        abs_taxa = np.clip(rng.normal(abs_base, 0.015), 0.01, 0.30)
        presentes = int(round(escalados * (1 - abs_taxa)))
        chamadas = int(presentes * rng.integers(55, 75))
        capacidade = presentes * 62  # cada agente atende ~62 chamadas/dia em média
        atendidas = min(chamadas, int(capacidade * rng.uniform(0.95, 1.05)))
        abandono = 1 - atendidas / chamadas
        tma = rng.normal(410 + 600 * abs_taxa, 20)  # mais ABS -> operação sobrecarregada -> TMA maior
        csat = np.clip(rng.normal(4.5 - 5 * abandono - (tma - 410) / 400, 0.15), 1, 5)
        nps = np.clip(rng.normal(60 - 150 * abandono - (tma - 410) / 8, 5), -100, 100)
        linhas.append([data.date(), equipe, escalados, presentes, chamadas, atendidas,
                       round(tma), round(csat, 2), round(nps)])

df = pd.DataFrame(linhas, columns=["data", "equipe", "agentes_escalados", "agentes_presentes",
                                   "chamadas_recebidas", "chamadas_atendidas",
                                   "tma_segundos", "csat", "nps"])
df.to_csv("data/kpis_atendimento.csv", index=False)
print(df.shape)
