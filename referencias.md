# Referências verificadas para o artigo: ET0 com variáveis reduzidas em Acarape (CE)

Levantamento feito em 11 dez. 2026, com conferência de cada item em fonte real (página do periódico, SciELO, editora, documentação oficial, IBGE, IPECE, FUNCEME, Embrapa ou datasheet do fabricante). São **34 referências novas**, além das 9 da proposta original, verificadas ao final. Campo que não foi confirmado na fonte aberta está marcado como **[não confirmado]** e deve ser completado antes da submissão, sem preenchimento por inferência.

Uso sugerido: a lista final do artigo não precisa conter todas. Para um artigo de 30 páginas, uma seleção de 28 a 38 referências no total, todas efetivamente citadas no texto, é defensável. Prioridade máxima para os itens marcados com ★.

## Dados verificáveis de Acarape para a caracterização da área de estudo

| Dado | Valor | Fonte |
|---|---|---|
| Código IBGE | 2300150 | IBGE, página do município |
| População (Censo 2022) | 14.027 pessoas | IBGE, Censo 2022 |
| Densidade demográfica (2022) | 107,90 hab/km² | IBGE |
| Área territorial | 129,767 km² | IBGE (área territorial brasileira 2022) |
| Altitude da sede | 95,0 m | IPECE 2016 (fonte declarada IBGE/IPECE) |
| Altitude do posto pluviométrico FUNCEME | 84 m | Lima Júnior (2025), Tabela 01 |
| Coordenadas | 4° 13' 27" S; 38° 42' 30" W | IPECE 2016 |
| Distância em linha reta a Fortaleza | 56,0 km | IPECE 2016 (fonte declarada IBGE/IPECE) |
| Distância rodoviária a Fortaleza | 61,8 km pela CE-060 **[não confirmado em fonte oficial]** | apenas fonte secundária |
| Clima | Tropical quente sub-úmido | IPECE 2016 (fonte declarada FUNCEME/IPECE) |
| Pluviosidade média | 1.061,9 mm **[período de referência não confirmado]** | IPECE 2016 (FUNCEME/IPECE) |
| Temperatura média | 26 °C a 28 °C | IPECE 2016 |
| Período chuvoso municipal | janeiro a abril | IPECE 2016 |
| Quadra chuvosa estadual (Ceará) | fevereiro a maio | FUNCEME |
| Chuva normal fev.-abr., Maciço de Baturité | 458,5 a 590,5 mm (base 1991-2020) | FUNCEME, Prognóstico FMA 2024 |
| Relevo, vegetação, bacia | maciços residuais; caatinga arbustiva densa; bacia Metropolitana | IPECE 2016 |
| Criação do município | 1987, Lei nº 11.308, desmembrado de Redenção | IPECE 2016 |
| IDHM | 0,606 (2010) | IBGE (fonte declarada PNUD) |

Fontes: https://www.ibge.gov.br/cidades-e-estados/ce/acarape.html ; https://www.ipece.ce.gov.br/wp-content/uploads/sites/45/2018/09/Acarape_2016.pdf ; http://www.funceme.br/wp-content/uploads/2025/02/Prognostico-Ceara-FMA-2024.pdf ; http://www.funceme.br/?p=14207

**Leitura para o artigo:** Acarape fica na borda baixa do Maciço (sede a 95 m), fora da porção serrana úmida de Guaramiranga e Pacoti. Não transferir para Acarape os totais de chuva e as temperaturas da serra alta. O município combina chuva média acima de 1.000 mm, forte concentração sazonal e temperatura média de 26 °C a 28 °C, com demanda evaporativa alta na estação seca mesmo fora do sertão mais árido. Declarar no cálculo FAO-56 qual altitude foi adotada (95 m da sede ou 84 m do posto), sem misturar as duas.

---

## 1. ET0 com aprendizado de máquina e variáveis reduzidas

### 1.1 ★ FERREIRA, Lucas Borges; CUNHA, Fernando França da; OLIVEIRA, Rubens Alves de; FERNANDES FILHO, Elpídio Inácio. Estimation of reference evapotranspiration in Brazil with limited meteorological data using ANN and SVM: a new approach. Journal of Hydrology, [cidade não confirmada], v. 572, p. 556-570, 2019. DOI: 10.1016/j.jhydrol.2019.03.028.

Com 203 estações brasileiras, ANN e SVM superaram equações empíricas mesmo calibradas, usando só temperatura ou temperatura mais umidade relativa. Agrupamento climático e dados de dias anteriores como entradas geraram ganhos consideráveis; para temperatura mais umidade, a melhor opção foi ANN com quatro dias anteriores. É a referência mais direta para justificar os lags do Cenário 2.
**Seção:** revisão, metodologia e discussão.
**Verificação:** registro bibliográfico da editora via catálogo acadêmico (Primo/ProQuest), conferindo título, autores, volume, páginas e DOI.

### 1.2 ★ FERREIRA, Lucas B. et al. Generalizability of machine learning models and empirical equations for the estimation of reference evapotranspiration from temperature in a semiarid region. Anais da Academia Brasileira de Ciências, [cidade não confirmada], v. 93, n. 1, e20200304, 2021. DOI: 10.1590/0001-3765202120200304.

