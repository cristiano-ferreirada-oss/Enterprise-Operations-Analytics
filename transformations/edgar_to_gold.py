import json
import glob
from datetime import date
from pathlib import Path

import pandas as pd

# Mapeamento de tags XBRL por empresa.
# Receita, FCO: mesma tag nas tres.
# Custo: Walmart usa CostOfRevenue, as outras CostOfGoodsAndServicesSold.
# Lucro Target: emenda de tag em 2021/2022.
# Caixa Target: tag ja inclui aplicacoes de curto prazo.
# Divida: definicao varia por tag disponivel, ver README.
MAPA = {
    "macys": {
        "receita": ["RevenueFromContractWithCustomerExcludingAssessedTax"],
        "custo": ["CostOfGoodsAndServicesSold"],
        "lucro_liquido": ["NetIncomeLoss"],
        "fco": ["NetCashProvidedByUsedInOperatingActivities"],
        "caixa": ["CashAndCashEquivalentsAtCarryingValue"],
        "divida": ["LongTermDebtAndCapitalLeaseObligations", "DebtCurrent"],
    },
    "target": {
        "receita": ["RevenueFromContractWithCustomerExcludingAssessedTax"],
        "custo": ["CostOfGoodsAndServicesSold"],
        "lucro_liquido": ["NetIncomeLoss",
                           "NetIncomeLossAvailableToCommonStockholdersBasic"],
        "fco": ["NetCashProvidedByUsedInOperatingActivities"],
        "caixa": ["CashCashEquivalentsAndShortTermInvestments"],
        "divida": ["LongTermDebtAndCapitalLeaseObligations",
                   "LongTermDebtAndCapitalLeaseObligationsCurrent"],
    },
    "walmart": {
        "receita": ["RevenueFromContractWithCustomerExcludingAssessedTax"],
        "custo": ["CostOfRevenue"],
        "lucro_liquido": ["NetIncomeLoss"],
        "fco": ["NetCashProvidedByUsedInOperatingActivities"],
        "caixa": ["CashAndCashEquivalentsAtCarryingValue"],
        "divida": ["LongTermDebt", "ShortTermBorrowings"],
    },
}

# Campos com a mesma tag nas tres empresas
for _mapa in MAPA.values():
    _mapa.update({
        "estoque": ["InventoryNet"],
        "ativo_total": ["Assets"],
        "patrimonio": ["StockholdersEquity"],
        "resultado_operacional": ["OperatingIncomeLoss"],
    })

FLUXO = {"receita", "custo", "lucro_liquido", "fco", "resultado_operacional"}


def extrair(gaap, tags, fluxo):
    """Retorna {ano: valor}. Tags seguintes so preenchem anos faltantes."""
    resultado = {}
    for tag in tags:
        if tag not in gaap:
            continue
        por_ano = {}
        for v in gaap[tag]["units"].get("USD", []):
            if v.get("form") != "10-K" or v.get("fp") != "FY":
                continue
            if fluxo:
                if "start" not in v:
                    continue
                dias = (date.fromisoformat(v["end"])
                        - date.fromisoformat(v["start"])).days
                if not 300 <= dias <= 400:
                    continue
            elif "start" in v:
                continue
            ano = int(v["end"][:4]) - 1  # ano fiscal fecha em jan/fev
            if ano not in por_ano or v["filed"] > por_ano[ano][0]:
                por_ano[ano] = (v["filed"], v["val"])
        for ano, (_, valor) in por_ano.items():
            resultado.setdefault(ano, valor)
    return resultado


def somar(gaap, tags):
    """Divida: soma os componentes ano a ano."""
    total = {}
    for tag in tags:
        for ano, valor in extrair(gaap, [tag], fluxo=False).items():
            total[ano] = total.get(ano, 0) + valor
    return total


linhas = []
for empresa, mapa in MAPA.items():
    arquivo = glob.glob(f"data/raw/edgar/{empresa}/*.json")[0]
    with open(arquivo, encoding="utf-8") as arquivo_json:
        gaap = json.load(arquivo_json)["facts"]["us-gaap"]

    series = {}
    for campo, tags in mapa.items():
        if campo == "divida":
            series[campo] = somar(gaap, tags)
        else:
            series[campo] = extrair(gaap, tags, campo in FLUXO)

    for ano in range(2016, 2026):
        receita = series["receita"].get(ano)
        custo = series["custo"].get(ano)
        lucro = series["lucro_liquido"].get(ano)
        caixa = series["caixa"].get(ano)
        divida = series["divida"].get(ano)
        linhas.append({
            "empresa": empresa,
            "ano": ano,
            "receita": receita,
            "custo": custo,
            "lucro_bruto": receita - custo if receita and custo else None,
            "margem_bruta": (receita - custo) / receita
                            if receita and custo else None,
            "lucro_liquido": lucro,
            "margem_liquida": lucro / receita if lucro and receita else None,
            "fco": series["fco"].get(ano),
            "estoque": series["estoque"].get(ano),
            "ativo_total": series["ativo_total"].get(ano),
            "patrimonio": series["patrimonio"].get(ano),
            "resultado_operacional": series["resultado_operacional"].get(ano),
            "caixa": caixa,
            "divida_bruta": divida,
            "divida_liquida": divida - caixa
                              if divida is not None and caixa is not None
                              else None,
            "pais": "US",
            "moeda": "USD",
        })

gold = pd.DataFrame(linhas)
destino = Path("data/gold/comparative/indicadores_eua.csv")
destino.parent.mkdir(parents=True, exist_ok=True)
gold.to_csv(destino, index=False, sep=";")
print(gold.groupby("empresa").size().to_dict())
print(gold.isna().sum()[gold.isna().sum() > 0].to_dict() or "sem nulos")
print(f"Gold EUA salvo: {len(gold)} linhas")
