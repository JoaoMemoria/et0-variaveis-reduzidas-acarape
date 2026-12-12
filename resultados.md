# Resultados do experimento: ET0 com variáveis reduzidas em Acarape, CE

Gerado automaticamente por `pipeline.py`. Período: 2015 a 2024 (NASA POWER).
Treino: 2015 a 2022. Teste: 2023 a 2024. Alvo: ET0 diária FAO-56
Penman-Monteith calculada dos próprios dados NASA POWER (referência
computacional, não medição de campo; ver limitações no README.md).

## Verificações dos dados

- Dias na série: 3653 (esperado 3653 de 2015-01-01 a 2024-12-31;
  datas faltantes: 0).
- Valores de preenchimento (-999) por variável após conversão para NaN: {'T2M': 0, 'T2M_MAX': 0, 'T2M_MIN': 0, 'RH2M': 0, 'WS2M': 0, 'ALLSKY_SFC_SW_DWN': 0, 'PRECTOTCORR': 0, 'T2MDEW': 0, 'QV2M': 0}.
- ET0 FAO-56 em toda a série: média 4.94 mm/dia, mínimo
  1.59, máximo 8.28, percentis 1 e 99 em
  2.39 e 7.33 mm/dia. A faixa é
  compatível com o esperado para o semiárido cearense (cerca de 2 a 7 mm/dia
  na maior parte dos dias).

## Métricas no teste (2023 a 2024), ordenadas por RMSE

Unidades em mm/dia. MBE positivo indica superestimativa média.

| Cenário | Modelo | n teste | RMSE | MAE | R2 | MBE |
|---|---|---|---|---|---|---|
| C2 temperatura e UR | XGBoost | 731 | 0.423 | 0.318 | 0.894 | 0.017 |
| C2 temperatura e UR | Random Forest | 731 | 0.431 | 0.323 | 0.890 | 0.019 |
| C2 temperatura e UR | Ridge | 731 | 0.454 | 0.347 | 0.877 | 0.054 |
| C1 temperatura | XGBoost | 731 | 0.505 | 0.383 | 0.848 | 0.079 |
| C1 temperatura | Random Forest | 731 | 0.512 | 0.392 | 0.844 | 0.091 |
| C1 temperatura | Ridge | 731 | 0.532 | 0.409 | 0.832 | 0.119 |
| Baseline empírico | Hargreaves-Samani | 731 | 0.755 | 0.617 | 0.661 | -0.391 |

## Leitura dos números principais

- Melhor modelo geral: C2 temperatura e UR com XGBoost
  (RMSE 0.423 mm/dia, MAE 0.318, R2 0.894,
  MBE +0.017).
- Melhor do Cenário 1 (só temperatura e variáveis determinísticas):
  XGBoost, RMSE 0.505 mm/dia, o que corresponde a uma
  redução de 33.1% no RMSE em relação a Hargreaves-Samani
  (RMSE 0.755 mm/dia, MBE -0.391).
- Melhor do Cenário 2 (com umidade relativa e lags): XGBoost,
  RMSE 0.423 mm/dia, redução de 44.0% frente a
  Hargreaves-Samani e de 16.4% frente ao melhor do Cenário 1.
  Esse ganho do Cenário 2 deve ser lido com cautela: a umidade relativa
  também entra no cálculo do alvo FAO-56, de modo que parte do ganho e
  estrutural (circularidade parcial), e não prova isolada de desempenho em
  campo. O README.md discute esse ponto.
- Hargreaves-Samani não e um baseline fraco por construção: ele usa a
  amplitude térmica, que carrega informação indireta sobre nebulosidade e
  umidade. O viés médio (MBE) e o comportamento sazonal dele estao nas
  tabelas abaixo e na figura de resíduos.

## Métricas por estação no teste

Quadra chuvosa: fevereiro a maio. Estação seca: junho a dezembro. Janeiro e
tratado como transição e reportado a parte, pois marca o início das chuvas
no Ceará e não pertence de forma limpa a nenhum dos dois regimes. Juntos, os
três grupos cobrem os 731 dias do teste.