Em nove estações do norte semiárido de Minas Gerais, ANN e MARS só com temperatura superaram Hargreaves-Samani e Penman-Monteith-temperature originais e calibrados. Frente ao HS, o RMSE médio da ANN caiu de 0,96 para 0,87 mm/dia no cenário regional e de 0,84 para 0,73 mm/dia no local; modelos locais foram mais precisos, mas os regionais generalizaram melhor. Sustenta a expectativa de ganho do ML e o cuidado com generalização.
**Seção:** revisão e discussão.
**Verificação:** https://www.scielo.br/j/aabc/a/sgccyKNfGpRhNz7RshVVhzk/?format=html&lang=en

### 1.3 BELLIDO-JIMÉNEZ, Juan Antonio; ESTÉVEZ, Javier; GARCÍA-MARÍN, Amanda Penélope. New machine learning approaches to improve reference evapotranspiration estimates using intra-daily temperature-based variables in a semi-arid region of Spain. Agricultural Water Management, [cidade não confirmada], v. 245, 106558, 2021. DOI: [não confirmado na fonte aberta].

Em cinco estações da Andaluzia semiárida, MLP, GRNN, ELM, SVM, Random Forest e XGBoost foram testados só com variáveis de temperatura. MLP e ELM foram em geral os melhores (R² médio acima de 0,89, RMSE médio abaixo de 0,67 mm/dia) e nenhum modelo venceu em todos os locais. Sustenta comparar RF e XGBoost sem presumir vitória automática do boosting.
**Seção:** revisão e discussão.
**Verificação:** https://econpapers.repec.org/article/eeeagiwat/v_3a245_3ay_3a2021_3ai_3ac_3as0378377420321053.htm

### 1.4 BELLIDO-JIMÉNEZ, Juan A.; ESTÉVEZ, Javier; GARCÍA-MARÍN, Amanda P. A regional machine learning method to outperform temperature-based reference evapotranspiration estimations in Southern Spain. Agricultural Water Management, [cidade não confirmada], v. 274, 107955, 2022. DOI: 10.1016/j.agwat.2022.107955.

Com 89 estações de 2000 a 2018, modelos de ML superaram fortemente o Hargreaves-Samani na maioria dos casos usando só temperatura; o MLP foi o mais preciso, com RMSE de 0,657 e 0,703 mm/dia nas duas regiões. Sustenta a ordem de grandeza esperada para o RMSE diário com temperatura apenas em clima semiárido ou mediterrânico.
**Seção:** revisão e discussão.
**Verificação:** https://ideas.repec.org/a/eee/agiwat/v274y2022ics0378377422005029.html

### 1.5 SHRESTHA, Erica et al. Evaluating empirical and machine learning approaches for reference evapotranspiration estimation using limited climatic variables in Nepal. Results in Engineering, [cidade não confirmada], v. 25, 104254, 2025. DOI: [não confirmado na fonte aberta].

Em 19 estações, seis métodos empíricos (incluindo Hargreaves-Samani, HS modificado e Priestley-Taylor) foram comparados a Random Forest, XGBoost, rede neural profunda e LSTM. Todos os modelos de ML superaram os empíricos, reduzindo erros em cerca de 23%; entradas de radiação superaram as de temperatura e umidade. Sustenta a hierarquia de informação entre cenários de variáveis.
**Seção:** revisão e discussão.
**Verificação:** https://www.sciencedirect.com/science/article/pii/S2590123025003391

### 1.6 GOYAL, Pooja; KUMAR, Sunil; SHARDA, Rakesh. A review of the Artificial Intelligence (AI) based techniques for estimating reference evapotranspiration: current trends and future perspectives. Computers and Electronics in Agriculture, [cidade não confirmada], v. 209, 107836, 2023. DOI: 10.1016/j.compag.2023.107836.

Revisão recente das técnicas de IA para estimar ET0, útil para enquadrar ANN, SVM, ensembles e aprendizado profundo, tendências e lacunas, sem depender de um único estudo de caso. Usar como referência de revisão, sem extrair métricas dela.
**Seção:** revisão.
**Verificação:** https://api.openalex.org/works/doi:10.1016%2FJ.COMPAG.2023.107836

### 1.7 PRIESTLEY, C. H. B.; TAYLOR, R. J. On the assessment of surface heat flux and evaporation using large-scale parameters. Monthly Weather Review, [cidade não confirmada], v. 100, n. 2, p. 81-92, 1972. DOI: 10.1175/1520-0493(1972)100<0081:OTAOSH>2.3.CO;2.

Origem do método baseado em energia disponível, com coeficiente 1,26 sobre a evaporação de equilíbrio. Sustenta posicionar Priestley-Taylor como baseline empírico dependente de radiação, em contraste com Hargreaves-Samani, dependente só de temperatura, caso o artigo o mencione na revisão.
**Seção:** revisão e metodologia.
**Verificação:** citado e conferido em https://www.scielo.br/j/rbmet/a/zDfztdWWmpWXCrrX3xb3KpK/?lang=en

### 1.8 MORO, Iulo Pessotti et al. Performance of daily reference evapotranspiration estimation by different methods across Brazilian climates. Revista Brasileira de Meteorologia, [cidade não confirmada], v. 40, e40250027, 2025. DOI: 10.1590/0102-778640250027.

