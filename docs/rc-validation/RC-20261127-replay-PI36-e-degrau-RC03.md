# RC — equivalência do identificador e resposta ao degrau

## Replay integrado PI36 · 27/11/2026

Registro do operador: replay-20261127-150010-871416.csv, modo replay, ALPHA=0, 240 ciclos concluídos. A comparação independente usou os regressores observados em cada ciclo no FORTE. Para o RLS ARX de quatro parâmetros (lambda=1, theta inicial zero, P inicial=10000 I), a diferença absoluta máxima nos coeficientes foi 5,164646488253766e-12 e na previsão pré-atualização foi 2,8298927645664662e-09 em unidades internas. Coeficientes finais calculados com os regressores registrados: [0,9819847448995964; −0,05558789944060894; 0,00015686201663760348; 0,07338041477260482]. Polos 0,92167 e 0,06031, ganho estático 0,99910. Equivalência numérica avaliada em replay, com ganhos do controlador fixos.

## Comparação física independente · ensaio RC-03 de 14/11/2026

Fonte: degrau-preparo-20261114-120332-323-evidencias.zip, arquivos amostras.csv, resumo.json e rc03_degrau.py. São 71 leituras por fase (preparo, subida e retorno). O relógio é do PC. A solicitação de escrita é registrada antes da chamada OPC UA; a leitura é registrada após a resposta. Intervalo médio entre leituras durante a subida: 112,71 ms.

Ajuste por mínimos quadrados da resposta contínua y(t)=y0+K Δu [1−exp(−max(t−L,0)/τ)], nos 71 pontos da subida 1→2. A origem é a solicitação de escrita. O valor inicial de cada transição é a média medida no último segundo do patamar anterior. Resultados: K=1,00058, τ=1,23409 s, L=0,10693 s. Mantendo esses parâmetros e inicializando o retorno 2→1 com o patamar anterior, o RMSE da descida foi 0,01044, contra 0,06369 para K=1, τ=1 s e L=0. O ajuste da subida impondo L=0 fornece τ=1,37628 s (RMSE de ajuste 0,01719 contra 0,00723 com atraso livre), indicando sensibilidade da constante estimada à estrutura escolhida.

A 100 ms, o polo equivalente da dinâmica ajustada é exp(−0,1/1,23409)=0,92216; o nominal é exp(−0,1)=0,90484. O ganho estático próximo de 1 e a concordância com o polo dominante do replay são evidência na faixa ensaiada. A diferença de constante de tempo é cerca de 23,4%. O atraso efetivo inclui o percurso de medição/atuação; sua origem física não foi separada. A bancada não tem tolerância de aceitação estatística definida nestes ensaios.

## Continuação

Executar o ensaio físico PI36 integrado (240 ciclos, SP 1→2→1, ganhos 3/6/0, RLS observando, Tuning desabilitado) e conferir readback e retorno ao comando 1. Resultado físico desta etapa pendente.

