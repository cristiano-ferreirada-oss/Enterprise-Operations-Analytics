# Enterprise Operations Analytics

Pipeline de dados financeiros (Bronze, Silver e Gold) comparando seis
varejistas entre 2017 e 2025: Americanas, Magalu e Renner no Brasil,
a partir das DFPs da CVM, e Macy's, Target e Walmart nos EUA, a partir
do SEC EDGAR. São 54 observações empresa-ano com os mesmos indicadores
calculados dos dois lados.

![Receita indexada](reports/figuras/crescimento_receita.png)

Relatório completo, com os seis gráficos e a interpretação de cada
indicador: [reports/relatorio.md](reports/relatorio.md)

## O problema de negócio

### Por que analisar?

Americanas, Renner e Magazine Luiza atuam no varejo brasileiro, mas
apresentam trajetórias financeiras distintas. A hipótese inicial deste
projeto é que diferenças em rentabilidade, geração de caixa,
endividamento e eficiência na gestão de estoques ajudam a explicar
esse contraste, com a Renner como benchmark, a Americanas como caso
de estresse financeiro e a Magalu como caso intermediário.

A segunda etapa testa se esses padrões são brasileiros ou do varejo
em geral, adicionando três americanas de perfis comparáveis: Macy's
(vestuário e departamento, como a Renner), Target e Walmart (varejo
generalista, como Magalu e Americanas), com histórico desde 2017 para
enxergar ciclo, pandemia e a quebra da Americanas em contexto.

### Pergunta de análise

Como evoluíram os indicadores financeiros das seis empresas entre
2017 e 2025, e o que é efeito de país, de segmento e de empresa?

- **Crescimento:** receita indexada em 2017 = 100, em moeda local
- **Rentabilidade:** margem bruta, margem líquida, ROE e ROA
- **Geração de caixa:** fluxo de caixa operacional e conversão de
  lucro em caixa
- **Endividamento:** dívida líquida e dívida líquida sobre receita
- **Capital de giro:** giro de estoques e prazo médio de estocagem

Esta é uma análise descritiva baseada nas demonstrações financeiras.
Fatores macroeconômicos, operacionais ou relações de causa e efeito
exigiriam dados adicionais e estão fora do escopo.

## O que os dados mostraram

### 1. Crescimento

Em moeda local nominal, a Magalu triplicou a receita entre 2017 e
2025 (índice perto de 325) e a Renner dobrou (213), enquanto Target
e Walmart cresceram cerca de 43%. A Macy's encolheu para 87. A
Americanas chegou a 150 em 2022 e caiu para 88 em 2023, a quebra
pós-fraude. Parte da vantagem brasileira é inflação acumulada maior,
não só crescimento real.

### 2. Rentabilidade

A margem bruta separa modelo de negócio, não país: Renner perto de
60% e Macy's perto de 38%, vestuário com marca própria, contra 24% a
30% das generalistas. Na margem líquida aparecem os eventos: Macy's
a -23% em 2020 (pandemia), Americanas a -51% em 2022 (reconhecimento
do rombo) e +58% em 2024, lucro do haircut de R$ 12,2 bilhões na
recuperação judicial, não das vendas. Em 2025 o ROE de Target e
Walmart, 24% e 23%, supera o da Renner (13,7%) com margem líquida
modesta, combinação de giro e alavancagem. O ROE da Americanas em
2023 e 2024 é sinalizado como não interpretável, patrimônio médio
negativo.

### 3. Geração de caixa

Renner e as três americanas convertem entre 1,8 e 2,2 vezes o lucro
em caixa operacional em 2025. A Americanas queimou caixa em 2023 e
2024, com conversão de -0,43 no ano do lucro contábil da
reestruturação: o lucro não virou caixa. A Magalu gera caixa
positivo, mas a conversão é alta e instável, 11,0 em 2025, porque
o lucro líquido é quase zero diante da depreciação.

Nota metodológica: o FCO publicado da Magalu em 2024 e 2025 é de
cerca de R$ 15,8 bilhões, não comparável ao das demais, por
apresentar o fluxo bruto de fornecedores-convênio (risco sacado),
com a saída de R$ 12,3 bilhões e R$ 13,5 bilhões no fluxo de
financiamento. A Gold mantém o FCO publicado e calcula o
`fco_ajustado_risco_sacado`, que remove esse fluxo bruto; é sobre o
ajustado que a conversão é calculada.

Esse ajuste não reproduz o FCO ajustado divulgado pela própria Magazine Luiza (Formulário de Referência 2025, p. 71), cuja medida gerencial ajusta também recebíveis de cartão de crédito: em 2024 a companhia informa R$ 3,05 bilhões, contra R$ 3,50 bilhões do fco_ajustado_risco_sacado do projeto, e os dois valores não devem ser comparados diretamente.

### 4. Endividamento

Em 2023 a Americanas devia 1,46 vez a receita anual; após a
reestruturação cai para 0,09 em 2025, mesma faixa de Magalu (0,09),
Macy's (0,05), Target (0,11) e Walmart (0,05). A Renner é a única
com dívida líquida negativa, -0,04: caixa acima da dívida bruta.