Em 584 estações automáticas do INMET agrupadas por clima, 12 métodos diários foram comparados ao FAO-56 Penman-Monteith. No geral, Turc foi o melhor, seguido por Penman FAO-24, Makkink, Priestley-Taylor, Hargreaves-Samani e Tanner-Pelton; a escolha depende do clima e dos dados disponíveis. Sustenta o HS como alternativa quando só há temperatura.
**Seção:** revisão e discussão.
**Verificação:** https://www.scielo.br/j/rbmet/a/zDfztdWWmpWXCrrX3xb3KpK/?lang=en

## 2. Calibração local de Hargreaves-Samani e desempenho no Nordeste

### 2.1 ★ LIMA JUNIOR, Juarez Cassiano de; ARRAES, Francisco Dirceu Duarte; OLIVEIRA, Joaquim Branco de; NASCIMENTO, Francisco Airdesson Lima do; MACÊDO, Kleber Gomes de. Parametrização da equação de Hargreaves e Samani para estimativa da evapotranspiração de referência no Estado do Ceará, Brasil. Revista Ciência Agronômica, Fortaleza, v. 47, n. 3, p. 447-454, 2016. DOI: 10.5935/1806-6690.20160054.

Referência central para Acarape: calibrando o HS em escala mensal para 12 cidades cearenses, o coeficiente alfa variou de 0,0004 a 0,0019, frente ao original 0,0023, e o expoente beta de 0,51 a 1,1977, frente ao original 0,5. Sustenta que os coeficientes originais não devem ser assumidos válidos para o Ceará e que calibração local é necessária; Acarape não está entre as 12 cidades, o que reforça a originalidade do estudo.
**Seção:** revisão, metodologia e discussão.
**Verificação:** https://www.scielo.br/j/rca/a/smv7gdjXKKmwHT8fsJ8GSYb/?format=pdf&lang=pt&ilang=pt_BR

### 2.2 ★ LIMA JÚNIOR, Juarez Cassiano de et al. Modificação da equação de Hargreaves e Samani com a inclusão de elementos meteorológicos para estimativa da evapotranspiração no semiárido brasileiro. Revista GEAMA: Ciências Ambientais e Biotecnologia, [cidade não confirmada], v. 10, n. 3, p. 66-74, 2024. DOI: [não confirmado na fonte aberta].

Com dados de 1961 a 2021 de 74 estações do semiárido e 23 do entorno, acrescentar vento ou umidade relativa ao HS calibrado elevou o índice de Willmott de 0,821 para 0,971 e 0,960 e reduziu o erro quadrático médio de 0,633 para 0,301 e 0,350 mm/dia. Sustenta diretamente o ganho esperado ao sair de temperatura apenas para temperatura mais umidade relativa.
**Seção:** revisão e discussão.
**Verificação:** https://www.journals.ufrpe.br/index.php/geama/article/download/5890/482485505

### 2.3 ALTHOFF, Daniel; SANTOS, Robson Argolo dos; BAZAME, Helizani Couto; CUNHA, Fernando França da; FILGUEIRAS, Roberto. Improvement of Hargreaves-Samani reference evapotranspiration estimates with local calibration. Water, [cidade não confirmada], v. 11, n. 11, 2272, 2019. DOI: 10.3390/w11112272.

No médio São Francisco, quatro estratégias de calibração do HS foram testadas (geral, por meses, por estações e combinada). Os maiores ganhos ocorreram nos meses úmidos; na estação seca o desempenho permaneceu fraco, pois a ET0 dependia mais de variáveis ausentes no HS. Sustenta discutir a sazonalidade do erro em Acarape.
**Seção:** revisão e discussão.
**Verificação:** https://www.mdpi.com/2073-4441/11/11/2272

### 2.4 FERREIRA, Lucas Borges; CUNHA, Fernando França da; DUARTE, Anunciene Barbosa; SEDIYAMA, Gilberto Chohaku; CECON, Paulo Roberto. Calibration methods for the Hargreaves-Samani equation. Ciência e Agrotecnologia, Lavras, v. 42, n. 1, p. 104-114, 2018. DOI: 10.1590/1413-70542018421017517.

Com seis estações de Minas Gerais (1997-2016), cinco formas de calibração foram comparadas em validação independente; todas melhoraram o HS e o ajuste simultâneo dos três parâmetros empíricos foi a melhor alternativa. Sustenta a escolha metodológica se o artigo incluir um HS calibrado localmente como baseline justo, além do HS original.
**Seção:** metodologia e discussão.
**Verificação:** https://www.scielo.br/j/cagro/a/j39Z5WVsPKvtd8cC9BXYPDf/?format=pdf&lang=en

## 3. NASA POWER: descrição, validação e limites

### 3.1 ★ NATIONAL AERONAUTICS AND SPACE ADMINISTRATION. NASA POWER: Docs: Methodology: Data Sources: Meteorological. Hampton: NASA Langley Research Center, [s.d.]. Disponível em: https://power.larc.nasa.gov/docs/methodology/data/sources_meteorology/. Acesso em: 11 dez. 2026.

