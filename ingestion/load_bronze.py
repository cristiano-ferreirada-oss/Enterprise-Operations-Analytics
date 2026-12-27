import pandas as pd
from pathlib import Path

BASE = Path("data")

# Filtro por codigo CVM, nao por nome: "AMERICANAS" casa duas companhias.
# Americanas e uma emenda: Lojas Americanas consolidada (8087) ate 2020,
# Americanas S.A. ex-B2W (20990) de 2021 em diante, apos a fusao.
CODIGOS = {
    "renner": 8133,
    "magalu": 22470,
}

def codigo_americanas(ano):
    return 8087 if ano <= 2020 else 20990

for ano in range(2017, 2026):
    pasta_raw = BASE / "raw" / "cvm" / str(ano)
    arquivos = list(pasta_raw.glob("*_con_*.csv"))
    codigos = dict(CODIGOS, americanas=codigo_americanas(ano))

    for arquivo in arquivos:
        print(f"Lendo {arquivo.name}...")
        df = pd.read_csv(
            arquivo, sep=";", encoding="latin1", low_memory=False
        )

        for pasta_empresa, codigo in codigos.items():
            filtrado = df[df["CD_CVM"] == codigo]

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