### 5. Capital de giro

O segmento explica quase tudo: Walmart gira o estoque em cerca de
40 dias e Target em 60, estáveis o período inteiro, enquanto Renner
e Macy's ficam entre 114 e 120 dias, coleções de moda. A Magalu
piorou de 78 dias em 2017 para pico de 115 em 2022. A Americanas
caiu para 76 dias por encolhimento forçado, não por eficiência.

### Conclusão: a hipótese se sustentou?

Parcialmente, e a comparação internacional refina a leitura. Margem
bruta e prazo de estoque são características de segmento, vestuário
contra generalista, nos dois países. O que distingue as empresas é
conversão de caixa e endividamento: a Americanas combinou dívida
alta com queima de caixa antes e durante a crise, enquanto Renner,
Target e Walmart mantêm conversão consistente. A Magalu confirma o
papel intermediário: cresce mais que todas, gera caixa, mas com
lucro fino, margem líquida de 0,5% e ROE de 1,8% em 2025.

## Arquitetura

Arquitetura medalhão dos dois lados, convergindo numa Gold geral:

```text
BRASIL
data/raw/cvm/{ano}/*_con_*.csv        DFPs consolidadas da CVM, 2017 a 2025
  -> ingestion/load_bronze.py
data/bronze/{empresa}/                recorte por empresa, sem transformar
  -> transformations/bronze_to_silver.py
data/silver/{empresa}/{empresa}_silver.csv
  -> transformations/silver_to_gold.py
data/gold/comparative/indicadores_comparativo.csv

EUA
  -> ingestion/download_edgar.py      SEC EDGAR company facts (10-K)
data/bronze/edgar/{empresa}.json
  -> transformations/edgar_to_gold.py
data/gold/comparative/indicadores_eua.csv

  -> transformations/consolidar_gold.py
data/gold/comparative/indicadores_geral.csv   6 empresas, 54 linhas
```

Os indicadores da Gold geral são calculados em
`transformations/consolidar_gold.py`: margem bruta e líquida,
dívida líquida sobre receita, giro e prazo de estoque, ROA, ROE e
conversão de caixa. A conversão usa o FCO ajustado de risco sacado
dos dois lados, para o Brasil e os EUA ficarem comparáveis.

## Como reproduzir

### Pré-requisito: DFPs da CVM (entrada manual)

Os dados brasileiros não são baixados por script. Baixe os ZIPs anuais
das DFPs no Portal de Dados Abertos da CVM
(https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp), um por ano, de
2017 a 2025:

https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/DFP/DADOS/dfp_cia_aberta_{ano}.zip

Extraia cada ZIP em `data/raw/cvm/{ano}/`, mantendo os nomes originais
(ex.: `dfp_cia_aberta_BPA_con_2017.csv`). A pasta `data/raw/` é ignorada
pelo Git. O `ingestion/load_bronze.py` lê apenas os arquivos consolidados
`*_con_*.csv` de cada ano e filtra as empresas pelo código CVM; os
arquivos individuais (`*_ind_*`) podem ficar na pasta, são ignorados.
Sem essa etapa, o primeiro comando abaixo não encontra entrada num
clone limpo. Os dados dos EUA, em contraste, são baixados pelo
`ingestion/download_edgar.py`.

```powershell
python ingestion/load_bronze.py
python transformations/bronze_to_silver.py
python transformations/silver_to_gold.py
python ingestion/download_edgar.py
python transformations/edgar_to_gold.py
python transformations/consolidar_gold.py
python visualizations/graficos.py
```

﻿## Camada SQL analítica

Sobre a Gold consolidada há um modelo relacional em SQLite (sem
instalação extra, vem com o Python), pensado como a base que alimenta
o BI: `dim_empresa` (empresa, país, moeda) e `fato_indicadores`, com
grão de uma linha por empresa x ano travado por chave primária. O
schema está em `sql/schema.sql` e a carga, idempotente, em
`sql/carregar_gold.py`:

```powershell
python sql/carregar_gold.py
python sql/executar.py sql/consultas/01_margem_por_pais.sql
## Testes

```powershell
python -m pytest -q
```

A suíte tem 23 testes cobrindo a Silver, a Gold comparativa e a
Gold geral, todos sintéticos, sem depender dos CSVs gerados em data/:
roda verde num clone limpo. Depois de gerar a Gold, valide também o
arquivo real (54 linhas, grade empresa x ano completa, campos
essenciais preenchidos) com:

```powershell
python -m pytest -m gold_real
```

Esses 3 testes ficam fora da suíte padrão pelo marker `gold_real`
(ver `pytest.ini`).

## Limitações

- A comparação Brasil x EUA mistura regimes contábeis diferentes
  (IFRS e US GAAP) e moedas diferentes; os indicadores são razões,
  o que reduz, mas não elimina, essa diferença.

- Conversão de caixa fica instável quando o lucro líquido é perto
  de zero, como na Magalu em 2025.

- Os dados da CVM são as DFPs consolidadas como publicadas; não há
  reapresentação retroativa além da que a própria CVM entrega.