Os parâmetros meteorológicos derivam principalmente da reanálise MERRA-2, em grade nativa de 0,5° de latitude por 0,625° de longitude, com série desde 1º de janeiro de 1981 e complementação próxima do tempo real pelo GEOS-IT. Os valores representam médias da célula da grade; a validação diária global contra estações apresentou RMSE de 2,10 °C para temperatura média, 3,15 °C para mínima, 3,10 °C para máxima e 1,45 m/s para vento, valores globais que não devem ser apresentados como desempenho em Acarape.
**Seção:** metodologia e limitações.
**Verificação:** https://power.larc.nasa.gov/docs/methodology/data/sources_meteorology/

### 3.2 GELARO, Ronald et al. The Modern-Era Retrospective Analysis for Research and Applications, Version 2 (MERRA-2). Journal of Climate, Boston, v. 30, n. 14, p. 5419-5454, 2017. DOI: 10.1175/JCLI-D-16-0758.1.

Referência primária revisada por pares do sistema de reanálise que fornece grande parte das variáveis meteorológicas da NASA POWER. Sustenta explicar que temperatura, umidade e vento são campos de assimilação em modelo atmosférico global, e não observações pontuais de uma estação em Acarape.
**Seção:** revisão e metodologia.
**Verificação:** https://pmc.ncbi.nlm.nih.gov/articles/PMC6999672/

### 3.3 ★ MONTEIRO, Leonardo A.; SENTELHAS, Paulo C.; PEDRA, George U. Assessment of NASA/POWER satellite-based weather system for Brazilian conditions and its impact on sugarcane yield simulation. International Journal of Climatology, Chichester, v. 38, n. 3, p. 1571-1581, 2018. DOI: 10.1002/joc.5282.

Comparou a NASA/POWER com a rede do INMET de 1997 a 2016, com R² de 0,73 para temperatura média, 0,72 para mínima, 0,57 para máxima, 0,71 para radiação solar e 0,76 para ET0 por Priestley-Taylor. A agregação em dez dias melhorou fortemente os índices, reforçando cautela ao interpretar valores diários isolados.
**Seção:** revisão e discussão.
**Verificação:** registro OpenAIRE do DOI, conferindo título, autores, periódico, volume, páginas e DOI.

### 3.4 RODRIGUES, Gonçalo C.; BRAGA, Ricardo P. Evaluation of NASA POWER Reanalysis Products to Estimate Daily Weather Variables in a Hot Summer Mediterranean Climate. Agronomy, Basel, v. 11, n. 6, 1207, 2021. DOI: 10.3390/agronomy11061207.

Em 14 estações do Alentejo, temperatura máxima e mínima, radiação e umidade relativa tiveram boa concordância (R² acima de 0,82) e o vento foi a variável problemática, com NRMSE nunca inferior a 19,6% mesmo após correção de viés. Sustenta discutir separadamente a confiabilidade de cada variável que entra no FAO-56.
**Seção:** revisão e discussão.
**Verificação:** https://www.mdpi.com/2073-4395/11/6/1207

### 3.5 ★ RODRIGUES, Gonçalo C.; BRAGA, Ricardo P. Estimation of Daily Reference Evapotranspiration from NASA POWER Reanalysis Products in a Hot Summer Mediterranean Climate. Agronomy, Basel, v. 11, n. 10, 2077, 2021. DOI: 10.3390/agronomy11102077.

Comparou ET0 diária de observações locais e de dados NASA POWER brutos ou corrigidos, por FAO Penman-Monteith, Hargreaves-Samani e MaxTET. Com dados brutos, R² acima de 0,70 na maioria dos locais; Penman-Monteith tendeu a superestimar, com RMSE de até 1,41 mm/dia, e métodos de temperatura ficaram abaixo de 0,92 mm/dia. Referência muito pertinente para a comparação entre alvo FAO-56 e HS.
**Seção:** revisão, metodologia e discussão.
**Verificação:** https://www.mdpi.com/2073-4395/11/10/2077/pdf

### 3.6 ★ ROSA, Stefanie Lais Kreutz; SOUZA, Jorge Luiz Moretti de; SANTOS, Aline Aparecida dos. Data from NASA Power and surface weather stations under different climates on reference evapotranspiration estimation. Pesquisa Agropecuária Brasileira, Brasília, v. 58, e03261, 2023. DOI: 10.1590/S1678-3921.PAB2023.V58.03261.

Avaliou variáveis diárias da NASA POWER em 21 estações no Brasil, Israel, Austrália, Portugal e Estados Unidos, em diferentes climas de Köppen. O vento teve as maiores variações e foi superestimado em vários climas; a radiação também foi superestimada na maioria, mas com os melhores indicadores. Os cenários de ET0 por Penman-Monteith com NASA POWER foram considerados consistentes. Manter o ano 2023, do volume e do DOI, embora a página da Embrapa registre publicação em 2024.
**Seção:** revisão e discussão.
**Verificação:** https://apct.sede.embrapa.br/pab/en/article/view/27449

## 4. IoT agrícola de baixo custo: ESP32, sensores, LoRa e MQTT

### 4.1 ★ KALAANY, Christa M. Al et al. The Potential of Low-Cost IoT-Enabled Agrometeorological Stations: A Systematic Review. Sensors, Basel, v. 25, n. 19, 6020, 2025. DOI: 10.3390/s25196020.

