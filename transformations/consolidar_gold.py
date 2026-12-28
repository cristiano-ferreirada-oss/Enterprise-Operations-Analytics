import pandas as pd
from pathlib import Path

BASE = ["empresa", "ano", "receita", "custo", "lucro_bruto",
        "resultado_operacional", "lucro_liquido", "fco",
        "fco_ajustado_risco_sacado", "caixa",
        "estoque", "ativo_total", "patrimonio",
        "divida_bruta", "divida_liquida", "pais", "moeda"]


def consolidar(br, us):
    br = br.copy()
    us = us.copy()
    br["pais"] = "BR"
    br["moeda"] = "BRL"

    if "fco_ajustado_risco_sacado" not in us.columns:
        us["fco_ajustado_risco_sacado"] = us["fco"]
    # EUA traz 2016 como base das medias; Brasil ja traz as medias prontas,
    # mas aqui tudo e recalculado com a mesma formula.
    # Para o Brasil, 2017 fica sem media nesta consolidacao se nao houver 2016:
    # por isso as medias brasileiras de 2017 sao preservadas abaixo.
    medias_br_2017 = br[br["ano"] == 2017].set_index("empresa")[
        ["estoque_medio", "patrimonio_medio", "ativo_medio"]]

    geral = pd.concat([br[BASE], us[BASE]], ignore_index=True)
    geral = geral.sort_values(["empresa", "ano"]).reset_index(drop=True)

    g = geral.groupby("empresa")
    for campo in ["estoque", "patrimonio", "ativo_total"]:
        geral[f"{campo}_medio"] = (geral[campo] + g[campo].shift(1)) / 2
    geral = geral.rename(columns={"ativo_total_medio": "ativo_medio"})

    # Restaura as medias brasileiras de 2017, calculadas com saldo de 2016
    for empresa, medias in medias_br_2017.iterrows():
        mask = (geral["empresa"] == empresa) & (geral["ano"] == 2017)
        for col, valor in medias.items():
            geral.loc[mask, col] = valor

    geral["margem_bruta"] = geral["lucro_bruto"] / geral["receita"]
    geral["margem_liquida"] = geral["lucro_liquido"] / geral["receita"]
    geral["divida_liquida_receita"] = geral["divida_liquida"] / geral["receita"]
    geral["giro_estoque"] = geral["custo"].abs() / geral["estoque_medio"]
    geral["prazo_estoque_dias"] = 365 / geral["giro_estoque"]
    geral["roa"] = geral["lucro_liquido"] / geral["ativo_medio"]

    geral["conversao_caixa"] = geral["fco_ajustado_risco_sacado"] / geral["lucro_liquido"]
    geral.loc[geral["lucro_liquido"] <= 0, "conversao_caixa"] = pd.NA
    geral["conversao_status"] = "interpretável"
    geral.loc[geral["lucro_liquido"] <= 0, "conversao_status"] = \
        "não interpretável - lucro negativo"

    geral["roe"] = geral["lucro_liquido"] / geral["patrimonio_medio"]
    geral.loc[geral["patrimonio_medio"] <= 0, "roe"] = pd.NA
    geral["roe_status"] = "interpretável"
    geral.loc[geral["patrimonio_medio"] <= 0, "roe_status"] = \
        "não interpretável - PL médio negativo"

    return geral[geral["ano"] >= 2017].reset_index(drop=True)


def main():
    br = pd.read_csv("data/gold/comparative/indicadores_comparativo.csv", sep=";")
    us = pd.read_csv("data/gold/comparative/indicadores_eua.csv", sep=";")
    geral = consolidar(br, us)

    destino = Path("data/gold/comparative/indicadores_geral.csv")
    destino.parent.mkdir(parents=True, exist_ok=True)
    geral.to_csv(destino, index=False, sep=";")
    print(geral.groupby(["pais", "empresa"]).size().to_dict())
    print("nulos:", geral.isna().sum()[geral.isna().sum() > 0].to_dict())
    print(f"Gold geral salvo: {len(geral)} linhas")


if __name__ == "__main__":
    main()