| Cenário | Modelo | Estação | n | RMSE | MAE | R2 | MBE |
|---|---|---|---|---|---|---|---|
| C1 temperatura | Ridge | Estação seca (jun a dez) | 428 | 0.492 | 0.390 | 0.819 | 0.092 |
| C1 temperatura | Ridge | Janeiro (transição) | 62 | 0.593 | 0.413 | 0.530 | 0.304 |
| C1 temperatura | Ridge | Quadra chuvosa (fev a mai) | 241 | 0.581 | 0.441 | 0.411 | 0.117 |
| C1 temperatura | Random Forest | Estação seca (jun a dez) | 428 | 0.472 | 0.368 | 0.834 | 0.042 |
| C1 temperatura | Random Forest | Janeiro (transição) | 62 | 0.618 | 0.465 | 0.489 | 0.288 |
| C1 temperatura | Random Forest | Quadra chuvosa (fev a mai) | 241 | 0.550 | 0.415 | 0.474 | 0.127 |
| C1 temperatura | XGBoost | Estação seca (jun a dez) | 428 | 0.463 | 0.359 | 0.840 | 0.026 |
| C1 temperatura | XGBoost | Janeiro (transição) | 62 | 0.573 | 0.404 | 0.561 | 0.267 |
| C1 temperatura | XGBoost | Quadra chuvosa (fev a mai) | 241 | 0.556 | 0.420 | 0.462 | 0.126 |
| C2 temperatura e UR | Ridge | Estação seca (jun a dez) | 428 | 0.383 | 0.303 | 0.891 | 0.018 |
| C2 temperatura e UR | Ridge | Janeiro (transição) | 62 | 0.506 | 0.366 | 0.657 | 0.235 |
| C2 temperatura e UR | Ridge | Quadra chuvosa (fev a mai) | 241 | 0.547 | 0.421 | 0.479 | 0.071 |
| C2 temperatura e UR | Random Forest | Estação seca (jun a dez) | 428 | 0.364 | 0.282 | 0.901 | -0.032 |
| C2 temperatura e UR | Random Forest | Janeiro (transição) | 62 | 0.501 | 0.372 | 0.664 | 0.090 |
| C2 temperatura e UR | Random Forest | Quadra chuvosa (fev a mai) | 241 | 0.514 | 0.381 | 0.541 | 0.090 |
| C2 temperatura e UR | XGBoost | Estação seca (jun a dez) | 428 | 0.357 | 0.279 | 0.905 | -0.041 |
| C2 temperatura e UR | XGBoost | Janeiro (transição) | 62 | 0.482 | 0.350 | 0.689 | 0.090 |
| C2 temperatura e UR | XGBoost | Quadra chuvosa (fev a mai) | 241 | 0.505 | 0.379 | 0.556 | 0.100 |
| Baseline empírico | Hargreaves-Samani | Estação seca (jun a dez) | 428 | 0.860 | 0.730 | 0.449 | -0.644 |
| Baseline empírico | Hargreaves-Samani | Janeiro (transição) | 62 | 0.546 | 0.452 | 0.601 | -0.055 |
| Baseline empírico | Hargreaves-Samani | Quadra chuvosa (fev a mai) | 241 | 0.582 | 0.459 | 0.411 | -0.029 |

## Hiperparâmetros escolhidos (validação temporal só no treino)

| Cenário | Modelo | Parâmetros escolhidos | RMSE validação temporal | n treino | n teste |
|---|---|---|---|---|---|
| C1 temperatura | Ridge | {"modelo__alpha": "100.0"} | 0.504 | 2922 | 731 |
| C1 temperatura | Random Forest | {"max_depth": "10", "min_samples_leaf": "5"} | 0.502 | 2922 | 731 |
| C1 temperatura | XGBoost | {"max_depth": "3", "min_child_weight": "1", "reg_lambda": "5.0"} | 0.512 | 2922 | 731 |
| C2 temperatura e UR | Ridge | {"modelo__alpha": "10.0"} | 0.441 | 2919 | 731 |
| C2 temperatura e UR | Random Forest | {"max_depth": "None", "min_samples_leaf": "2"} | 0.421 | 2919 | 731 |
| C2 temperatura e UR | XGBoost | {"max_depth": "3", "min_child_weight": "3", "reg_lambda": "5.0"} | 0.421 | 2919 | 731 |

