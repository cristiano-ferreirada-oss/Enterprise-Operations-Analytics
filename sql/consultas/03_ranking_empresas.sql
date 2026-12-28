-- Pergunta: quem lidera em rentabilidade e quem gira estoque mais rapido, ano a ano?
-- Tecnicas: RANK com PARTITION BY ano, duas janelas na mesma consulta

SELECT
    ano,
    empresa,
    margem_liquida,
    RANK() OVER (PARTITION BY ano ORDER BY margem_liquida DESC) AS posicao_margem,
    prazo_estoque_dias,
    RANK() OVER (PARTITION BY ano ORDER BY prazo_estoque_dias ASC) AS posicao_giro
FROM fato_indicadores
WHERE ano >= 2023
ORDER BY ano, posicao_margem;
