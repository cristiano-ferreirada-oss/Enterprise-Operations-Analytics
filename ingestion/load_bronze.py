import pandas as pd
from pathlib import Path

BASE = Path("data")
EMPRESAS = {
    "americanas": "AMERICANAS",
    "renner": "RENNER",
    "magalu": "MAGAZINE LUIZA",
}

for ano in [2023, 2024, 2025]:
    pasta_raw = BASE / "raw" / "cvm" / str(ano)
    # pega só os consolidados (_con_)
    arquivos = list(pasta_raw.glob("*_con_*.csv"))

    for arquivo in arquivos:
        print(f"Lendo {arquivo.name}...")
        df = pd.read_csv(
            arquivo, sep=";", encoding="latin1", low_memory=False
        )

        for pasta_empresa, termo in EMPRESAS.items():
            filtrado = df[
                df["DENOM_CIA"].str.contains(termo, case=False, na=False)
            ]

            if len(filtrado) == 0:
                continue

            destino = BASE / "bronze" / pasta_empresa
            destino.mkdir(parents=True, exist_ok=True)
            filtrado.to_csv(
                destino / f"{arquivo.stem}.csv",
                index=False, sep=";", encoding="utf-8"
            )
            print(f"  -> {pasta_empresa}: {len(filtrado)} linhas")

print("Bronze pronto!")