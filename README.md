# Enterprise Operations Analytics

Pipeline de dados financeiros (Bronze, Silver e Gold) a partir das
DFPs da CVM, comparando Americanas, Magalu e Renner entre 2023 e 2025.

![Margens](reports/figuras/margens.png)

Relatório completo, com os cinco gráficos e a interpretação de cada
indicador: [reports/relatorio.md]

## O problema de negócio

### Por que analisar?

Americanas S.A., Lojas Renner S.A. e Magazine Luiza S.A. atuam no varejo brasileiro, mas apresentam trajetórias financeiras distintas nos últimos anos. A hipótese deste projeto é que diferenças em rentabilidade, geração de caixa, endividamento e eficiência na gestão de estoques ajudam a explicar esse contraste.

Para testar essa hipótese, serão utilizadas as Demonstrações Financeiras Padronizadas (DFPs) consolidadas de 2023 a 2025, com a Lojas Renner como referência comparativa (benchmark), a Americanas como caso de estresse financeiro e a Magazine Luiza como caso intermediário.

### Pergunta de análise

Como evoluíram os indicadores financeiros da Americanas e da Magazine Luiza entre 2023 e 2025 em comparação com a Lojas Renner?

A análise será guiada por quatro dimensões:

- **Rentabilidade:** margem bruta, margem líquida, ROE e ROA
- **Geração de caixa:** fluxo de caixa operacional (FCO) e conversão de lucro em caixa
- **Endividamento:** dívida bruta, dívida líquida e alavancagem
- **Capital de giro:** giro de estoques e prazo médio de estocagem

Quais diferenças aparecem, principalmente, na geração de caixa e na gestão do capital de giro?

### Para que serve este projeto?

Construir um fluxo de dados reproduzível (Bronze → Silver → Gold) e indicadores rastreáveis até a fonte (CVM) para comparar o desempenho financeiro das três empresas e comunicar os resultados em análises de BI.

Esta é uma análise descritiva baseada nas demonstrações financeiras. Fatores macroeconômicos, operacionais ou relações de causa e efeito exigiriam dados adicionais e estão fora do escopo deste projeto.

## O que os dados mostraram

### 1. Rentabilidade
A diferença mais estrutural está na margem bruta: a Renner opera em torno de 60% a 62% nos três anos, cerca do dobro da Americanas, que oscila entre 27% e 32%, e da Magazine Luiza, entre 28% e 31%. Na margem líquida, a Renner evolui de forma estável, de 7,2% em 2023 para 9,2% em 2025, enquanto a Americanas alterna prejuízo (-15,2% em 2023 e -2,2% em 2025) com um lucro atípico em 2024 (57,7%), superior à própria margem bruta do ano, associado ao resultado financeiro do ano, e não ao desempenho de vendas. A Magazine Luiza fica entre os dois extremos: prejuízo de 2,7% em 2023 e lucros finos em 2024 e 2025, de 1,2% e 0,5%. O ROE da Americanas em 2023 e 2024 é sinalizado como não interpretável na camada Gold, pois o patrimônio líquido médio é negativo nos dois anos, reflexo de um patrimônio já negativo em R$ 26,7 bilhões no fim de 2022. O ROA, que não depende do patrimônio, mostra o contraste em 2023: -7,7% na Americanas e -2,6% na Magazine Luiza, contra 4,7% na Renner, cujo ROE no ano foi de 9,7%. Em 2024 e 2025, o ROE da Magazine Luiza volta a ser positivo, mas baixo: 4,3% e 1,8%, contra 11,5% e 13,7% da Renner.
### 2. Geração de caixa
É nesta dimensão que o contraste é maior. A Renner gera fluxo de caixa operacional positivo nos três anos, entre R$ 2,5 bilhões e R$ 2,8 bilhões, convertendo em caixa cerca de duas vezes o lucro líquido de cada ano. A Americanas, ao contrário, queima caixa em 2023 (-R$ 245 milhões) e em 2024 (-R$ 3,55 bilhões), ano em que registra lucro líquido de R$ 8,28 bilhões, resultando em conversão de -0,43: o lucro contábil não se traduziu em caixa. Em 2025, o FCO da Americanas volta a ser positivo (R$ 561 milhões) mesmo com prejuízo no ano, um primeiro sinal de melhora operacional que ainda precisa de anos seguintes para ser confirmado. A Magazine Luiza gera caixa operacional positivo nos três anos, R$ 1,91 bilhão em 2023, R$ 3,50 bilhões em 2024 e R$ 2,25 bilhões em 2025, mas a conversão é alta e instável, 7,8 vezes em 2024 e 11,0 vezes em 2025, porque o denominador é pequeno: o lucro líquido é fino diante de depreciação e amortização de cerca de R$ 1,3 bilhão ao ano. Nos anos de prejuízo, a conversão é sinalizada como não interpretável na camada Gold, pois o sinal do indicador se inverte.

