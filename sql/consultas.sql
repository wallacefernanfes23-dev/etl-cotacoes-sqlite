-- Última cotação coletada de cada par de moedas
SELECT par, nome, compra, venda, variacao_percentual, coletado_em
FROM cotacoes
WHERE id IN (
    SELECT MAX(id)
    FROM cotacoes
    GROUP BY par
)
ORDER BY par;

-- Quantidade de coletas e preço médio de compra por moeda
SELECT
    par,
    COUNT(*) AS total_coletas,
    ROUND(AVG(compra), 4) AS compra_media,
    ROUND(MIN(compra), 4) AS menor_compra,
    ROUND(MAX(compra), 4) AS maior_compra
FROM cotacoes
GROUP BY par
ORDER BY par;

-- Histórico de um par específico, do mais recente para o mais antigo
SELECT coletado_em, compra, venda, maxima, minima, variacao_percentual
FROM cotacoes
WHERE par = 'USDBRL'
ORDER BY coletado_em DESC
LIMIT 20;
