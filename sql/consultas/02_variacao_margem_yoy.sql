-- Pergunta: qual empresa puxa a volatilidade da margem liquida brasileira?
-- Tecnicas: window function LAG com PARTITION BY, CTE, CASE

WITH serie AS (
    SELECT
        empresa,
        ano,
        margem_liquida,
        LAG(margem_liquida) OVER (
            PARTITION BY empresa ORDER BY ano
        ) AS margem_ano_anterior
    FROM fato_indicadores
)
SELECT
    empresa,
    ano,
    margem_liquida,
    margem_ano_anterior,
    margem_liquida - margem_ano_anterior AS variacao_proporcao,
    CASE
        WHEN margem_ano_anterior IS NULL THEN 'primeiro ano da serie'
        WHEN margem_liquida - margem_ano_anterior > 0.05 THEN 'salto positivo'
        WHEN margem_liquida - margem_ano_anterior < -0.05 THEN 'queda forte'
        ELSE 'estavel'
    END AS leitura
FROM serie
WHERE ano >= 2021
ORDER BY empresa, ano;
