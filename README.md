## O problema de negócio

### Por que analisar?

Americanas S.A. e Lojas Renner S.A. atuam no varejo brasileiro, mas apresentam trajetórias financeiras distintas nos últimos anos. A hipótese deste projeto é que diferenças em rentabilidade, geração de caixa, endividamento e eficiência na gestão de estoques ajudam a explicar esse contraste.

Para testar essa hipótese, serão utilizadas as Demonstrações Financeiras Padronizadas (DFPs) consolidadas de 2023 a 2025, com a Lojas Renner como referência comparativa (benchmark).

### Pergunta de análise

Como evoluíram os indicadores financeiros da Americanas entre 2023 e 2025 em comparação com a Lojas Renner?

A análise será guiada por quatro dimensões:

- **Rentabilidade:** margem bruta, margem líquida, ROE e ROA
- **Geração de caixa:** fluxo de caixa operacional (FCO) e conversão de lucro em caixa
- **Endividamento:** dívida bruta, dívida líquida e alavancagem
- **Capital de giro:** giro de estoques e prazo médio de estocagem

Quais diferenças aparecem, principalmente, na geração de caixa e na gestão do capital de giro?

### Para que serve este projeto?

Construir um fluxo de dados reproduzível (Bronze → Silver → Gold) e indicadores rastreáveis até a fonte (CVM) para comparar o desempenho financeiro das duas empresas e comunicar os resultados em análises de BI.

Esta é uma análise descritiva baseada nas demonstrações financeiras. Fatores macroeconômicos, operacionais ou relações de causa e efeito exigiriam dados adicionais e estão fora do escopo deste projeto.

## O que os dados mostraram

### 1. Rentabilidade
A diferença mais estrutural está na margem bruta: a Renner opera em torno de 60% a 62% nos três anos, cerca do dobro da Americanas, que oscila entre 27% e 32%. Na margem líquida, a Renner evolui de forma estável, de 7,2% em 2023 para 9,2% em 2025, enquanto a Americanas alterna prejuízo (-15,2% em 2023 e -2,2% em 2025) com um lucro atípico em 2024 (57,7%), superior à própria margem bruta do ano, o que indica efeito não operacional ligado à reestruturação, e não desempenho de vendas. O ROE da Americanas em 2024 é sinalizado como não interpretável na camada Gold, pois o patrimônio líquido médio do período é negativo.
### 2. Geração de caixa
É nesta dimensão que o contraste é maior. A Renner gera fluxo de caixa operacional positivo nos três anos, entre R$ 2,5 bilhões e R$ 2,8 bilhões, convertendo em caixa cerca de duas vezes o lucro líquido de cada ano. A Americanas, ao contrário, queima caixa em 2023 (-R$ 245 milhões) e em 2024 (-R$ 3,55 bilhões), ano em que registra lucro líquido de R$ 8,28 bilhões, resultando em conversão de -0,43: o lucro contábil não se traduziu em caixa. Em 2025, o FCO da Americanas volta a ser positivo (R$ 561 milhões) mesmo com prejuízo no ano, um primeiro sinal de melhora operacional que ainda precisa de anos seguintes para ser confirmado. Nos anos de prejuízo, a conversão é sinalizada como não interpretável na camada Gold, pois o sinal do indicador se inverte.
### 3. Endividamento
Em 2023, a Americanas carregava dívida líquida de R$ 21,8 bilhões, equivalente a 1,46 vez a receita do ano. Após a reestruturação, esse saldo cai para R$ 653 milhões em 2024 e volta a R$ 1,1 bilhão em 2025, enquanto o caixa diminui ano a ano, de R$ 1,76 bilhão para R$ 879 milhões. A Renner apresenta o quadro oposto: dívida líquida negativa nos três anos, ou seja, posição de caixa líquido, com a dívida bruta caindo de R$ 1,93 bilhão em 2023 para R$ 380 milhões em 2025.
### 4. Capital de giro
Nesta dimensão, o resultado vai contra a hipótese inicial. A Americanas gira o estoque mais rápido que a Renner: prazo médio de 74 a 76 dias em 2024 e 2025, contra 114 a 119 dias da Renner, com giro de cerca de 4,8 a 5,0 vezes ao ano contra 3,1 a 3,2 vezes. O valor em estoque é semelhante nas duas empresas, em torno de R$ 1,8 bilhão a R$ 2,0 bilhões. Ou seja, estoque parado não aparece como explicação para o contraste entre elas neste período, diferença que pode refletir mix de produtos e modelos comerciais distintos, e não apenas eficiência de gestão.
### Conclusão: a hipótese se sustentou?
Parcialmente. Três das quatro dimensões ajudam a explicar o contraste: a Americanas opera com margem bruta cerca de metade da Renner, queimou caixa operacional em 2023 e 2024 mesmo registrando lucro contábil elevado em 2024, e chegou a 2023 com dívida líquida de 1,46 vez a receita, enquanto a Renner manteve caixa líquido e conversão de lucro em caixa em torno de duas vezes. Já o capital de giro não confirmou a hipótese: o estoque da Americanas gira mais rápido que o da Renner no período. Em 2025 surgem primeiros sinais de estabilização da Americanas, com FCO positivo, mas margem líquida ainda negativa e caixa em queda, quadro que só os próximos anos poderão confirmar como recuperação.