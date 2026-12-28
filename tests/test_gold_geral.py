import importlib.util
from pathlib import Path

import pandas as pd
import pytest

_spec = importlib.util.spec_from_file_location(
    "consolidar_gold", Path("transformations/consolidar_gold.py"))
_modulo = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_modulo)
consolidar = _modulo.consolidar

ESCALAS = {"americanas": 20e9, "magalu": 40e9, "renner": 15e9,
           "macys": 25e9, "target": 100e9, "walmart": 500e9}


def _serie(empresa, anos):
    linhas = []
    for ano in anos:
        receita = ESCALAS[empresa] * 1.05 ** (ano - 2017)
        lucro = receita * 0.05
        fco = lucro * 1.8
        ajustado = fco
        if empresa == "macys" and ano == 2020:
            lucro, fco, ajustado = -1e9, -0.5e9, -0.5e9
        if empresa == "magalu" and ano == 2025:
            lucro, ajustado, fco = 1e9, 11e9, 24.5e9
        estoque = receita * 0.15
        patrimonio = receita * 0.4
        ativo = receita * 1.2
        linhas.append(dict(
            empresa=empresa, ano=ano, receita=receita,
            custo=-receita * 0.7, lucro_bruto=receita * 0.3,
            resultado_operacional=receita * 0.08, lucro_liquido=lucro,
            fco=fco, fco_ajustado_risco_sacado=ajustado,
            caixa=receita * 0.1, estoque=estoque, ativo_total=ativo,
            patrimonio=patrimonio, divida_bruta=receita * 0.3,
            divida_liquida=receita * 0.2,
            pais="BR" if empresa in ("americanas", "magalu", "renner") else "US",
            moeda="BRL" if empresa in ("americanas", "magalu", "renner") else "USD",
            estoque_medio=estoque, patrimonio_medio=patrimonio,
            ativo_medio=ativo))
    return linhas


@pytest.fixture
def gold():
    br = pd.DataFrame(
        _serie("americanas", range(2017, 2026))
        + _serie("magalu", range(2017, 2026))
        + _serie("renner", range(2017, 2026)))
    us = pd.DataFrame(
        _serie("macys", range(2016, 2026))
        + _serie("target", range(2016, 2026))
        + _serie("walmart", range(2016, 2026))
    ).drop(columns=["fco_ajustado_risco_sacado",
                    "estoque_medio", "patrimonio_medio", "ativo_medio"])
    return consolidar(br, us)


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


def _linha(**kw):
    base = dict(empresa="magalu", ano=2017, receita=100.0, custo=-60.0,
                lucro_bruto=40.0, resultado_operacional=15.0,
                lucro_liquido=10.0, fco=158.0,
                fco_ajustado_risco_sacado=35.0, caixa=20.0, estoque=20.0,
                ativo_total=200.0, patrimonio=50.0, divida_bruta=30.0,
                divida_liquida=10.0, pais="BR", moeda="BRL",
                estoque_medio=18.0, patrimonio_medio=48.0,
                ativo_medio=190.0)
    base.update(kw)
    return base


@pytest.fixture
def sintetico():
    br = pd.DataFrame([
        _linha(),
        _linha(ano=2018, lucro_liquido=-5.0, estoque=30.0,
               ativo_total=210.0, patrimonio=-70.0),
    ])
    us = pd.DataFrame([
        _linha(empresa="walmart", ano=2016, pais="US", moeda="USD",
               estoque=10.0, patrimonio=40.0, ativo_total=100.0),
        _linha(empresa="walmart", ano=2017, pais="US", moeda="USD",
               receita=200.0, custo=-150.0, lucro_bruto=50.0,
               lucro_liquido=20.0, fco=30.0, estoque=14.0,
               patrimonio=60.0, ativo_total=120.0),
    ]).drop(columns=["fco_ajustado_risco_sacado",
                     "estoque_medio", "patrimonio_medio", "ativo_medio"])
    return consolidar(br, us)


def test_sintetico_conversao_usa_fco_ajustado(sintetico):
    m = sintetico[(sintetico["empresa"] == "magalu")
                  & (sintetico["ano"] == 2017)].iloc[0]
    assert m["conversao_caixa"] == pytest.approx(35.0 / 10.0)
    assert m["conversao_status"] == "interpretável"


def test_sintetico_lucro_negativo_sem_conversao_nem_roe(sintetico):
    m = sintetico[(sintetico["empresa"] == "magalu")
                  & (sintetico["ano"] == 2018)].iloc[0]
    assert pd.isna(m["conversao_caixa"])
    assert "lucro negativo" in m["conversao_status"]
    assert pd.isna(m["roe"])
    assert "PL médio negativo" in m["roe_status"]


def test_sintetico_eua_sem_ajustado_usa_fco_e_media_de_2016(sintetico):
    assert sintetico["ano"].min() == 2017
    w = sintetico[sintetico["empresa"] == "walmart"].iloc[0]
    assert w["conversao_caixa"] == pytest.approx(30.0 / 20.0)
    assert w["estoque_medio"] == pytest.approx(12.0)
    assert w["prazo_estoque_dias"] == pytest.approx(365 / (150.0 / 12.0))
    assert w["roe"] == pytest.approx(20.0 / 50.0)


def test_sintetico_medias_br_2017_preservadas(sintetico):
    m = sintetico[(sintetico["empresa"] == "magalu")
                  & (sintetico["ano"] == 2017)].iloc[0]
    assert m["estoque_medio"] == pytest.approx(18.0)
    assert m["patrimonio_medio"] == pytest.approx(48.0)
    assert m["ativo_medio"] == pytest.approx(190.0)


def test_roe_americanas_2024_pl_fechamento_positivo_media_negativa():
    # Caso real: PL sai de -28,85 bi (2023) para +4,97 bi (2024) apos a
    # reestruturacao, mas a media do periodo segue negativa (-11,94 bi).
    # ROE calculado daria -69% num ano de lucro de 8,28 bi.
    br = pd.DataFrame([
        _linha(empresa="americanas", ano=2023, lucro_liquido=-2.272e9,
               patrimonio=-28.85e9),
        _linha(empresa="americanas", ano=2024, lucro_liquido=8.281e9,
               patrimonio=4.97e9),
    ])
    us = pd.DataFrame([
        _linha(empresa="walmart", ano=2023, pais="US", moeda="USD"),
        _linha(empresa="walmart", ano=2024, pais="US", moeda="USD"),
    ]).drop(columns=["fco_ajustado_risco_sacado",
                     "estoque_medio", "patrimonio_medio", "ativo_medio"])
    geral = consolidar(br, us)
    a = geral[(geral["empresa"] == "americanas")
              & (geral["ano"] == 2024)].iloc[0]
    assert a["lucro_liquido"] > 0
    assert a["patrimonio"] > 0
    assert a["patrimonio_medio"] == pytest.approx(-11.94e9)
    assert pd.isna(a["roe"])
    assert "PL médio negativo" in a["roe_status"]
