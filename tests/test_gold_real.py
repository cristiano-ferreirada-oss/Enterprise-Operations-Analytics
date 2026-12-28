"""Qualidade da Gold real gerada. Fora da suite padrao (marker gold_real):
rode com `python -m pytest -m gold_real` apos gerar data/gold."""
from pathlib import Path

import pandas as pd
import pytest

pytestmark = pytest.mark.gold_real

GOLD = Path("data/gold/comparative/indicadores_geral.csv")
EMPRESAS = {"americanas", "magalu", "renner", "macys", "target", "walmart"}
ANOS = set(range(2017, 2026))


@pytest.fixture(scope="module")
def geral():
    if not GOLD.exists():
        pytest.fail(f"{GOLD} nao existe: rode o pipeline antes")
    return pd.read_csv(GOLD, sep=";")


def test_grade_completa_54_linhas(geral):
    assert len(geral) == 54
    assert set(geral["empresa"]) == EMPRESAS
    assert set(geral["ano"]) == ANOS
    assert not geral.duplicated(["empresa", "ano"]).any()
    assert (geral.groupby("empresa")["ano"].count() == 9).all()


def test_campos_essenciais_preenchidos(geral):
    essenciais = [c for c in geral.columns
                  if c not in ("conversao_caixa", "roe")]
    assert geral[essenciais].notna().all().all()


def test_nan_apenas_onde_esperado(geral):
    conv = geral[geral["conversao_caixa"].isna()]
    assert len(conv) == 6
    assert (conv["lucro_liquido"] <= 0).all()
    assert conv["conversao_status"].str.contains("lucro negativo").all()
    roe = geral[geral["roe"].isna()]
    assert set(roe["empresa"]) == {"americanas"}
    assert (roe["patrimonio_medio"] <= 0).all()
    assert roe["roe_status"].str.contains("PL médio negativo").all()