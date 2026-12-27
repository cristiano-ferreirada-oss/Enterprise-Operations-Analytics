from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import pandas as pd

BASE = Path("data")
SAIDA = Path("reports") / "figuras"

CORES = {
    "americanas": "#c0392b",
    "magalu": "#2471a3",
    "renner": "#229954",
}
ROTULOS = {
    "americanas": "Americanas",
    "magalu": "Magalu",
    "renner": "Renner",
}

def desenhar(ax, df, coluna, titulo, percentual=False):
    tabela = df.pivot(index="ano", columns="empresa", values=coluna)
    for empresa in tabela.columns:
        serie = tabela[empresa].dropna()
        ax.plot(
            serie.index, serie.values,
            marker="o", linewidth=2,
            color=CORES.get(empresa),
            label=ROTULOS.get(empresa, empresa),
        )
    ax.axhline(0, color="gray", linewidth=0.8)
    ax.set_title(titulo)
    ax.set_xlabel("Ano")
    ax.set_xticks(sorted(df["ano"].unique()))
    ax.grid(True, axis="y", alpha=0.3)
    if percentual:
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=1))
    ax.legend()

def salvar(fig, nome):
    SAIDA.mkdir(parents=True, exist_ok=True)
    caminho = SAIDA / nome
    fig.tight_layout()
    fig.savefig(caminho, dpi=150)
    plt.close(fig)
    print(caminho)

def main():
    df = pd.read_csv(
        BASE / "gold" / "comparative" / "indicadores_comparativo.csv",
        sep=";", encoding="utf-8",
    )

    fig, eixos = plt.subplots(1, 2, figsize=(11, 4), sharex=True)
    desenhar(eixos[0], df, "margem_bruta", "Margem bruta", percentual=True)
    desenhar(eixos[1], df, "margem_liquida", "Margem líquida", percentual=True)
    salvar(fig, "margens.png")

    fig, eixos = plt.subplots(1, 2, figsize=(11, 4), sharex=True)
    desenhar(eixos[0], df, "roe", "ROE", percentual=True)
    desenhar(eixos[1], df, "roa", "ROA", percentual=True)
    salvar(fig, "rentabilidade.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    desenhar(ax, df, "prazo_estoque_dias", "Prazo médio de estoque (dias)")
    salvar(fig, "prazo_estoque.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    desenhar(ax, df, "divida_liquida_receita", "Dívida líquida / receita")
    salvar(fig, "endividamento.png")

    fig, eixos = plt.subplots(1, 2, figsize=(11, 4), sharex=True)
    desenhar(eixos[0], df[df["empresa"] != "magalu"], "conversao_caixa", "Conversão de caixa: Renner e Americanas")
    desenhar(eixos[1], df[df["empresa"] == "magalu"], "conversao_caixa", "Magalu (escala própria)")
    salvar(fig, "conversao_caixa.png")

    print("Gráficos prontos!")

if __name__ == "__main__":
    main()