Revisão sistemática que identificou adoção disseminada do ESP32, por acessibilidade e modularidade, e uso crescente de LoRa e Wi-Fi. O LoRa permite comunicação de 2 a 10 km com consumo muito baixo, indicado como 10 a 50 mW; calibração, interoperabilidade e validação prolongada em campo seguem como desafios. Sustenta a arquitetura conceitual e suas limitações.
**Seção:** revisão e discussão da arquitetura.
**Verificação:** https://www.mdpi.com/1424-8220/25/19/6020/pdf

### 4.2 PASCOAL, David et al. Democratizing IoT for Smart Irrigation: A Cost-Effective DIY Solution Proposal Evaluated in an Actinidia Orchard. Algorithms, Basel, v. 18, n. 9, 563, 2025. DOI: 10.3390/a18090563.

Sensores de baixo custo gerenciados por ESP32, com armazenamento e apoio à decisão em planilha, testados de julho a setembro de 2021 em pomar comercial de kiwi de 2,4 hectares, com redução relatada de 62,50% nos períodos de irrigação sem déficit prejudicial. Nenhum custo total foi extraído com segurança; não atribuir valor monetário ao sistema a partir do resumo.
**Seção:** revisão, metodologia da arquitetura e discussão.
**Verificação:** https://www.mdpi.com/1999-4893/18/9/563

### 4.3 BORRERO, Juan D.; ZABALO, Alberto. An Autonomous Wireless Device for Real-Time Monitoring of Water Needs. Sensors, Basel, v. 20, n. 7, 2078, 2020. DOI: 10.3390/s20072078.

Nó sem fio BoXmote, com rede de sensores e LoRaWAN, otimizado para baixo consumo e autonomia. Na revisão de requisitos, dispositivos baratos, longa autonomia e alcance de até 10 a 40 km em zonas rurais aparecem como metas para pequenos produtores, e não como alcance medido do protótipo. Sustenta distribuir sensores pela área e discutir autonomia.
**Seção:** revisão e discussão.
**Verificação:** https://mdpi-res.com/d_attachment/sensors/sensors-20-02078/article_deploy/sensors-20-02078.pdf?version=1586264248

### 4.4 HAS, Mislav; KREKOVIĆ, Dora; KUŠEK, Mario; ŽARKO, Ivana Podnar. Efficient Data Management in Agricultural IoT: Compression, Security, and MQTT Protocol Analysis. Sensors, Basel, v. 24, n. 11, 3517, 2024. DOI: 10.3390/s24113517.

Analisa mensagens MQTT reais de estações agrícolas, com compressão, segurança e garantias de entrega; a combinação de Huffman e AES equilibrou segurança e eficiência. Sustenta o MQTT na camada gateway-nuvem, sem afirmar que ele seja o protocolo do enlace LoRa de longa distância.
**Seção:** metodologia da arquitetura e discussão.
**Verificação:** https://www.mdpi.com/1424-8220/24/11/3517

### 4.5 BOSCH SENSORTEC. BME280: Combined humidity and pressure sensor: Data sheet. Reutlingen: Bosch Sensortec, 2018. Documento BST-BME280-DS002-15, revisão 1.6. Disponível em: https://www.mouser.kr/datasheet/2/813/BST_BME280_DS002-2488527.pdf. Acesso em: 11 dez. 2026.

O BME280 mede umidade relativa, pressão e temperatura, de -40 °C a 85 °C, 0% a 100% de umidade e 300 a 1100 hPa, com interfaces I²C e SPI, tolerância de ±3% de umidade relativa e consumo de 3,6 µA a 1 Hz. São valores nominais do fabricante, e não validação de campo; o artigo deve prever abrigo, ventilação e calibração.
**Seção:** metodologia da arquitetura e limitações.
**Verificação:** datasheet do fabricante no endereço acima.

## 5. Clima do Ceará, Maciço de Baturité e agricultura familiar regional

### 5.1 INSTITUTO BRASILEIRO DE GEOGRAFIA E ESTATÍSTICA. Acarape (CE). Rio de Janeiro: IBGE, [s.d.]. Disponível em: https://www.ibge.gov.br/cidades-e-estados/ce/acarape.html. Acesso em: 11 dez. 2026.

População do Censo 2022 (14.027), área territorial atual (129,767 km²), densidade e IDHM, com as notas de fonte de cada indicador.
**Seção:** metodologia, caracterização da área.
**Verificação:** https://www.ibge.gov.br/cidades-e-estados/ce/acarape.html

### 5.2 ★ INSTITUTO DE PESQUISA E ESTRATÉGIA ECONÔMICA DO CEARÁ. Perfil básico municipal: Acarape. Fortaleza: IPECE, 2016. Disponível em: https://www.ipece.ce.gov.br/wp-content/uploads/sites/45/2018/09/Acarape_2016.pdf. Acesso em: 11 dez. 2026.

Altitude da sede (95 m), coordenadas, distância em linha reta a Fortaleza (56 km), clima tropical quente sub-úmido, pluviosidade de 1.061,9 mm, temperatura média de 26 °C a 28 °C e período chuvoso de janeiro a abril, com fontes declaradas FUNCEME/IPECE e IBGE/IPECE.
**Seção:** metodologia e revisão.
**Verificação:** https://www.ipece.ce.gov.br/wp-content/uploads/sites/45/2018/09/Acarape_2016.pdf

