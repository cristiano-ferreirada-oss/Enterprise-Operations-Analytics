-- Modelo analitico sobre a Gold (indicadores_geral.csv)
-- Grao da fato: uma linha por empresa x ano

CREATE TABLE dim_empresa (
    empresa TEXT PRIMARY KEY,
    pais    TEXT NOT NULL,
    moeda   TEXT NOT NULL
);

CREATE TABLE fato_indicadores (
    empresa                  TEXT NOT NULL REFERENCES dim_empresa(empresa),
    ano                      INTEGER NOT NULL,
    receita                  REAL,
    custo                    REAL,
    lucro_bruto              REAL,
    resultado_operacional    REAL,
    lucro_liquido            REAL,
    fco                      REAL,
    fco_ajustado_risco_sacado REAL,
    caixa                    REAL,
    estoque                  REAL,
    ativo_total              REAL,
    patrimonio               REAL,
    divida_bruta             REAL,
    divida_liquida           REAL,
    estoque_medio            REAL,
    patrimonio_medio         REAL,
    ativo_medio              REAL,
    margem_bruta             REAL,
    margem_liquida           REAL,
    divida_liquida_receita   REAL,
    giro_estoque             REAL,
    prazo_estoque_dias       REAL,
    roa                      REAL,
    conversao_caixa          REAL,
    conversao_status         TEXT,
    roe                      REAL,
    roe_status               TEXT,
    PRIMARY KEY (empresa, ano)
);
