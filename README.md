# Projeto Aplicado: ET0 com variáveis reduzidas em Acarape, CE

Experimento computacional da proposta "Modelagem Preditiva de
Evapotranspiração e Demanda Hídrica com Variáveis Reduzidas: Comparação entre
Aprendizado de Máquina e Métodos Empíricos para Arquiteturas IoT de Baixo
Custo no Maciço de Baturité (Acarape, CE)", de João Paulo Maciel Memória
Barros de Oliveira (Faculdade XP Educação). Este diretório contém a execução
do experimento e os resultados auditáveis. O artigo final não foi
escrito aqui.

## Como reproduzir

```bash
cd et0-variaveis-reduzidas-acarape
python3 -m venv .venv
.venv/bin/pip install pandas numpy matplotlib scikit-learn
.venv/bin/pip install --no-deps "xgboost==2.1.4"   # ver nota abaixo
.venv/bin/python pipeline.py
```

Nota sobre o XGBoost: a versão mais recente do pacote no PyPI passou a
depender de bibliotecas CUDA da NVIDIA (centenas de MB), desnecessárias para
treino em CPU. Por isso o ambiente fixa `xgboost==2.1.4` com `--no-deps`
(as dependências reais dele, NumPy e SciPy, já vêm com o scikit-learn).
Versões usadas na execução registrada (também em `requirements.txt`):
Python 3.12.3, pandas 3.1.2, NumPy 2.5.5, Matplotlib 3.11.2,
scikit-learn 1.10.0, SciPy 1.18.1, XGBoost 2.1.4. Semente aleatória
fixa: 42.

O script baixa os dados da NASA POWER apenas se `dados/nasa_power_bruto.json`
não existir. Use `--force-download` para baixar de novo. Todo o restante
(cálculos, modelos, figuras, tabelas e `resultados.md`) é regenerado a cada
execução.

## Estrutura

- `pipeline.py`: código completo e comentado, com as equações citadas pelo
  número do boletim FAO-56.
- `dados/nasa_power_bruto.json` e `.csv`: resposta bruta da API e sua versão
  tabular, sem tratamento.
- `dados/nasa_power_metadados.json`: URL, parâmetros, unidades e data do
  download.
- `dados/dados_processados.csv`: série diária com variáveis de entrada,
  termos intermediários do cálculo FAO-56, ET0 de referência, ET0 de
  Hargreaves-Samani, atributos dos cenários e marcação treino/teste.
- `dados/predicoes_teste.csv`: predições diárias de todos os modelos e do
  baseline nos dias de teste.
- `tabelas/`: métricas do teste, métricas sazonais, hiperparâmetros,
  importância por permutação, faixas de estresse, balanço mensal,
  climatologia mensal e sensibilidade do cálculo FAO-56 (CSV).
- `figuras/`: seis figuras PNG a 300 dpi, em pt-BR, prontas para o artigo.
- `resultados.md`: números principais, leitura cautelosa, exemplo auditável
  de um dia e limitações. Gerado pelo pipeline.
- `resumo.json`: resumo legível por máquina.

## Dados

Fonte: NASA POWER, API pública `temporal/daily/point`, comunidade AG,
latitude -4,225, longitude -38,708 (Acarape, CE), de 2015-01-01 a
2024-12-31. Variáveis: `T2M`, `T2M_MAX`, `T2M_MIN` (graus C a 2 m), `RH2M`
(umidade relativa média diária, %), `WS2M` (vento médio diário a 2 m, m/s),
`ALLSKY_SFC_SW_DWN` (radiação solar incidente em céu real, MJ/m2/dia),
`PRECTOTCORR` (precipitação corrigida, mm/dia) e, como apoio,
`T2MDEW` (ponto de orvalho) e `QV2M` (umidade específica). Valores de
preenchimento (-999) são convertidos para NaN e contados; nenhuma imputação
silenciosa é feita. A contagem de dias e as lacunas são reportadas em
`resultados.md`.

## Altitude adotada

95 m, altitude da sede de Acarape segundo o Perfil Básico Municipal do IPECE
(fonte IBGE/IPECE), que também registra as coordenadas 4°13'27"S,
38°42'30"O, compatíveis com o ponto adotado. A altitude entra apenas na
pressão atmosférica (Eq. 7) e na radiação de céu limpo (Eq. 37). A análise
de sensibilidade em `tabelas/sensibilidade_et0.csv` mostra que variar a
altitude entre 0 e 200 m altera a ET0 média em poucos centésimos de mm/dia,
portanto essa escolha não é crítica para as conclusões.

## ET0 de referência: FAO-56 Penman-Monteith

Implementação diária completa de Allen et al. (1998), Eq. 6, com fluxo de
calor no solo G = 0 (recomendação do boletim para o passo diário):

- Temperatura média da equação: média dos extremos, (Tmax + Tmin)/2.
- Pressão atmosférica pela altitude (Eq. 7) e constante psicrométrica
  gama = 0,000665 x P (Eq. 8).
- Declividade Delta da curva de pressão de saturação (Eq. 13).
- Pressão de saturação es como média de e°(Tmax) e e°(Tmin) (Eqs. 11 e 12).
- Pressão real de vapor ea a partir da umidade relativa média diária:
  ea = UR/100 x es. É uma aproximação, porque a FAO-56 prefere UR máxima e
  mínima ou o ponto de orvalho. A variante ea = e°(Tdew) está quantificada
  na tabela de sensibilidade.
- Radiação extraterrestre Ra pela latitude e dia do ano (Eqs. 21 a 25).
- Radiação de céu limpo Rso = (0,75 + 2e-5 x altitude) x Ra (Eq. 37).
- Radiação líquida de onda curta Rns = (1 - 0,23) x Rs (Eq. 38), com Rs
  medido pela NASA POWER em MJ/m2/dia.
