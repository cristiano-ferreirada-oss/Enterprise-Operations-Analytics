from pathlib import Path

import pandas as pd
import pytest

CAMINHO = Path("data/gold/comparative/indicadores_geral.csv")


@pytest.fixture
def gold():
    if not CAMINHO.exists():
        pytest.skip("Gold geral ainda não gerada")
    return pd.read_csv(CAMINHO, sep=";")


def test_54_linhas_nove_por_empresa(gold):
    assert len(gold) == 54
    for empresa, grupo in gold.groupby("empresa"):
        assert sorted(grupo["ano"]) == list(range(2017, 2026)), empresa


def test_seis_empresas_dois_paises(gold):
    assert set(gold["empresa"]) == {"americanas", "magalu", "renner",
                                     "macys", "target", "walmart"}
    assert set(gold["pais"]) == {"BR", "US"}


def test_prazo_estoque_positivo(gold):
    assert (gold["prazo_estoque_dias"] > 0).all()


def test_margem_bruta_entre_zero_e_um(gold):
    assert gold["margem_bruta"].between(0, 1).all()


def test_walmart_receita_2025_acima_de_600bi(gold):
    w = gold[(gold["empresa"] == "walmart") & (gold["ano"] == 2025)]
    assert w["receita"].iloc[0] > 600e9


def test_macys_prejuizo_em_2020(gold):
    m = gold[(gold["empresa"] == "macys") & (gold["ano"] == 2020)]
    assert m["lucro_liquido"].iloc[0] < 0


def test_conversao_magalu_usa_fco_ajustado(gold):
    m = gold[(gold["empresa"] == "magalu") & (gold["ano"] == 2025)].iloc[0]
    esperado = m["fco_ajustado_risco_sacado"] / m["lucro_liquido"]
    assert m["conversao_caixa"] == pytest.approx(esperado)
    assert m["conversao_caixa"] < 20