## Importância de variáveis (permutação no teste)

Melhor modelo do Cenário 2, seis variáveis de maior impacto. O valor e o
aumento médio do RMSE quando a variável e embaralhada (20 repetições).
Tabelas completas dos dois cenários em `tabelas/importancia_permutacao_*.csv`
e figura `figuras/fig4_importancia_permutacao.png`.

| Variável | Aumento médio do RMSE | Desvio padrão |
|---|---|---|
| UR média | 0.860 | 0.019 |
| Tmax | 0.313 | 0.012 |
| Ra | 0.061 | 0.007 |
| Amplitude térmica | 0.026 | 0.004 |
| Tmed lag 3d | 0.025 | 0.005 |
| Cosseno do dia do ano | 0.020 | 0.004 |

## Faixas de demanda e estresse hídrico no teste

Faixas definidas pelos percentis da ET0 do período de treino
(P25 = 3.97, P50 = 4.77, P75 = 5.99,
P90 = 6.66 mm/dia) e aplicadas aos dias de 2023 a 2024.
Saldo diário = precipitação menos ET0 (mm/dia), sem considerar solo,
escoamento nem irrigação: e um indicador atmosférico, não um balanço
hídrico da cultura.

| Faixa de ET0 | Dias | ET0 média | Precip. média diária | Saldo médio diário | Dias com saldo negativo | % dos dias |
|---|---|---|---|---|---|---|
| Baixa (abaixo do P25 do treino) | 182 | 3.382 | 8.293 | 4.911 | 65 | 24.897 |
| Moderada (P25 a P75) | 338 | 4.867 | 1.459 | -3.408 | 307 | 46.238 |
| Alta (P75 a P90) | 126 | 6.314 | 0.213 | -6.101 | 125 | 17.237 |
| Muito alta (acima do P90) | 85 | 7.005 | 0.019 | -6.986 | 85 | 11.628 |

Balanço mensal do teste (totais em mm) em `tabelas/balanco_mensal_teste.csv`.
Resumo: em 16 dos 24
meses do teste o saldo precipitação menos ET0 foi negativo; o saldo
acumulado dos dois anos foi de -1621 mm
(precipitação total 2031 mm contra ET0
acumulada de 3652 mm).

## Climatologia mensal (2015 a 2024)

| Mês | ET0 FAO | ET0 HS | Precip. mm/dia | UR % | Tmed C | Rs MJ/m2/dia | Vento m/s |
|---|---|---|---|---|---|---|---|
| 1.000 | 4.745 | 4.666 | 3.953 | 75.778 | 27.167 | 19.898 | 2.321 |
| 2.000 | 4.330 | 4.457 | 5.516 | 80.828 | 26.751 | 19.281 | 1.919 |
| 3.000 | 3.941 | 4.051 | 8.292 | 85.244 | 26.232 | 18.670 | 1.546 |
| 4.000 | 3.752 | 3.558 | 7.012 | 88.039 | 25.860 | 18.717 | 1.449 |
| 5.000 | 3.788 | 3.464 | 4.132 | 86.380 | 25.833 | 19.036 | 1.703 |
| 6.000 | 3.891 | 3.724 | 2.232 | 81.449 | 25.696 | 18.729 | 1.993 |
| 7.000 | 4.356 | 4.184 | 1.531 | 75.454 | 25.879 | 19.352 | 2.359 |
| 8.000 | 5.610 | 5.000 | 0.285 | 67.004 | 26.896 | 22.529 | 2.843 |
| 9.000 | 6.456 | 5.504 | 0.121 | 63.431 | 27.768 | 23.842 | 3.376 |
| 10.000 | 6.584 | 5.588 | 0.168 | 63.976 | 28.215 | 23.857 | 3.515 |
| 11.000 | 6.265 | 5.384 | 0.388 | 65.663 | 28.325 | 22.917 | 3.372 |
| 12.000 | 5.576 | 4.993 | 1.290 | 69.397 | 28.031 | 21.215 | 2.983 |