Uma nota metodológica: o FCO publicado da Magazine Luiza em 2024 e 2025 é de cerca de R$ 15,8 bilhões, valor não comparável ao das demais empresas. A companhia apresenta o fluxo bruto da operação de fornecedores-convênio (risco sacado), com a entrada na variação de fornecedores do fluxo operacional e a saída, de R$ 12,3 bilhões em 2024 e R$ 13,5 bilhões em 2025, no fluxo de financiamento. A camada Gold mantém o FCO publicado e calcula também o `fco_ajustado_risco_sacado`, que remove esse fluxo bruto; é sobre o ajustado que a conversão de caixa é calculada. Americanas e Renner não apresentam essa conta, então nelas o ajustado é igual ao publicado.
### 3. Endividamento
Em 2023, a Americanas carregava dívida líquida de R$ 21,8 bilhões, equivalente a 1,46 vez a receita do ano. Após a reestruturação, esse saldo cai para R$ 653 milhões em 2024 e volta a R$ 1,1 bilhão em 2025, enquanto o caixa diminui ano a ano, de R$ 1,76 bilhão para R$ 879 milhões. A Renner apresenta o quadro oposto: dívida líquida negativa nos três anos, ou seja, posição de caixa líquido, com a dívida bruta caindo de R$ 1,93 bilhão em 2023 para R$ 380 milhões em 2025. A Magazine Luiza fica no meio: dívida líquida de R$ 4,76 bilhões em 2023, 0,13 vez a receita, caindo para R$ 2,75 bilhões em 2024 e voltando a R$ 3,37 bilhões em 2025, 0,09 vez a receita, com o caixa também em queda, de R$ 2,59 bilhões para R$ 1,58 bilhão. É endividamento administrável diante da receita, mas sem a folga da Renner.
### 4. Capital de giro
Nesta dimensão, o resultado vai contra a hipótese inicial. A Americanas gira o estoque mais rápido que a Renner nos três anos: prazo médio de 99 dias em 2023, caindo para 74 a 76 dias em 2024 e 2025, contra 121 dias da Renner em 2023 e 114 a 119 dias nos anos seguintes. A Magazine Luiza fica entre as duas, com prazo de 105 dias em 2023, 104 em 2024 e 99 em 2025, e giro de 3,5 a 3,7 vezes. O valor em estoque é semelhante entre Americanas e Renner, em torno de R$ 1,8 bilhão a R$ 2,0 bilhões, mas muito maior na Magazine Luiza, entre R$ 7,2 bilhões e R$ 7,6 bilhões, compatível com uma receita mais que o dobro da das outras duas. Ou seja, estoque parado não aparece como explicação para o contraste entre elas neste período, diferença que pode refletir mix de produtos e modelos comerciais distintos, e não apenas eficiência de gestão.
### Conclusão: a hipótese se sustentou?
Parcialmente. Três das quatro dimensões ajudam a explicar o contraste: Americanas e Magazine Luiza operam com margem bruta cerca de metade da Renner, a Americanas queimou caixa operacional em 2023 e 2024 mesmo registrando lucro contábil elevado em 2024 e chegou a 2023 com dívida líquida de 1,46 vez a receita, enquanto a Renner manteve caixa líquido e conversão de lucro em caixa em torno de duas vezes. A Magazine Luiza confirma o papel de caso intermediário: gera caixa operacional positivo nos três anos e tem dívida líquida baixa em relação à receita, mas o lucro é fino, com margem líquida entre -2,7% e 1,2% e ROE de no máximo 4,3%. Já o capital de giro não confirmou a hipótese: o estoque da Americanas gira mais rápido que o da Renner no período, com a Magazine Luiza entre as duas. Em 2025 surgem primeiros sinais de estabilização da Americanas, com FCO positivo, mas margem líquida ainda negativa e caixa em queda, quadro que só os próximos anos poderão confirmar como recuperação.