- Radiação líquida de onda longa Rnl (Eq. 39), com a razão Rs/Rso limitada
  a 1, como recomenda o boletim.
- Vento a 2 m direto do `WS2M`, sem conversão de altura.

O exemplo passo a passo de 15/10/2024, com todos os termos intermediários,
está em `resultados.md` e pode ser conferido contra a linha correspondente
de `dados/dados_processados.csv`.

## Baseline empírico: Hargreaves-Samani

ET0 = 0,0023 x (Tmed + 17,8) x (Tmax - Tmin)^0,5 x Ra, com Ra convertido
para mm/dia pelo fator 0,408 e Tmed como média dos extremos, convenção
clássica da equação de Hargreaves e Samani (1985).

## Cenários de sensores e modelos

Alvo: ET0 diária FAO-56. Partição temporal estrita: treino de 2015 a 2022,
teste de 2023 a 2024, sem embaralhamento. Hiperparâmetros escolhidos por
busca em grade pequena com `TimeSeriesSplit` de 5 cortes, apenas dentro do
treino (grades e escolhas em `tabelas/hiperparametros.csv`).

- Cenário 1 (mínimo, só temperatura): Tmin, Tmax, Tmed (aqui o `T2M`, média
  diária medida, como um sensor registraria), amplitude térmica, Ra e
  seno/cosseno do dia do ano.
- Cenário 2 (IoT econômico): Cenário 1 mais UR média do dia e defasagens de
  1 a 3 dias de Tmed e de UR. As defasagens usam apenas o passado
  (`shift` positivo), sem vazamento. Os três primeiros dias da série são
  descartados no treino do Cenário 2 por não terem passado completo; no
  teste, as defasagens de janeiro de 2023 usam dias de dezembro de 2022,
  o que é legítimo porque são dados passados em relação a cada predição.

Modelos: Ridge Regression com padronização dentro do pipeline,
Random Forest (500 árvores) e XGBoost (600 árvores, taxa 0,05). Métricas no
teste: RMSE, MAE, R2 e MBE (viés médio; positivo indica superestimativa).
Análise sazonal: quadra chuvosa de fevereiro a maio, estação seca de junho
a dezembro e janeiro reportado à parte como transição, cobrindo os 731 dias
do teste sem forçar janeiro em nenhum regime. Importância de variáveis por
permutação no teste (20 repetições), preferida à importância por impureza
por medir impacto direto no erro. Faixas de demanda definidas pelos
percentis da ET0 do treino e aplicadas ao teste, com saldo diário
precipitação menos ET0.

## Limitações (leitura obrigatória antes de citar os números)

1. **NASA POWER é reanálise em grade, não medição local.** Cada valor
   representa uma célula de dezenas de quilômetros em torno do ponto, com
   suavização espacial e temporal. Não é uma estação agrometeorológica em
   Acarape e não captura microclima de encosta do Maciço de Baturité.
2. **O alvo é uma equação, não a evapotranspiração real.** A ET0 FAO-56 é
   calculada dos mesmos dados que alimentam os modelos. Erro pequeno contra
   ela significa fidelidade à equação com variáveis reduzidas, não acurácia
   comprovada contra lisímetro ou torre de fluxo em campo.
3. **Circularidade parcial no Cenário 2.** A umidade relativa entra no
   cálculo do alvo pelo déficit de pressão de vapor. Parte do ganho do
   Cenário 2 sobre o Cenário 1 é, portanto, estrutural e esperada. O
   Cenário 1 é o teste mais limpo da hipótese de sensor mínimo, embora
   temperatura e Ra também participem da equação FAO-56. Qualquer afirmação
   do artigo sobre o valor da UR deve carregar essa ressalva.
4. **Aproximação da UR média.** ea obtido da UR média diária difere do
   procedimento preferido da FAO-56. A tabela de sensibilidade quantifica a
   diferença frente ao ponto de orvalho.
5. **Um local, um período de teste.** 2023 a 2024 inclui o El Niño forte de
   2023/2024. Generalizar para o Maciço inteiro exige replicação espacial e,
   idealmente, validação com estação local (por exemplo, dados da FUNCEME
   ou do INMET de municípios vizinhos).
6. **Faixas de estresse são estatísticas.** São percentis da demanda
   atmosférica e um saldo precipitação menos ET0 sem solo, escoamento ou
   irrigação. Não são limiares agronômicos validados para cultura alguma.
7. **Sensor real tem erro próprio.** O experimento supõe Tmed e UR sem erro
   de medição. Um BME280 ou DHT22 em campo adiciona ruído, deriva e
   problemas de instalação que degradariam o desempenho observado aqui.

## Desvios e decisões em relação à proposta

- A proposta previa lags de 1 a 3 dias no Cenário 2 sem detalhar de quais
  variáveis; aqui são lags de Tmed e de UR (6 variáveis), definição
  registrada acima.
- Janeiro é tratado como transição na análise sazonal, em vez de incluído
  na quadra chuvosa ou na seca, para não misturar regimes.
- Foram baixadas também `T2MDEW` e `QV2M` como apoio à análise de
  sensibilidade; elas não entram em nenhum cenário de modelo.
- A arquitetura IoT conceitual e a comparação de custos, previstas na
  proposta, não fazem parte deste experimento computacional e ficam para a
  etapa de redação.

## Autor

João Paulo Maciel Memória Barros de Oliveira. Faculdade XP Educação,
curso de Ciência de Dados. Orientador: Prof. Maximiliano de Carvalho Jacomo.

## Licença

MIT. Ver o arquivo LICENSE.
