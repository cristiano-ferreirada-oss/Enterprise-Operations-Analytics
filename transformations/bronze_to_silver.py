import pandas as pd
from pathlib import Path

BASE = Path("data")

# Colunas da DFP/CVM mantidas para rastreabilidade e filtros na Gold
COLS = [
    "CNPJ_CIA",
    "CD_CVM",
    "DENOM_CIA",
    "DT_REFER",
    "VERSAO",
    "ORDEM_EXERC",
    "DT_INI_EXERC",
    "DT_FIM_EXERC",
    "GRUPO_DFP",
    "MOEDA",
    "ESCALA_MOEDA",
    "CD_CONTA",
    "DS_CONTA",
    "VL_CONTA",
    "ST_CONTA_FIXA",
]

for empresa in ["americanas", "renner", "magalu"]:
    pasta = BASE / "bronze" / empresa
    arquivos = list(pasta.glob("*.csv"))
    if not arquivos:
        raise FileNotFoundError(f"{empresa}: nenhum CSV encontrado em {pasta}")

    lista = []

    for arquivo in arquivos:
        df = pd.read_csv(
            arquivo, sep=";", encoding="utf-8", low_memory=False,
            dtype={"CD_CONTA": str}
        )
        # mantém só colunas que importam
        df = df[[c for c in COLS if c in df.columns]]
        df["arquivo"] = arquivo.name
        lista.append(df)

    final = pd.concat(lista, ignore_index=True)

    moedas = set(final["MOEDA"].dropna().unique())
    if moedas != {"REAL"}:
        raise ValueError(f"{empresa}: MOEDA inesperada: {moedas}")

    final["VL_CONTA"] = pd.to_numeric(final["VL_CONTA"], errors="coerce")
    total_antes = len(final)
    final = final.dropna(subset=["VL_CONTA"])
    descartadas = total_antes - len(final)

    destino = BASE / "silver" / empresa
    destino.mkdir(parents=True, exist_ok=True)
    final.to_csv(destino / f"{empresa}_silver.csv", index=False, sep=";", encoding="utf-8")
    print(f"{empresa}: {len(final)} linhas ({descartadas} descartadas sem VL_CONTA) -> silver pronto!")

print("Silver pronto!")