## Arquitetura

O pipeline segue a arquitetura medalhão, com três scripts em Python e pandas, um por camada:

```text
data/raw/cvm/{ano}/*_con_*.csv        demonstrativos consolidados da CVM, 2023 a 2025
  -> ingestion/load_bronze.py
data/bronze/{empresa}/                recorte por empresa, sem transformar valores
  -> transformations/bronze_to_silver.py
data/silver/{empresa}/{empresa}_silver.csv
  -> transformations/silver_to_gold.py
data/gold/comparative/indicadores_comparativo.csv
```

- **Bronze**: lê os arquivos consolidados da CVM em `latin1`, filtra as linhas de Americanas, Renner e Magazine Luiza pela coluna `DENOM_CIA` e grava cada empresa na sua pasta em `utf-8`, mantendo o nome original do arquivo. Nenhum valor é alterado nesta camada.
- **Silver**: empilha todos os demonstrativos e anos da empresa em um único arquivo, mantém 15 colunas da CVM relevantes para rastreabilidade e filtros e acrescenta a coluna `arquivo`, com o arquivo de origem de cada linha, totalizando 16 colunas. Também converte `VL_CONTA` para numérico e descarta linhas sem valor. O código da conta, `CD_CONTA`, é mantido como texto para preservar códigos como `1.01.01`.
- **Gold**: aplica as regras de negócio. Filtra demonstrativos consolidados e o exercício atual (`ORDEM_EXERC` igual a ÚLTIMO), mantém a versão mais recente de cada conta em caso de reapresentação, normaliza valores reportados em mil reais multiplicando por 1000 e traduz 12 códigos de conta da CVM para nomes legíveis por meio de um dicionário de mapeamento, cobrindo DRE, balanço patrimonial e fluxo de caixa operacional. A conta de fornecedores-convênio do fluxo de financiamento, quando existe, é localizada pelo nome da conta, pois o código varia entre empresas, e gera o `fco_ajustado_risco_sacado`. Para as médias de 2023, o saldo final de 2022 é aproveitado da própria DFP de 2023, onde ele aparece como exercício anterior (`ORDEM_EXERC` igual a PENÚLTIMO), sem precisar baixar a DFP de 2022.

Os indicadores da Gold são margem bruta, margem líquida, FCO publicado e ajustado, conversão de lucro em caixa, dívida bruta, dívida líquida, dívida líquida sobre receita, giro e prazo de estoque, ROA e ROE. Estoque, ativo e patrimônio entram como média entre o ano atual e o anterior. Dois indicadores têm coluna de status própria: a conversão de caixa (`conversao_status`), sinalizada como não interpretável quando o lucro é negativo, e o ROE (`roe_status`), sinalizado quando o patrimônio médio é negativo ou não há saldo anterior. Nesses casos o valor fica vazio e o status registra o motivo, em vez de publicar um número enganoso. Os demais indicadores não têm coluna de status.

## Como rodar

Pré-requisito: Python 3.11 ou superior.

Os dados não estão versionados neste repositório. Eles vêm do portal de dados abertos da CVM, conjunto de Demonstrações Financeiras Padronizadas (DFP) de companhias abertas. Baixe os arquivos `dfp_cia_aberta_2023.zip`, `dfp_cia_aberta_2024.zip` e `dfp_cia_aberta_2025.zip` em https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/DFP/DADOS/ e extraia cada um na pasta do seu ano:

```text
data/raw/cvm/2023/dfp_cia_aberta_*_2023.csv
data/raw/cvm/2024/dfp_cia_aberta_*_2024.csv
data/raw/cvm/2025/dfp_cia_aberta_*_2025.csv
```

Depois, na raiz do projeto:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe ingestion\load_bronze.py
.\.venv\Scripts\python.exe transformations\bronze_to_silver.py
.\.venv\Scripts\python.exe transformations\silver_to_gold.py
.\.venv\Scripts\python.exe visualizations\graficos.py
.\.venv\Scripts\python.exe -m pytest -q
```

Os gráficos são gerados em `reports/figuras` e a interpretação está em
[reports/relatorio.md](reports/relatorio.md).