### 5.3 ★ FUNDAÇÃO CEARENSE DE METEOROLOGIA E RECURSOS HÍDRICOS. Prognóstico climático para o Ceará: trimestre fevereiro, março e abril de 2024. Fortaleza: FUNCEME, 2024. Disponível em: http://www.funceme.br/wp-content/uploads/2025/02/Prognostico-Ceara-FMA-2024.pdf. Acesso em: 11 dez. 2026.

Faixa normal de chuva de fevereiro a abril para o Maciço de Baturité (458,5 a 590,5 mm, base 1991-2020) e a variabilidade espacial e temporal da chuva no norte do Nordeste, com veranicos mais frequentes onde a climatologia é menor. Complemento da mesma instituição: a quadra chuvosa estadual vai de fevereiro a maio.
**Seção:** revisão e discussão.
**Verificação:** http://www.funceme.br/wp-content/uploads/2025/02/Prognostico-Ceara-FMA-2024.pdf e http://www.funceme.br/?p=14207

### 5.4 SANTOS, Francisco Leandro de Almeida; MEDEIROS, Ésulo Maia; SOUZA, Marcos José Nogueira de. Contexto hodroclimático do enclave úmido do Maciço de Baturité, Ceará: potencialidades e limitações ao uso da terra. Revista Geonorte, Manaus, edição especial 2, v. 2, n. 5, p. 1056-1065, 2012. DOI: [não confirmado].

O Maciço como enclave úmido de exceção nas caatingas semiáridas, chuvas de fevereiro a maio pela ZCIT com reforço orográfico, estiagem de junho a dezembro e os treze municípios da região, com Acarape como o mais próximo de Fortaleza. Conferir a grafia do título na versão final da revista antes de citar.
**Seção:** revisão.
**Verificação:** https://www.periodicos.ufam.edu.br/index.php/revista-geonorte/article/download/2562/2367/7374

### 5.5 LIMA JÚNIOR, Antonio Ferreira. Tendência dos índices de precipitação extrema na região do Maciço de Baturité, Ceará, Brasil. In: SIMPÓSIO BRASILEIRO DE CLIMATOLOGIA GEOGRÁFICA, 16., 2025, Crato. Anais [...]. Crato: URCA, 2025. p. 2824-2838. ISSN 2764-1805. Editora dos anais: [não confirmado].

Com dados diários FUNCEME de 1981 a 2023 e índices ETCCDI, tendência de chuvas extremas na porção serrana alta e aumento de dias secos consecutivos em municípios baixos vizinhos de Acarape. Fornece a altitude do posto de Acarape (84 m) e confirma o município na Região Pluviometricamente Homogênea do Maciço.
**Seção:** revisão e discussão.
**Verificação:** https://static.even3.com/anais/1133910.pdf?v=639030124490844725

### 5.6 SANTOS, Carlos Antonio Costa dos; MANZI, Antonio Ocimar. Eventos extremos de precipitação no estado do Ceará e suas relações com a temperatura dos oceanos tropicais. Revista Brasileira de Meteorologia, São José dos Campos, v. 26, n. 1, p. 157-165, 2011. DOI: 10.1590/S0102-77862011000100014.

Tendências de extremos de precipitação no Ceará (18 postos, 1971-2006, Mann-Kendall), com sinais de intensificação de secas associados a anomalias de temperatura da superfície do mar do Pacífico e do Atlântico. Base para a variabilidade interanual como pano de fundo da demanda hídrica.
**Seção:** revisão.
**Verificação:** https://www.scielo.br/j/rbmet/a/Cncqx6VcMcMhfjXwbfRwtWk/?format=html&lang=pt

### 5.7 SABINO, Maria Jordana Costa. A vulnerabilidade da agricultura familiar nos municípios do Ceará: o caso do maciço de Baturité. 2013. 134 f. Dissertação (Mestrado Acadêmico em Economia Rural), Centro de Ciências Agrárias, Universidade Federal do Ceará, Fortaleza, 2013. Disponível em: http://www.repositorio.ufc.br/handle/riufc/10107. Acesso em: 11 dez. 2026.

Vulnerabilidade média a alta da agricultura familiar no Território Rural Maciço de Baturité (índice médio de 0,632; apenas Pacoti com baixo índice entre os treze municípios). Justifica o recorte de pequena escala e a restrição de recursos do produtor local.
**Seção:** revisão e discussão.
**Verificação:** https://bdtd.ibict.br/vufind/Record/UFC-7_f45a002a77ca35e94f798a6ce0888296

## 6. Estresse hídrico e manejo de irrigação em pequena escala no semiárido

### 6.1 STEDUTO, Pasquale; HSIAO, Theodore C.; FERERES, Elias; RAES, Dirk. Crop yield response to water. Roma: FAO, 2012. (FAO Irrigation and Drainage Paper, 66). ISBN 978-92-5-107274-5. Número total de páginas: [não confirmado].

Relação entre déficit hídrico, redução de evapotranspiração e perda de produtividade, atualizando o antigo Paper 33, com ferramentas como o AquaCrop para estratégias sob escassez, incluindo irrigação deficitária. Liga o erro de estimativa da ET0 ao risco agronômico de estresse.
**Seção:** revisão e discussão.
**Verificação:** https://www.fao.org/4/i2800e/i2800e00.pdf

