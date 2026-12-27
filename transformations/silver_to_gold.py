import pandas as pd
from pathlib import Path

BASE = Path("data")

def dividir(numerador, denominador):
    return numerador / denominador.where(denominador != 0)

def selecionar_versao_mais_recente(df):
    df = df.copy()
    df["VERSAO"] = pd.to_numeric(df["VERSAO"], errors="coerce").fillna(0).astype(int)
    return df.sort_values("VERSAO").drop_duplicates(
        subset=["GRUPO_DFP", "DT_REFER", "DT_FIM_EXERC", "ORDEM_EXERC", "CD_CONTA"],
        keep="last"
    )

def aplicar_escala(df):
    df = df.copy()
    df["VL_CONTA"] = pd.to_numeric(df["VL_CONTA"], errors="coerce")
    df.loc[df["ESCALA_MOEDA"] == "MIL", "VL_CONTA"] *= 1000
    return df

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

def calcular_indicadores(linhas):
    gold = pd.DataFrame(linhas).sort_values(["empresa", "ano"])
    gold["margem_bruta"] = dividir(gold["lucro_bruto"], gold["receita"])
    gold["margem_liquida"] = dividir(gold["lucro_liquido"], gold["receita"])

    # 4) Caixa, endividamento e estoque
    # FCO ajustado: remove o fluxo bruto de fornecedores-convenio (risco sacado)
    # classificado no financiamento. Sem isso, o FCO da Magalu nao e comparavel.
    gold["fco_ajustado_risco_sacado"] = gold["fco"] + gold["fco_convenio"].fillna(0)
    gold["conversao_caixa"] = dividir(gold["fco_ajustado_risco_sacado"], gold["lucro_liquido"])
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
    estoque_inicial = gold["estoque_anterior"].notna() if "estoque_anterior" in gold else pd.Series(False, index=gold.index)
    if "estoque_anterior" in gold:
        gold.loc[estoque_inicial, "estoque_medio"] = (
            gold.loc[estoque_inicial, "estoque"] + gold.loc[estoque_inicial, "estoque_anterior"]
        ) / 2
    gold["giro_estoque"] = dividir(gold["custo"].abs(), gold["estoque_medio"])
    gold["prazo_estoque_dias"] = dividir(365, gold["giro_estoque"])

    # 3) ROE/ROA com saldos médios
    gold["patrimonio_medio"] = gold.groupby("empresa")["patrimonio"].transform(
        lambda s: (s + s.shift(1)) / 2
    )
    if "patrimonio_anterior" in gold:
        patrimonio_inicial = gold["patrimonio_anterior"].notna()
        gold.loc[patrimonio_inicial, "patrimonio_medio"] = (
            gold.loc[patrimonio_inicial, "patrimonio"] + gold.loc[patrimonio_inicial, "patrimonio_anterior"]
        ) / 2
    gold["ativo_medio"] = gold.groupby("empresa")["ativo_total"].transform(
        lambda s: (s + s.shift(1)) / 2
    )
    if "ativo_total_anterior" in gold:
        ativo_inicial = gold["ativo_total_anterior"].notna()
        gold.loc[ativo_inicial, "ativo_medio"] = (
            gold.loc[ativo_inicial, "ativo_total"] + gold.loc[ativo_inicial, "ativo_total_anterior"]
        ) / 2
    gold["roe"] = dividir(gold["lucro_liquido"], gold["patrimonio_medio"])
    gold["roa"] = dividir(gold["lucro_liquido"], gold["ativo_medio"])

    gold["roe_status"] = "interpretável"
    sem_media = gold["patrimonio_medio"].isna()
    pl_negativo = gold["patrimonio_medio"] <= 0
    gold.loc[sem_media, "roe_status"] = "não calculável - sem saldo anterior"
    gold.loc[pl_negativo, "roe_status"] = "não interpretável - PL médio negativo"
    gold.loc[sem_media | pl_negativo, "roe"] = None

    gold = gold.drop(columns=[c for c in gold.columns if c.endswith("_anterior")])
    gold = gold.replace([float("inf"), float("-inf")], None)
    return gold

def extrair_fco_convenio(grupo):
    """Fluxo de fornecedores-convênio no financiamento (6.03), ou 0 se ausente."""
    convenio = grupo[
        grupo["CD_CONTA"].str.startswith("6.03")
        & grupo["DS_CONTA"].str.contains("fornecedores - conv", case=False, na=False)
    ]
    return convenio.iloc[0]["VL_CONTA"] if len(convenio) else 0

def main():
    linhas = []
    saldos_anteriores = {}

    for empresa in ["americanas", "renner", "magalu"]:
        df = pd.read_csv(
            BASE / "silver" / empresa / f"{empresa}_silver.csv",
            sep=";", encoding="utf-8", low_memory=False,
            dtype={"CD_CONTA": str}
        )

        df = df[df["GRUPO_DFP"].str.contains("Consolidado", case=False, na=False)]
        df = selecionar_versao_mais_recente(df)
        df = aplicar_escala(df)

        # 2) Ano do exercício fiscal
        df["ano"] = pd.to_datetime(df["DT_FIM_EXERC"]).dt.year
        df["CD_CONTA"] = df["CD_CONTA"].str.strip()

        # Saldo final do ano anterior ao primeiro da série (PENÚLTIMO)
        ano_inicial = df.loc[df["ORDEM_EXERC"] == "ÚLTIMO", "ano"].min()
        anterior = df[(df["ORDEM_EXERC"] == "PENÚLTIMO") & (df["ano"] == ano_inicial - 1)]
        saldos_anteriores[empresa] = {}
        for chave in ["estoque", "ativo_total", "patrimonio"]:
            achado = anterior[anterior["CD_CONTA"] == MAPA[chave]]
            saldos_anteriores[empresa][chave] = achado.iloc[0]["VL_CONTA"] if len(achado) else None

        df = df[df["ORDEM_EXERC"] == "ÚLTIMO"]

        for ano, grupo in df.groupby("ano"):
            dados = {"empresa": empresa, "ano": ano}
            for chave, codigo in MAPA.items():
                achado = grupo[grupo["CD_CONTA"] == codigo]
                if len(achado):
                    dados[chave] = achado.iloc[0]["VL_CONTA"]
                else:
                    dados[chave] = None
                    print(f"AVISO: {empresa} {ano}: conta {codigo} ({chave}) não encontrada")
            dados["fco_convenio"] = extrair_fco_convenio(grupo)
            if ano == ano_inicial:
                for chave in ["estoque", "ativo_total", "patrimonio"]:
                    dados[f"{chave}_anterior"] = saldos_anteriores[empresa][chave]
            linhas.append(dados)

    gold = calcular_indicadores(linhas)

    out = BASE / "gold" / "comparative"
    out.mkdir(parents=True, exist_ok=True)
    gold.to_csv(out / "indicadores_comparativo.csv", index=False, sep=";", encoding="utf-8")
    print(gold)
    print("Gold pronto!")

if __name__ == "__main__":
    main()