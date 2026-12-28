"""Carrega a Gold (indicadores_geral.csv) no modelo SQL (SQLite).

Uso: py sql/carregar_gold.py
Gera: data/gold/analytics.db com dim_empresa e fato_indicadores.
"""
import csv
import sqlite3
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CSV_GOLD = RAIZ / "data" / "gold" / "comparative" / "indicadores_geral.csv"
SCHEMA = RAIZ / "sql" / "schema.sql"
BANCO = RAIZ / "data" / "gold" / "analytics.db"

COLUNAS_FATO = [
    "empresa", "ano", "receita", "custo", "lucro_bruto",
    "resultado_operacional", "lucro_liquido", "fco",
    "fco_ajustado_risco_sacado", "caixa", "estoque", "ativo_total",
    "patrimonio", "divida_bruta", "divida_liquida", "estoque_medio",
    "patrimonio_medio", "ativo_medio", "margem_bruta", "margem_liquida",
    "divida_liquida_receita", "giro_estoque", "prazo_estoque_dias",
    "roa", "conversao_caixa", "conversao_status", "roe", "roe_status",
]
COLUNAS_TEXTO = {"empresa", "conversao_status", "roe_status"}

def converter(coluna, valor):
    if valor is None or valor.strip() == "":
        return None
    if coluna in COLUNAS_TEXTO:
        return valor.strip()
    if coluna == "ano":
        return int(valor)
    return float(valor)

def main():
    with open(CSV_GOLD, encoding="utf-8-sig", newline="") as f:
        linhas = list(csv.DictReader(f, delimiter=";"))

    empresas = sorted({(l["empresa"], l["pais"], l["moeda"]) for l in linhas})

    BANCO.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(BANCO)
    con.executescript("DROP TABLE IF EXISTS fato_indicadores;"
                      "DROP TABLE IF EXISTS dim_empresa;")
    con.executescript(SCHEMA.read_text(encoding="utf-8"))
    con.executemany("INSERT INTO dim_empresa VALUES (?, ?, ?)", empresas)
    placeholders = ", ".join("?" * len(COLUNAS_FATO))
    con.executemany(
        f"INSERT INTO fato_indicadores ({', '.join(COLUNAS_FATO)}) "
        f"VALUES ({placeholders})",
        [[converter(c, l[c]) for c in COLUNAS_FATO] for l in linhas],
    )
    con.commit()
    print(f"dim_empresa: {len(empresas)} empresas")
    print(f"fato_indicadores: {len(linhas)} linhas")
    con.close()

if __name__ == "__main__":
    main()