### 6.2 ★ SILVA, Aderaldo de Souza; MOURA, Magna Soelma Beserra de; BRITO, Luiza Teixeira de Lima. Irrigação de salvação em culturas de subsistência. In: BRITO, Luiza Teixeira de Lima; MOURA, Magna Soelma Beserra de; GAMA, G. F. B. (ed.). Potencialidades da água de chuva no Semiárido brasileiro. Petrolina: Embrapa Semiárido, 2007. cap. 8, p. 159-179.

Define a irrigação de salvação como lâmina aplicada nos veranicos para evitar estresse hídrico, no contexto de pequenas propriedades em equilíbrio precário, com apenas três em cada dez anos normais em chuva no semiárido, citando Porto et al. (1983). Ponte direta entre estimativa de demanda e decisão de irrigar com pouca água armazenada.
**Seção:** revisão e discussão.
**Verificação:** https://www.embrapa.br/en/busca-de-publicacoes/-/publicacao/158589/irrigacao-de-salvacao-em-culturas-de-subsistencia

### 6.3 BRITO, Luiza Teixeira de Lima; CAVALCANTI, Nilton de Brito; SILVA, Aderaldo de Souza; PEREIRA, Lúcio Alberto. Produtividade da água de chuva em culturas de subsistência no Semiárido pernambucano. Engenharia Agrícola, Jaboticabal, v. 32, n. 1, p. 102-109, jan./fev. 2012. DOI: 10.1590/S0100-69162012000100011.

Evidência experimental da Embrapa de que irrigação de salvação de 24 mm por aplicação após veranico superior a uma semana, associada a adubação orgânica, elevou a produtividade de feijão-caupi e milho, sendo ideal monitorar a umidade do solo para definir o momento de irrigar. Reforça a utilidade prática de uma estimativa diária de demanda acessível.
**Seção:** revisão e discussão.
**Verificação:** http://www.scielo.br/j/eagri/a/5hK9Ysx9WHzDxrymp8df6XJ/?format=html&lang=pt&ilang=pt_BR

### 6.4 COELHO, Eugenio Ferreira; SILVA, Tiberio Santos Martins da; PARIZOTTO, Ildos; SILVA, A. J. P. da. Resumo técnico: manejo de irrigação em agricultura familiar em condições de semiárido. In: INOVAGRI INTERNATIONAL MEETING, 3., 2015, Fortaleza. Anais [...]. Fortaleza: INI, 2015. Páginas: [não confirmado]. DOI: [não confirmado].

O manejo de irrigação na agricultura familiar não segue as recomendações da agricultura empresarial, por restrições estruturais e financeiras, e avalia alternativas de baixo custo para decidir o momento de irrigar, como método do tato e sensor Irrigas. Sustenta diretamente a premissa de sensores reduzidos e telemetria de baixo custo.
**Seção:** revisão e discussão.
**Verificação:** https://www.alice.cnptia.embrapa.br/alice/handle/doc/1025530

---

## Verificação das 9 referências da proposta original

Todas as 9 existem e os dados bibliográficos da proposta conferem. Nenhuma ficou sem verificação. Formas ABNT completas, com DOI quando confirmado:

1. ALLEN, Richard G.; PEREIRA, Luis S.; RAES, Dirk; SMITH, Martin. **Crop evapotranspiration: guidelines for computing crop water requirements**. Roma: Food and Agriculture Organization of the United Nations, 1998. 300 p. (FAO Irrigation and Drainage Paper, 56). ISBN 92-5-104219-5. Observação: uma bibliografia da FAO cita 299 p.; padronizar uma forma.
2. HARGREAVES, George H.; SAMANI, Zohrab A. Reference crop evapotranspiration from temperature. **Applied Engineering in Agriculture**, v. 1, n. 2, p. 96-99, 1985. DOI: 10.13031/2013.26773.
3. BREIMAN, Leo. Random Forests. **Machine Learning**, v. 45, n. 1, p. 5-32, 2001. DOI: 10.1023/A:1010933404324.
4. CHEN, Tianqi; GUESTRIN, Carlos. XGBoost: a scalable tree boosting system. In: ACM SIGKDD INTERNATIONAL CONFERENCE ON KNOWLEDGE DISCOVERY AND DATA MINING, 22., 2016, San Francisco. **Proceedings** [...]. New York: ACM, 2016. p. 785-794. DOI: 10.1145/2939672.2939785.
5. GIL, Antonio Carlos. **Como elaborar projetos de pesquisa**. 6. ed. São Paulo: Atlas, 2017.
6. HYNDMAN, Rob J.; ATHANASOPOULOS, George. **Forecasting: principles and practice**. 3. ed. Melbourne: OTexts, 2021.
7. LIAKOS, Konstantinos G.; BUSATO, Patrizia; MOSHOU, Dimitrios; PEARSON, Simon; BOCHTIS, Dionysis. Machine Learning in Agriculture: a review. **Sensors**, v. 18, n. 8, 2674, 2018. DOI: 10.3390/s18082674.
8. MARENGO, Jose A.; TORRES, Roger Rodrigues; ALVES, Lincoln Muniz. Drought in Northeast Brazil: past, present, and future. **Theoretical and Applied Climatology**, v. 129, n. 3-4, p. 1189-1200, 2017. DOI: 10.1007/s00704-016-1840-8.
9. WOLFERT, Sjaak; GE, Lan; VERDOUW, Cor; BOGAARDT, Marc-Jeroen. Big Data in Smart Farming: a review. **Agricultural Systems**, v. 153, p. 69-80, 2017. DOI: 10.1016/j.agsy.2017.01.023.

