# RC físico com PI36 e identificação RLS em observação

Em 28/11/2026, o FORTE controlou o RC físico via gateway OPC UA por 240 ciclos com Kp=3, Ki=6, Kd=0 e período nominal de 100 ms. A referência foi 1 durante 40 ciclos, 2 durante 100 ciclos e 1 durante 100 ciclos. O comando ficou limitado a 0…10. A sintonia automática estava desabilitada. O executor confirmou por leitura no PLC o retorno do comando a 1.

| Medida | PI físico de 21/11 | PI físico com RLS de 28/11 |
|---|---:|---:|
| Pico de ADC_R na subida | 2,24281 | 2,48451 |
| Sobressinal em relação à amplitude do degrau | 24,28% | 48,45% |
| Média das últimas dez leituras no patamar 2 | 2,00012 | 1,99963 |
| Média das últimas dez leituras no patamar final 1 | 1,00021 | 0,99997 |
| Comando máximo | 4,89811 | 5,493 |
| Ciclos com comando zero | 5 | 6 |
| Intervalo mínimo / médio / máximo no PC (ms) | 83,426 / 100,062 / 114,335 | 82,724 / 100,005 / 113,937 |

O CSV integrado contém os ciclos 1…240, sequências 3…242 e ESTIMATION_VALID verdadeiro em todos os ciclos. Os 239 intervalos ficaram entre 75 e 125 ms. A maior diferença absoluta entre o comando solicitado e a leitura do comando no ciclo seguinte foi aproximadamente 2,21 × 10⁻⁷. A leitura da variável do PLC confirma o comando registrado.

O RLS com modelo ARX de quatro parâmetros produziu os coeficientes finais [1,38527993; −0,42798668; −0,00009149; 0,04251751], na ordem y[k−1], y[k−2], u[k−1], u[k−2]. Os polos foram 0,92016 e 0,46512, com ganho estático de 0,99343. A recomputação offline sobre os regressores observados no FORTE apresentou diferenças máximas de 6,78968 × 10⁻¹² nos coeficientes e 4,18078 × 10⁻⁹ na previsão pré-atualização em unidades internas.

O ensaio demonstrou controle PI e identificação online simultâneos no RC, com ganhos fixos. O aumento de sobressinal tem causa ainda indeterminada. A identificação do tanque e a avaliação do controlador baseado nesse modelo são etapas posteriores.

Fonte: `fisico-deploy-20261128-075752-230946.csv`. SHA-256: `c58285cb115d86764d0bf2636134b6424880dfd015937dd25a33d8a7318fe152`.
