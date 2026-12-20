import pandas as pd
from pathlib import Path

BASE = Path("data")

def dividir(numerador, denominador):
    return numerador / denominador.where(denominador != 0)

MAPA = {
    "receita": "3.01",
    "lucro_bruto": "3.03",
    "resultado_operacional": "3.05",
    "lucro_liquido": "3.11",
    "caixa": "1.01.01",
    "estoque": "1.01.04",
    "ativo_total": "1",
    "patrimonio": "2.03",
    "custo": "3.02",
    "divida_cp": "2.01.04",
    "divida_lp": "2.02.01",
    "fco": "6.01",
}

linhas = []

for empresa in ["americanas", "renner"]:
    df = pd.read_csv(
        BASE / "silver" / empresa / f"{empresa}_silver.csv",
        sep=";", encoding="utf-8", low_memory=False,
        dtype={"CD_CONTA": str}
    )

    df = df[df["ORDEM_EXERC"] == "ÚLTIMO"]
    df = df[df["GRUPO_DFP"].str.contains("Consolidado", case=False, na=False)]

    # 1) Versão mais recente dentro de demonstrativo/exercício/conta
    df["VERSAO"] = pd.to_numeric(df["VERSAO"], errors="coerce").fillna(0).astype(int)
    df = df.sort_values("VERSAO").drop_duplicates(
        subset=["GRUPO_DFP", "DT_REFER", "DT_FIM_EXERC", "ORDEM_EXERC", "CD_CONTA"],
        keep="last"
    )

    df["VL_CONTA"] = pd.to_numeric(df["VL_CONTA"], errors="coerce")
    df.loc[df["ESCALA_MOEDA"] == "MIL", "VL_CONTA"] *= 1000

    # 2) Ano do exercício fiscal
    df["ano"] = pd.to_datetime(df["DT_FIM_EXERC"]).dt.year
    df["CD_CONTA"] = df["CD_CONTA"].str.strip()

    for ano, grupo in df.groupby("ano"):
        dados = {"empresa": empresa, "ano": ano}
        for chave, codigo in MAPA.items():
            achado = grupo[grupo["CD_CONTA"] == codigo]
            dados[chave] = achado.iloc[0]["VL_CONTA"] if len(achado) else None
        linhas.append(dados)

gold = pd.DataFrame(linhas).sort_values(["empresa", "ano"])
gold["margem_bruta"] = dividir(gold["lucro_bruto"], gold["receita"])
gold["margem_liquida"] = dividir(gold["lucro_liquido"], gold["receita"])

# 4) Caixa, endividamento e estoque
gold["conversao_caixa"] = dividir(gold["fco"], gold["lucro_liquido"])
gold["conversao_status"] = "interpretável"
lucro_negativo = gold["lucro_liquido"] <= 0
gold.loc[lucro_negativo, "conversao_status"] = "não interpretável - lucro negativo"
gold.loc[lucro_negativo, "conversao_caixa"] = None
gold["divida_bruta"] = gold["divida_cp"] + gold["divida_lp"]
gold["divida_liquida"] = gold["divida_bruta"] - gold["caixa"]
gold["divida_liquida_receita"] = dividir(gold["divida_liquida"], gold["receita"])

gold["estoque_medio"] = gold.groupby("empresa")["estoque"].transform(
    lambda s: (s + s.shift(1)) / 2
)
gold["giro_estoque"] = dividir(gold["custo"].abs(), gold["estoque_medio"])
gold["prazo_estoque_dias"] = dividir(365, gold["giro_estoque"])

# 3) ROE/ROA com saldos médios
gold["patrimonio_medio"] = gold.groupby("empresa")["patrimonio"].transform(
    lambda s: (s + s.shift(1)) / 2
)
gold["ativo_medio"] = gold.groupby("empresa")["ativo_total"].transform(
    lambda s: (s + s.shift(1)) / 2
)
gold["roe"] = dividir(gold["lucro_liquido"], gold["patrimonio_medio"])
gold["roa"] = dividir(gold["lucro_liquido"], gold["ativo_medio"])

gold["roe_status"] = "interpretável"
sem_media = gold["patrimonio_medio"].isna()
pl_negativo = gold["patrimonio_medio"] <= 0
gold.loc[sem_media, "roe_status"] = "não calculável - sem saldo anterior"
gold.loc[pl_negativo, "roe_status"] = "não interpretável - PL médio negativo"
gold.loc[sem_media | pl_negativo, "roe"] = None

gold = gold.replace([float("inf"), float("-inf")], None)

out = BASE / "gold" / "comparative"
out.mkdir(parents=True, exist_ok=True)
gold.to_csv(out / "indicadores_comparativo.csv", index=False, sep=";", encoding="utf-8")
print(gold)
print("Gold pronto!")