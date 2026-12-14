import pandas as pd
from pathlib import Path

BASE = Path("data")

# Contas que a gente quer - busca pelo nome, não precisa decorar código
MAPA = {
    "receita": "Receita de Venda",
    "lucro_bruto": "Resultado Bruto",
    "resultado_operacional": "Resultado Antes do Resultado Financeiro",
    "lucro_liquido": "Lucro/Prejuízo Consolidado do Período",
    "estoque": "Estoques",
    "caixa": "Caixa e Equivalentes de Caixa",
    "ativo_total": "Ativo Total",
    "patrimonio": "Patrimônio Líquido",
}

linhas = []

for empresa in ["americanas", "renner"]:
    df = pd.read_csv(
        BASE / "silver" / empresa / f"{empresa}_silver.csv",
        sep=";", encoding="utf-8", low_memory=False
    )
    df["ano"] = pd.to_datetime(df["DT_REFER"]).dt.year

    for ano, grupo in df.groupby("ano"):
        dados = {"empresa": empresa, "ano": ano}
        for chave, termo in MAPA.items():
            achado = grupo[
                grupo["DS_CONTA"].str.contains(termo, case=False, na=False)
            ]
            # pega o último exercício, evita duplicata
            if len(achado) > 0:
                dados[chave] = achado.sort_values("VL_CONTA").iloc[-1]["VL_CONTA"]
            else:
                dados[chave] = None
        linhas.append(dados)

gold = pd.DataFrame(linhas)
gold["margem_bruta"] = gold["lucro_bruto"] / gold["receita"]
gold["margem_liquida"] = gold["lucro_liquido"] / gold["receita"]
gold["roe"] = gold["lucro_liquido"] / gold["patrimonio"]
gold["roa"] = gold["lucro_liquido"] / gold["ativo_total"]

out = BASE / "gold" / "comparative"
out.mkdir(parents=True, exist_ok=True)
gold.to_csv(out / "indicadores_comparativo.csv", index=False, sep=";", encoding="utf-8")
print(gold)
print("Gold pronto!")