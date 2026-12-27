# Analise comparativa: Americanas, Magalu e Renner (2023 a 2025)

Indicadores calculados a partir das DFPs consolidadas (CVM), pipeline
Bronze, Silver e Gold. Valores de 2025 conforme a DFP mais recente
disponivel na base.

## Margens

![Margens](figuras/margens.png)

A Renner opera em outro patamar de margem bruta, entre 60,2% e 61,7%,
contra cerca de 30% de Magalu e Americanas, reflexo do modelo de moda
com marca propria contra o varejo generalista. Na margem liquida, a
Renner tambem lidera de forma consistente, de 7,2% a 9,2%. Enquanto a
Americanas alterna prejuizo (-15,2% em 2023 e -2,2% em 2025) com um
lucro atipico em 2024 (57,7%). Superior a propria margem bruta do ano.
Esse lucro não veio das vendas: o resultado financeiro de 2024 foi positivo em R$ 12,3 bilhões, impulsionado pelo haircut de R$ 12,2 bilhões na novação da dívida com credores financeiros no âmbito do plano de recuperação judicial (Americanas, DFP 2024, nota 1 e relatório da administração).

## Rentabilidade

![Rentabilidade](figuras/rentabilidade.png)

O ROE da Renner sobe de 9,7% para 13,7% no periodo. O da Magalu se
recupera de -9,7% em 2023 para 1,8% em 2025, ainda baixo. O ROE da
Americanas nao e interpretavel em 2023 e 2024 porque o patrimonio
liquido medio era negativo; em 2025, ja com PL recomposto, marca
-5,6%. O ROA de 37,2% da Americanas em 2024 tem a mesma origem do
pico de margem: reestruturacao, nao operacao.

## Estoque

![Prazo de estoque](figuras/prazo_estoque.png)

A Renner tem o maior prazo medio de estoque, de 121 para 114 dias,
compatível com colecoes de moda. A Magalu melhora de 105 para 99 dias.
A Americanas reduz de 99 para 76 dias, movimento esperado numa empresa
encolhendo a operacao e girando o estoque existente.

## Endividamento

![Endividamento](figuras/endividamento.png)

Em 2023, a divida liquida da Americanas equivalia a 1,46 vez a receita
anual. Apos a reestruturacao, cai para 0,05 em 2024 e 0,09 em 2025.
A Magalu fica entre 0,07 e 0,13. A Renner tem divida liquida negativa
nos tres anos, entre -0,07 e -0,04: o caixa supera a divida bruta.

## Conversao de caixa

![Conversao de caixa](figuras/conversao_caixa.png)

Uma nota metodológica: o FCO publicado da Magazine Luiza em 2024 e 2025 é de cerca de R$ 15,8 bilhões, valor não diretamente comparável ao das demais empresas. A companhia apresenta o fluxo bruto da operação de fornecedores-convênio (risco sacado), com a entrada na variação de fornecedores do fluxo operacional e a saída, de R$ 12,3 bilhões em 2024 e R$ 13,5 bilhões em 2025, no fluxo de financiamento. Para reduzir essa distorção específica e melhorar a comparabilidade, a camada Gold mantém o FCO publicado e calcula o fco_ajustado_risco_sacado. Como no arquivo da CVM o pagamento registrado no financiamento tem sinal negativo, o cálculo é o FCO publicado somado a esse pagamento, o que equivale a subtrair o valor absoluto da saída. É sobre esse indicador que a conversão de caixa é calculada. Americanas e Renner não apresentam essa conta, então nelas o valor ajustado é igual ao publicado.

Esse indicador não reproduz o FCO ajustado divulgado pela própria Magazine Luiza (Magazine Luiza, Formulário de Referência 2025, p. 71). Na medida gerencial da companhia, o ajuste considera tanto fornecedores-convênio quanto recebíveis de cartão de crédito. Este projeto opta por ajustar somente o fluxo de fornecedores-convênio, a partir das contas da DFP. A diferença aparece nos números: em 2024, a Magalu informa FCO ajustado de R$ 3,05 bilhões, enquanto o fco_ajustado_risco_sacado do projeto resulta em R$ 3,50 bilhões. Por isso, os dois valores não devem ser comparados diretamente.

Anos com lucro negativo sao marcados como nao interpretaveis e nao
aparecem no grafico. A Renner converte entre 1,9 e 2,7 vezes o lucro
em caixa operacional. Os valores da Magalu, 7,8 e 11,0, dizem menos
sobre geracao de caixa e mais sobre o denominador: o lucro liquido e
muito pequeno, 1,2% e 0,5% de margem. A Americanas em 2024 converte
-0,43: lucro contabil positivo da reestruturacao com caixa operacional
negativo, a assinatura classica de ganho nao caixa.

## Limitacoes

- Tres anos e tres empresas: leitura de tendencia, nao de ciclo.
- Indicadores de balanco usam saldos medios quando ha ano anterior.
- ROE e conversao sao suprimidos quando o denominador perde sentido
  economico, em vez de exibidos como numero.

## Fontes

- AMERICANAS S.A. Demonstrações contábeis individuais e consolidadas
  em 31 de dezembro de 2024. Nota explicativa 1, Contexto Operacional,
  e relatório da administração, seção Resultado Financeiro: haircut de
  R$ 12,2 bilhões na novação da dívida com credores financeiros.
- MAGAZINE LUIZA S.A. Formulário de Referência 2025, p. 71: definição
  e valor do fluxo de caixa operacional ajustado divulgado pela companhia.
  https://ri.magazineluiza.com.br/Download.aspx?Arquivo=m6saC1ijyCZ5quEsvdxkwQ%3D%3D#page=71
- COMISSÃO DE VALORES MOBILIÁRIOS. Demonstrações Financeiras
  Padronizadas (DFP) de companhias abertas, 2023 a 2025.
  https://dados.cvm.gov.br/dados/CIA_ABERTA/DOC/DFP/DADOS/
