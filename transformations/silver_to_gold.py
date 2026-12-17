import pandas as pd
from pathlib import Path

BASE = Path("data")

# Contas pelo código da CVM, não pelo nome: busca exata e rastreável
MAPA = {
    "receita": "3.01",
    "lucro_bruto": "3.03",
    "resultado_operacional": "3.05",
    "lucro_liquido": "3.11",
    "caixa": "1.01.01",
    "estoque": "1.01.04",
    "ativo_total": "1",
    "patrimonio": "2.03",
}

linhas = []

for empresa in ["americanas", "renner"]:
    df = pd.read_csv(
        BASE / "silver" / empresa / f"{empresa}_silver.csv",
        sep=";", encoding="utf-8", low_memory=False,
        dtype={"CD_CONTA": str}
    )

    # Só exercício atual e só consolidado, como está no README
    df = df[df["ORDEM_EXERC"] == "ÚLTIMO"]
    df = df[df["GRUPO_DFP"].str.contains("Consolidado", case=False, na=False)]

    # Só a versão mais recente de cada conta/data (evita reapresentação duplicada)
    df = df.sort_values("VERSAO").drop_duplicates(
        subset=["DT_REFER", "CD_CONTA"], keep="last"
    )

    # Normaliza escala: tudo em unidade
    df["VL_CONTA"] = pd.to_numeric(df["VL_CONTA"], errors="coerce")
    df.loc[df["ESCALA_MOEDA"] == "MIL", "VL_CONTA"] *= 1000

    df["ano"] = pd.to_datetime(df["DT_REFER"]).dt.year
    df["CD_CONTA"] = df["CD_CONTA"].str.strip()

    for ano, grupo in df.groupby("ano"):
        dados = {"empresa": empresa, "ano": ano}
        for chave, codigo in MAPA.items():
            achado = grupo[grupo["CD_CONTA"] == codigo]
            dados[chave] = achado.iloc[0]["VL_CONTA"] if len(achado) else None
        linhas.append(dados)

gold = pd.DataFrame(linhas).sort_values(["empresa", "ano"])

gold["margem_bruta"] = gold["lucro_bruto"] / gold["receita"]
gold["margem_liquida"] = gold["lucro_liquido"] / gold["receita"]
gold["roe"] = gold["lucro_liquido"] / gold["patrimonio"]
gold["roa"] = gold["lucro_liquido"] / gold["ativo_total"]

# ROE com patrimônio negativo inverte o sinal e não é interpretável
gold["roe_status"] = "interpretável"
pl_negativo = gold["patrimonio"] <= 0
gold.loc[pl_negativo, "roe_status"] = "não interpretável - PL negativo"
gold.loc[pl_negativo, "roe"] = None

out = BASE / "gold" / "comparative"
out.mkdir(parents=True, exist_ok=True)
gold.to_csv(out / "indicadores_comparativo.csv", index=False, sep=";", encoding="utf-8")

print(gold)
print("Gold pronto!")