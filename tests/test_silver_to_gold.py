import pandas as pd
from pathlib import Path
import pytest

from transformations.silver_to_gold import (
    aplicar_escala,
    calcular_indicadores,
    dividir,
    extrair_fco_convenio,
    selecionar_versao_mais_recente,
)


def linha_base(**extra):
    linha = {
        "empresa": "teste", "ano": 2024,
        "receita": 1000, "lucro_bruto": 400,
        "resultado_operacional": 200, "lucro_liquido": 100,
        "caixa": 50, "estoque": 200, "ativo_total": 1000,
        "patrimonio": 500, "custo": -600,
        "divida_cp": 100, "divida_lp": 200,
        "fco": 150, "fco_convenio": -30,
        "estoque_anterior": 100, "ativo_total_anterior": 800,
        "patrimonio_anterior": 300,
    }
    linha.update(extra)
    return linha


def test_dividir_por_zero_vira_nan():
    resultado = dividir(pd.Series([10, 10]), pd.Series([2, 0]))
    assert resultado.iloc[0] == 5
    assert pd.isna(resultado.iloc[1])


def test_escala_mil_multiplica_por_mil():
    df = pd.DataFrame({
        "VL_CONTA": ["10", "10"],
        "ESCALA_MOEDA": ["MIL", "UNIDADE"],
    })
    resultado = aplicar_escala(df)
    assert resultado["VL_CONTA"].tolist() == [10000, 10]


def test_versao_mais_recente_vence():
    base = {
        "GRUPO_DFP": "Consolidado", "DT_REFER": "2024-12-31",
        "DT_FIM_EXERC": "2024-12-31", "ORDEM_EXERC": "ÚLTIMO",
        "CD_CONTA": "3.01",
    }
    df = pd.DataFrame([
        {**base, "VERSAO": 1, "VL_CONTA": 100},
        {**base, "VERSAO": 2, "VL_CONTA": 200},
    ])
    resultado = selecionar_versao_mais_recente(df)
    assert resultado["VL_CONTA"].tolist() == [200]

def test_extrair_fco_convenio():
    grupo = pd.DataFrame({
        "CD_CONTA": ["6.03.01", "1.01.01"],
        "DS_CONTA": ["Pagamentos a fornecedores - convênio", "Caixa"],
        "VL_CONTA": [-12300, 500],
    })
    assert extrair_fco_convenio(grupo) == -12300
    assert extrair_fco_convenio(grupo.iloc[[1]]) == 0

def test_indicadores_com_valores_conhecidos():
    gold = calcular_indicadores([linha_base()])
    linha = gold.iloc[0]
    assert linha["margem_bruta"] == pytest.approx(0.4)
    assert linha["margem_liquida"] == pytest.approx(0.1)
    assert linha["fco_ajustado_risco_sacado"] == 120
    assert linha["conversao_caixa"] == pytest.approx(1.2)
    assert linha["divida_liquida"] == 250
    assert linha["estoque_medio"] == 150
    assert linha["giro_estoque"] == pytest.approx(4)
    assert linha["prazo_estoque_dias"] == pytest.approx(91.25)
    assert linha["roe"] == pytest.approx(0.25)
    assert linha["roa"] == pytest.approx(100 / 900)


def test_lucro_negativo_marca_conversao_nao_interpretavel():
    gold = calcular_indicadores([linha_base(lucro_liquido=-100)])
    linha = gold.iloc[0]
    assert pd.isna(linha["conversao_caixa"])
    assert "lucro negativo" in linha["conversao_status"]


def test_pl_medio_negativo_marca_roe_nao_interpretavel():
    gold = calcular_indicadores([
        linha_base(patrimonio=-500, patrimonio_anterior=-300)
    ])
    linha = gold.iloc[0]
    assert pd.isna(linha["roe"])
    assert "PL médio negativo" in linha["roe_status"]


def grupo_convenio(linhas):
    return pd.DataFrame(linhas, columns=["CD_CONTA", "DS_CONTA", "VL_CONTA"])


def test_extrai_convenio_do_financiamento():
    grupo = grupo_convenio([
        ("6.01.01", "Fornecedores - convênio", 12300),
        ("6.03.05", "Fornecedores - convênio", -12300),
    ])
    assert extrair_fco_convenio(grupo) == -12300


def test_sem_convenio_retorna_zero():
    grupo = grupo_convenio([
        ("6.03.01", "Empréstimos obtidos", 5000),
    ])
    assert extrair_fco_convenio(grupo) == 0


def test_ignora_convenio_fora_do_financiamento():
    grupo = grupo_convenio([
        ("6.01.01", "Fornecedores - convênio", 12300),
    ])
    assert extrair_fco_convenio(grupo) == 0


def test_gold_tem_nove_linhas_uma_por_empresa_e_ano():
    caminho = Path("data/gold/comparative/indicadores_comparativo.csv")
    if not caminho.exists():
        pytest.skip("Gold ainda não gerada")
    gold = pd.read_csv(caminho, sep=";")
    assert len(gold) == 9
    assert gold["empresa"].nunique() == 3
    assert gold["ano"].nunique() == 3
    assert not gold.duplicated(subset=["empresa", "ano"]).any()
