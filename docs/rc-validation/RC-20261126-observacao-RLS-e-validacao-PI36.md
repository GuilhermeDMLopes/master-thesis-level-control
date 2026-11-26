# Bancada RC — observação no FORTE e previsão offline do PI36

## Observação física em 26/11/2026

O gateway Python V3 leu ADC_R e ACAO_CONTROLE no PLC, publicou RCFrame e recebeu RCCommand do FORTE. A rede IEC 61499 foi iniciada por START.COLD → CommandWrite.INIT → (INITO) SampleRead.INIT. A leitura do PLC foi passiva. O PI usou ganhos 3/6/0 e o bloco Tuning permaneceu com ENABLE_UPDATE=FALSE.

- CSV rc-observar-transporte-20261126-123551-121584.csv, SHA-256 5c9dd15194f0b3b6b73dc987766fd020a997ec2d27b65a495febba7113ad73cd.
- Gateway gateway_quadros_v3.py, SHA-256 47ed084ec5749f803574c31b8cca205bff4e0a4912a5345f3e3612ad7ffe785d.
- 355 quadros consecutivos e 355 respostas. No monitor final, Identifier confirmou 353 atualizações após duas amostras de histórico, ESTIMATION_VALID=TRUE e ERR=0.
- Zero respostas fora do prazo nos 354 ciclos avaliados após a inicialização. Nos 353 intervalos entre publicações avaliados, média 100,020 ms, mínimo 81,285 ms, máximo 125,117 ms. O intervalo que termina no quadro 43 ultrapassou a faixa histórica de 75–125 ms. Os tempos foram medidos no PC.
- Comando observado no PLC igual a zero nas 355 leituras. ADC_R entre 0,000610 e 0,007935. A ação calculada atingiu 10 localmente. A execução confirma o transporte e a execução do identificador. A entrada constante limita a identificação da dinâmica de atuação.

## Teste offline com entrada variável — dados de 21/11/2026

Fonte: pi36-ts100-faixa10-20261121-103123-717-evidencias.zip. SHA-256 do ZIP: f7d1c0712f572af61a906cb5c5bb0a2c8ac3bd77450d6d91f9fdc3cbc3ca36ee. SHA-256 de amostras.csv: b87fabf5fe24e0a2c9c7ad5c5e5b118ed8e9d506f76dbe119b4c204af71d5909.

O PI físico de ganhos fixos executou 240 ciclos, Ts nominal 0,1 s, SP 1 → 2 → 1. O pico de ADC_R foi 2,242805 e o maior comando solicitado foi 4,898114. O executor leu o PLC antes de calcular e escrever o comando seguinte. Em 239 pares, a maior diferença absoluta entre acao_lida[k] e acao_solicitada[k−1] foi 2,03e−7.

Modelo ARX de quatro coeficientes em unidades RC, com y e u centrados no ponto nominal 1, sem o filtro da interface. RLS com fator de esquecimento 1, P inicial 10000 I e coeficientes iniciais zero. Usamos as amostras 1–140 para a subida, incluindo duas de histórico e 138 atualizações. Congelamos os coeficientes antes da descida (141–240). Na ordem y[k−1], y[k−2], comando vigente na leitura k e comando vigente na leitura k−1, os coeficientes foram 0,98110163, −0,05484091, 0,00017259 e 0,07348298.

| Previsão nas 100 amostras reservadas | RMSE | Erro absoluto máximo |
|---|---:|---:|
| Um passo, histórico de saída medido | 0,001804 | 0,004396 |
| Recursiva, inicializada nas duas últimas saídas do treino | 0,007386 | 0,014341 |
| Persistência de um passo (última medição) | 0,032762 | 0,145573 |

Ambas as previsões usam a entrada registrada. A previsão recursiva percorre toda a descida sem realimentar medições de saída. A avaliação é retrospectiva em uma trajetória de malha fechada, reservada dentro do mesmo ensaio. A equivalência numérica com a rede FORTE (escala, filtro e inicialização), a generalização para outro ensaio e a atualização física de ganhos permanecem em aberto.

Reprodução com Python e NumPy: `python scripts/rc-validation/rc04_rls_holdout.py <caminho-do-zip>`.
