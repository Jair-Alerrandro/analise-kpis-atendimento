# 📞 Análise de KPIs de uma Operação de Atendimento

Análise exploratória de indicadores de atendimento (absenteísmo, TMA, abandono, CSAT e NPS) para identificar **quando** e **onde** a operação perde performance e o que isso causa na experiência do cliente.

> ⚠️ Os dados são **fictícios**, gerados pelo script `gerar_dados.py`. Nenhuma informação de empresa real foi usada.

## 🎯 Problema de negócio
1. Em quais dias e equipes o absenteísmo (ABS) é mais crítico?
2. O ABS afeta o tempo médio de atendimento (TMA)?
3. O que mais pesa na satisfação do cliente (CSAT e NPS)?

## 🗂️ Dados
Arquivo `data/kpis_atendimento.csv`, com 645 linhas (5 equipes, dias úteis de janeiro a junho de 2026).

| Coluna | Descrição |
|---|---|
| data, equipe | Dia e equipe (A a E) |
| agentes_escalados, agentes_presentes | Base para calcular o ABS |
| chamadas_recebidas, chamadas_atendidas | Base para calcular o abandono |
| tma_segundos | Tempo médio de atendimento |
| csat, nps | Satisfação (1 a 5) e NPS (-100 a 100) |

## 🛠️ Ferramentas
Python · Pandas · Matplotlib · Seaborn · Jupyter Notebook · Git

## 📊 Principais resultados

![ABS por dia da semana](images/abs_por_dia.png)
![ABS por equipe](images/abs_por_equipe.png)
![Correlação entre indicadores](images/correlacao_indicadores.png)

- **Segunda-feira** concentra o maior absenteísmo (cerca de 11,7%, contra cerca de 7,2% nos demais dias).
- A **Equipe C** tem o pior cenário: maior ABS, maior TMA e menores CSAT e NPS.
- O **abandono** é o indicador mais ligado à satisfação (correlação de cerca de -0,89 com o CSAT).

## ✅ Recomendações
- Reforçar escala e engajamento às segundas-feiras
- Plano de ação focado na Equipe C
- Acompanhar o abandono diariamente

## ▶️ Como reproduzir
1. Clone o repositório
2. Crie e ative um ambiente virtual e rode `pip install -r requirements.txt`
3. Rode `python gerar_dados.py` para gerar os dados
4. Abra `notebooks/analise.ipynb` no VS Code e execute todas as células

## 🚀 Próximos passos
- Dashboard no Power BI com os mesmos dados
- Modelo simples para prever o ABS por dia da semana