Nos artigos de periódico com DOI, o local de publicação foi omitido, conforme a prática atual da NBR 6023; manter esse padrão em toda a lista final para uniformidade.

## Lacunas e cuidados para a redação

1. **Sem estudo prévio em Acarape.** Não foi localizada referência verificada de ET0 com ML, calibração de HS ou irrigação conduzida no próprio município, nem série oficial pública de ET0 de Acarape. A evidência local mais próxima é a calibração estadual cearense de Lima Junior et al. (2016), sem Acarape entre as 12 cidades. Apresentar a ausência como justificativa do estudo, sem extrapolar resultados da serra alta ou de Petrolina para Acarape.
2. **NASA POWER sem validação local.** Não há validação específica para Acarape ou para o Maciço de Baturité. Tratar a base como fonte regional em grade: meteorologia MERRA-2 em 0,5° por 0,625° e radiação CERES podendo estar em 1° por 1°. Declarar a resolução de cada variável baixada, conforme os metadados da consulta, e não atribuir uma resolução única a todas.
3. **Vento e precipitação são os pontos fracos.** Temperatura, umidade e radiação concordam melhor com estações; vento e precipitação exigem cautela. Como o vento entra no FAO-56, parte da diferença entre alvo, HS e ML pode vir dele.
4. **Correção de viés exige observação local.** Rodrigues e Braga mostram melhora após correção local, mas sem estação de referência em Acarape a ausência de calibração local é limitação a declarar, e não detalhe menor.
5. **Ridge sem literatura forte em ET0.** Não apareceu estudo verificável comparando Ridge a RF e XGBoost nesse desenho; a literatura concentra-se em ANN, SVM, MARS, RF e XGBoost. Justificar o Ridge como baseline linear regularizado, e não como método consagrado na literatura de ET0.
6. **Custos monetários não confirmados.** Nenhum custo total de sistema IoT foi extraído com segurança, e não foram confirmados preços brasileiros atuais de ESP32, BME280, DHT22, módulo LoRa, gateway, painel, bateria e abrigo. Qualquer orçamento deve vir de levantamento próprio datado, com fornecedor, moeda e itens incluídos.
7. **DHT22 sem referência primária.** As especificações divulgadas para DHT22/AM2302 não foram confirmadas em datasheet oficial do fabricante nesta rodada. Se o sensor permanecer na arquitetura, acrescentar o datasheet da Aosong/ASAIR ou estudo de calibração, em vez de citar página comercial. O BME280 já tem datasheet verificado (item 4.5).
8. **Alcance LoRa depende do ambiente.** Os intervalos de 2 a 10 km e as metas de 10 a 40 km não garantem cobertura no relevo do Maciço. Vegetação, altura de antena, potência, fator de espalhamento, obstáculos e regulamentação brasileira precisam ser tratados antes de qualquer afirmação operacional.
9. **Arquitetura ESP32 permanece conceitual.** As referências mostram viabilidade em outros contextos, mas não substituem teste em Acarape, comparação com estação de referência, deriva de sensor, autonomia energética e perda de pacotes.
10. **Divergências de dados de Acarape.** Altitude da sede 95 m contra 84 m do posto FUNCEME, pontos distintos; área atual do IBGE 129,767 km² contra 155,7 km² do IPECE 2016, provavelmente revisão de malha territorial, usar o IBGE atual; período chuvoso janeiro a abril no IPECE contra quadra estadual fevereiro a maio na FUNCEME, adotar uma definição, declarar a fonte e mostrar a sazonalidade observada nos dados; pluviosidade média de 1.061,9 mm sem período declarado, e sem normal municipal oficial 1991-2020 localizada; classificação IPECE de tropical quente sub-úmido deve ser mantida, evitando chamar Acarape simplesmente de semiárido sem qualificar a borda baixa e sub-úmida do Maciço em contexto regional semiárido.
11. **Campos bibliográficos a completar antes da submissão.** DOI de Bellido-Jiménez et al. (2021), Shrestha et al. (2025) e Lima Júnior et al. (2024); DOI da Revista Geonorte (2012); editora dos anais de Lima Júnior (2025); páginas e DOI de Coelho et al. (2015); páginas totais do FAO Paper 66; cidades de periódicos marcadas como não confirmadas. Conferir no Crossref ou na página oficial do periódico.
12. **Revistas sem retorno nesta rodada.** Buscas por ML e ET0 no semiárido na Revista Brasileira de Engenharia Agrícola e Ambiental e na Irriga não retornaram artigo diretamente aproveitável e verificável; nenhuma referência dessas revistas foi incluída para não forçar encaixe. Achado adicional possível, não incluído: Moura et al. (2013), Revista Brasileira de Meteorologia, v. 28, n. 2, p. 181-191, com desempenho ótimo do HS em escalas pentadal a mensal em bacia experimental de Pernambuco, a verificar antes de usar.
