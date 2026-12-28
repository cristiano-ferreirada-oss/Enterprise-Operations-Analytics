-- Pergunta: em quantos registros os indicadores nao sao diretamente comparaveis?
-- Tecnicas: UNION ALL, GROUP BY sobre campos de status, contagem de nulos

SELECT 'conversao_status' AS campo, conversao_status AS valor, COUNT(*) AS registros
FROM fato_indicadores
GROUP BY conversao_status

UNION ALL

SELECT 'roe_status', roe_status, COUNT(*)
FROM fato_indicadores
GROUP BY roe_status

UNION ALL

SELECT 'margem_liquida_nula', CAST(COUNT(*) AS TEXT), COUNT(*)
FROM fato_indicadores
WHERE margem_liquida IS NULL

ORDER BY campo, registros DESC;
