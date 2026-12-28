"""Executa um arquivo .sql contra data/gold/analytics.db.

Uso: py sql/executar.py sql/consultas/01_margem_por_pais.sql
"""
import sqlite3
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
BANCO = RAIZ / "data" / "gold" / "analytics.db"

def main():
    arquivo = Path(sys.argv[1])
    con = sqlite3.connect(BANCO)
    cursor = con.execute(arquivo.read_text(encoding="utf-8"))
    colunas = [d[0] for d in cursor.description]
    linhas = cursor.fetchall()
    print(" | ".join(colunas))
    for linha in linhas:
        print(" | ".join("" if v is None else
                          f"{v:.4f}" if isinstance(v, float) else str(v)
                          for v in linha))
    print(f"({len(linhas)} linhas)")
    con.close()

if __name__ == "__main__":
    main()
