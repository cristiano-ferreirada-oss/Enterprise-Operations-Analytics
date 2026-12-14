# Enterprise Operations Analytics

## O problema de negócio
Como duas grandes varejistas brasileiras se recuperaram, geraram caixa e controlaram estoque após um período de estresse financeiro e de mudança no consumo?

Este projeto compara a operação da **Americanas** e da **Lojas Renner** para entender o que realmente sustenta o resultado: lucro, geração de caixa ou gestão de estoque.

## Dados
- **Empresas:** Americanas S.A. e Lojas Renner S.A.
- **Fonte:** DFPs consolidadas, 2023 a 2025
- **Período:** 2023, 2024 e 2025

## Temas analisados
- **Rentabilidade:** margem bruta, margem operacional, ROE e ROA
- **Caixa:** geração de caixa operacional, capex e endividamento
- **Estoque:** giro de estoque, dias de estoque e impacto no capital de giro

## Para quem é este projeto
- **Recrutadores em Santo André e no Brasil:** mostra domínio de análise de DFP, SQL, Python e Power BI aplicado a empresas reais
- **Recruiters in Canada:** shows ability to analyze consolidated financial statements, compare operations, and communicate findings clearly in English

## Estrutura
- `data/raw/cvm/2023/`, `2024/`, `2025/` - DFPs originais da CVM
- `data/bronze/` - filtrado por empresa, Americanas e Renner
- `data/silver/` - dados limpos e tipados
- `data/gold/` - indicadores prontos para o BI
- `power_bi/comparative/` - dashboard comparativo