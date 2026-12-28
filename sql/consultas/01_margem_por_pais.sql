-- Pergunta: a margem do varejo brasileiro acompanha a dos EUA ao longo do tempo?
-- Tecnicas: JOIN fato x dimensao, GROUP BY, agregacao com AVG e COUNT

SELECT
    f.ano,
    d.pais,
    COUNT(*)              AS empresas,
    AVG(f.margem_bruta)   AS margem_bruta_media,
    AVG(f.margem_liquida) AS margem_liquida_media,
    AVG(f.prazo_estoque_dias) AS prazo_estoque_medio_dias
FROM fato_indicadores f
JOIN dim_empresa d ON d.empresa = f.empresa
GROUP BY f.ano, d.pais
ORDER BY f.ano, d.pais;