## Sensibilidade do cálculo FAO-56

| Variante | ET0 média | Diferença vs base | RMSE vs base |
|---|---|---|---|
| altitude 0 m | 4.938 | -0.006 | nan |
| altitude 95 m | 4.944 | 0.000 | nan |
| altitude 200 m | 4.950 | 0.006 | nan |
| ea pelo ponto de orvalho (T2MDEW) | 5.307 | 0.363 | 0.414 |

A altitude adotada foi 95 m (sede de Acarape, IPECE/IBGE). Variar a altitude
entre 0 e 200 m muda a ET0 média em poucos centésimos de mm/dia, porque a
altitude afeta apenas a pressão atmosférica e a radiação de céu limpo.
A variante com ea obtido do ponto de orvalho mostra o efeito da aproximação
de usar a umidade relativa média diária: ela deve ser citada como fonte de
incerteza do alvo de referência.

## Exemplo auditável de um dia (15/10/2024, estação seca)

Entradas NASA POWER: Tmax 35.62 C, Tmin 24.31 C,
Tmed medida 28.43 C, UR média 62.7%, vento a 2 m
3.40 m/s, Rs 25.00 MJ/m2/dia.

1. Tmed FAO (média dos extremos): 29.96 C.
2. Pressao atmosférica a 95 m (Eq. 7): 100.182 kPa;
   gama (Eq. 8): 0.06662 kPa/C.
3. Delta (Eq. 13): 0.2429 kPa/C.
4. es (Eq. 12): 4.429 kPa; ea = UR/100 x es: 2.775 kPa;
   déficit: 1.654 kPa.
5. Ra (Eqs. 21 a 25, latitude -4,225): 37.99 MJ/m2/dia;
   Rso (Eq. 37): 28.57; Rns (Eq. 38): 19.25;
   Rnl (Eq. 39): 3.68; Rn (Eq. 40): 15.57 MJ/m2/dia.
6. ET0 FAO-56 (Eq. 6, G = 0): 6.870 mm/dia.
   No mesmo dia, Hargreaves-Samani estima 5.727 mm/dia.

## Limitações que precisam acompanhar qualquer uso destes números

1. NASA POWER e uma reanálise em grade (célula de dezenas de quilômetros),
   não uma estação em Acarape. Os resultados descrevem a série gradeada.
2. O alvo FAO-56 e calculado dos mesmos dados que alimentam os modelos.
   Medir o erro contra ele mede fidelidade a equação, não acurácia contra
   evapotranspiração real medida em campo (lisímetro ou torre de fluxo).
3. Circularidade parcial no Cenário 2: a UR entra no cálculo do alvo via
   déficit de pressão de vapor. O ganho do Cenário 2 sobre o Cenário 1 e,
   em parte, esperado por construção. O Cenário 1 e o teste mais limpo da
   hipótese de sensores mínimos, pois nenhuma variável dele entra
   diretamente nos termos de radiação e vento do alvo, embora temperatura
   e Ra também participem da equação FAO-56.
4. A UR diária média e uma aproximação para obter ea; a FAO-56 prefere UR
   máxima e mínima ou ponto de orvalho. A tabela de sensibilidade quantifica
   o efeito.
5. Um único local e um único período de teste (2023 a 2024, anos de El Niño
   forte no início do período). Generalizar para todo o Maciço de Baturité
   exige replicação em outros pontos e, idealmente, dados de estação local.
6. As faixas de estresse sao percentis estatísticos da demanda atmosférica,
   não limiares agronômicos validados para uma cultura específica.
