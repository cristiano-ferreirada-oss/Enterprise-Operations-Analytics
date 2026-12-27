# Análise comparativa de varejo: Brasil e EUA (2017 a 2025)

Seis empresas, três brasileiras (Americanas, Magalu e Renner) e três
americanas (Macy's, Target e Walmart), 54 observações empresa-ano.
Dados brasileiros das DFPs consolidadas da CVM; dados americanos do
SEC EDGAR (company facts, formulários 10-K). Pipeline Bronze, Silver
e Gold nos dois lados, com os mesmos indicadores calculados na Gold
geral. Nos gráficos, linha cheia é Brasil e tracejada é EUA.

## Crescimento de receita

![Receita indexada](figuras/crescimento_receita.png)

Receita indexada em 2017 = 100, em moeda local nominal. A Magalu
triplicou no período, índice próximo de 325, e a Renner dobrou,
perto de 213. Target e Walmart cresceram cerca de 43% em oito anos.
A Macy's encolheu para 87, varejo de departamento perdendo espaço.
A Americanas chegou a 150 em 2022 e caiu para 88 em 2023, a quebra
pós-fraude contábil, recuperando só parcialmente depois.

Cuidado de leitura: é valor nominal em moeda local, sem descontar
inflação. Parte da vantagem brasileira é inflação acumulada maior
no período, não apenas crescimento real de volume.

## Margens

![Margens](figuras/margens.png)

A margem bruta separa modelo de negócio, não país. Renner opera
perto de 60% o período inteiro e a Macy's perto de 38%, vestuário
com marca própria. As outras quatro ficam entre 24% e 30%, varejo
generalista, com a Walmart na ponta de baixo, cerca de 24%, coerente
com estratégia de preço.

Na margem líquida aparecem os eventos. A Macy's marca -23% em 2020,
pandemia fechando loja física. A Americanas marca -51% em 2022, o
ano do reconhecimento do rombo, e +58% em 2024, que não é operação:
o resultado financeiro de 2024 foi positivo em R$ 12,3 bilhões,
impulsionado pelo haircut de R$ 12,2 bilhões na novação da dívida
com credores financeiros no plano de recuperação judicial
(Americanas, DFP 2024, nota 1 e relatório da administração).
Em 2025, Target (3,5%), Walmart (3,1%) e Macy's (2,9%) têm margem
líquida acima de Magalu (0,5%) e Americanas (-2,2%); a Renner lidera
com 9,2%.

## Rentabilidade

![Rentabilidade](figuras/rentabilidade.png)

Em 2025, Target e Walmart têm ROE de 24% e 23%, bem acima da
Renner (13,7%) e da Macy's (13,6%), com Magalu em 1,8% e Americanas
em -5,6%. O ROE americano alto combina margem líquida modesta com
giro e alavancagem, não margem excepcional. O ROE da Americanas não
é interpretável em 2023 e 2024 porque o patrimônio líquido médio era
negativo; o ROA de 37,2% em 2024 tem a mesma origem do pico de
margem: reestruturação, não operação.

## Estoque

![Prazo de estoque](figuras/prazo_estoque.png)

O segmento explica quase tudo. Walmart gira em cerca de 40 dias e
Target em 60, linhas estáveis o período inteiro. Renner e Macy's
ficam entre 114 e 120 dias, compatível com coleções de moda.
A Magalu piorou de 78 dias em 2017 para pico de 115 em 2022,
voltando a cerca de 99 em 2025. A Americanas caiu de 115 para 76
dias, mas é encolhimento forçado da operação, não ganho de
eficiência comparável ao da Walmart.

## Endividamento

![Endividamento](figuras/endividamento.png)

Em 2025, a dívida líquida sobre receita fica entre 0,05 e 0,11 nas
americanas e na Americanas pós-reestruturação (0,09), com Magalu em
0,09 e Renner negativa em -0,04, caixa acima da dívida bruta.
O histórico é que conta: em 2023 a Americanas devia 1,46 vez a
receita anual, antes do haircut reduzir para 0,05 em 2024.

## Conversão de caixa

![Conversão de caixa](figuras/conversao_caixa.png)

Nota metodológica sobre a Magalu: o FCO publicado em 2024 e 2025 é
de cerca de R$ 15,8 bilhões, não comparável ao das demais. A
companhia apresenta o fluxo bruto da operação de
fornecedores-convênio (risco sacado), com a entrada na variação de
fornecedores do fluxo operacional e a saída, de R$ 12,3 bilhões em
2024 e R$ 13,5 bilhões em 2025, no fluxo de financiamento. A Gold
mantém o FCO publicado e calcula o fco_ajustado_risco_sacado somando
o pagamento registrado no financiamento, que tem sinal negativo, o
que equivale a subtrair o valor absoluto da saída. É sobre esse
indicador que a conversão é calculada. Americanas e Renner não
apresentam essa conta, então nelas o ajustado é igual ao publicado.

Esse indicador não reproduz o FCO ajustado divulgado pela própria
Magazine Luiza (Formulário de Referência 2025, p. 71), cuja medida
gerencial ajusta também recebíveis de cartão de crédito. Em 2024 a
companhia informa FCO ajustado de R$ 3,05 bilhões, contra
R$ 3,50 bilhões do fco_ajustado_risco_sacado do projeto. Os dois
valores não devem ser comparados diretamente.

Anos com lucro negativo são marcados como não interpretáveis e não
aparecem no gráfico. Em 2025 as americanas convertem entre 1,8 e
2,2 vezes o lucro em caixa operacional, faixa parecida com a da
Renner (1,9). Os valores extremos da Magalu, como 76,8 em 2025,
dizem menos sobre geração de caixa e mais sobre o denominador:
lucro líquido quase zero. A Americanas em 2024 converte -0,43,
lucro contábil da reestruturação com caixa operacional negativo,
assinatura clássica de ganho não caixa.

## Limitações

- Receita indexada em moeda local nominal, sem ajuste de inflação
  nem câmbio: compara trajetória, não tamanho nem crescimento real.
- Ano fiscal americano termina em janeiro ou fevereiro para Walmart
  e Target; o ano do gráfico é o ano fiscal encerrado no início do
  ano seguinte.
- Indicadores de balanço usam saldos médios quando há ano anterior.
- ROE e conversão são suprimidos quando o denominador perde sentido
  econômico, em vez de exibidos como número.
- Dívida líquida usa caixa e equivalentes; aplicações financeiras de
  liquidez imediata fora dessa conta podem subestimar o caixa.

## Fontes

- AMERICANAS S.A. Demonstrações contábeis em 31 de dezembro de 2024.
  Nota explicativa 1 e relatório da administração: haircut de
  R$ 12,2 bilhões na novação da dívida com credores financeiros.
- MAGAZINE LUIZA S.A. Formulário de Referência 2025, p. 71: fluxo de
  caixa operacional ajustado divulgado pela companhia.
  https://ri.magazineluiza.com.br/Download.aspx?Arquivo=m6saC1ijyCZ5quEsvdxkwQ%3D%3D#page=71
- COMISSÃO DE VALORES MOBILIÁRIOS. Demonstrações Financeiras
  Padronizadas (DFP) de companhias abertas, 2017 a 2025.
  https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/DFP/DADOS/
- U.S. SECURITIES AND EXCHANGE COMMISSION. EDGAR company facts API,
  formulários 10-K de Macy's, Target e Walmart.
  https://www.sec.gov/edgar/sec-api-documentation
