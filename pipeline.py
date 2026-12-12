#!/usr/bin/env python3
"""
Projeto Aplicado: ET0 com variáveis reduzidas em Acarape, CE.
Pipeline reproduzivel: NASA POWER (2015-2024) -> FAO-56 Penman-Monteith
(referência) e Hargreaves-Samani (baseline) -> Ridge / Random Forest / XGBoost
em dois cenários de sensores, com particao temporal estrita
(treino 2015-2022, teste 2023-2024).

Uso:
    .venv/bin/python pipeline.py            # baixa dados se necessario e executa tudo
    .venv/bin/python pipeline.py --force-download

Saidas: dados/, figuras/ (PNG 300 dpi), tabelas/ (CSV), resultados.md,
resumo.json. Textos das figuras em pt-BR, sem travessoes.
"""
import argparse
import json
import math
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.inspection import permutation_importance
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GridSearchCV, TimeSeriesSplit
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from xgboost import XGBRegressor

BASE = Path(__file__).resolve().parent
DADOS, FIGURAS, TABELAS = BASE / "dados", BASE / "figuras", BASE / "tabelas"
for d in (DADOS, FIGURAS, TABELAS):
    d.mkdir(parents=True, exist_ok=True)

LAT, LON = -4.225, -38.708
ALTITUDE_M = 95.0  # sede de Acarape; fonte IPECE/IBGE (ver README.md)
START, END = "20150101", "20241231"
PARAMS = ["T2M", "T2M_MAX", "T2M_MIN", "RH2M", "WS2M",
          "ALLSKY_SFC_SW_DWN", "PRECTOTCORR", "T2MDEW", "QV2M"]
SEED = 42

plt.rcParams.update({
    "figure.dpi": 150, "savefig.dpi": 300, "font.size": 10,
    "axes.titlesize": 11, "axes.labelsize": 10, "legend.fontsize": 9,
    "axes.grid": True, "grid.alpha": 0.3,
})
COR = {"fao": "#1b6ca8", "hs": "#c0392b", "c1": "#287233", "c2": "#7d3c98",
       "prec": "#5dade2", "ur": "#148f77", "temp": "#d35400"}


# ----------------------------------------------------------------------------
# 1. Download NASA POWER
# ----------------------------------------------------------------------------
def baixar_nasa_power(force=False):
    bruto_json = DADOS / "nasa_power_bruto.json"
    bruto_csv = DADOS / "nasa_power_bruto.csv"
    meta_path = DADOS / "nasa_power_metadados.json"
    url = ("https://power.larc.nasa.gov/api/temporal/daily/point"
           f"?parameters={','.join(PARAMS)}&community=AG"
           f"&longitude={LON}&latitude={LAT}&start={START}&end={END}&format=JSON")
    if force or not bruto_json.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "projeto-aplicado-et0/1.0"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            payload = resp.read()
        bruto_json.write_bytes(payload)
        meta = {
            "fonte": "NASA POWER, temporal daily point, community AG",
            "url": url, "latitude": LAT, "longitude": LON,
            "periodo": [START, END], "parametros": PARAMS,
            "baixado_em_utc": datetime.now(timezone.utc).isoformat(),
            "unidades": {
                "T2M/T2M_MAX/T2M_MIN/T2MDEW": "graus Celsius a 2 m",
                "RH2M": "% (umidade relativa média diária a 2 m)",
                "WS2M": "m/s (vento médio diário a 2 m)",
                "ALLSKY_SFC_SW_DWN": "MJ/m2/dia (radiação solar incidente, céu real)",
                "PRECTOTCORR": "mm/dia (precipitação corrigida)",
                "QV2M": "g/kg (umidade específica a 2 m)",
            },
            "fill_value": -999,
        }
        meta_path.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    data = json.loads(bruto_json.read_text(encoding="utf-8"))
    series = data["properties"]["parameter"]
    df = pd.DataFrame({p: pd.Series(series[p]) for p in PARAMS})
    df.index = pd.to_datetime(df.index, format="%Y%m%d")
    df = df.sort_index().rename_axis("data").reset_index()
    df.to_csv(bruto_csv, index=False)
    return df


# ----------------------------------------------------------------------------
# 2. Fisica FAO-56 (Allen et al., 1998). Equacoes citadas pelo numero do boletim.
# ----------------------------------------------------------------------------
def pressao_saturacao(t_c):
    """Eq. 11: pressão de saturacao de vapor e°(T), kPa."""
    return 0.6108 * np.exp(17.27 * t_c / (t_c + 237.3))


def radiacao_extraterrestre(lat_deg, doy):
    """Eqs. 21 a 24: Ra em MJ/m2/dia. J = dia do ano (1 a 365; 366 em bissexto
    e tratado como 365 no denominador, conforme a formulacao usual)."""
    phi = math.radians(lat_deg)
    j = np.minimum(np.asarray(doy, dtype=float), 365)
    dr = 1 + 0.033 * np.cos(2 * np.pi * j / 365)                    # Eq. 23
    decl = 0.409 * np.sin(2 * np.pi * j / 365 - 1.39)               # Eq. 24
    ws = np.arccos(np.clip(-np.tan(phi) * np.tan(decl), -1, 1))     # Eq. 25
    gsc = 0.0820  # MJ/m2/min, constante solar
    ra = (24 * 60 / np.pi) * gsc * dr * (
        ws * np.sin(phi) * np.sin(decl) + np.cos(phi) * np.cos(decl) * np.sin(ws))  # Eq. 21
    return ra


def et0_fao56(df, altitude_m=ALTITUDE_M, ea_modo="rh"):
    """ET0 diária FAO-56 Penman-Monteith (Eq. 6), mm/dia. G = 0 no passo diário.

    ea_modo='rh': ea = URmedia/100 * es (aproximação com a UR média diária,
    unica disponivel na série). ea_modo='orvalho': ea = e°(Tdew), usado apenas
    na análise de sensibilidade.
    Retorna DataFrame com todos os termos intermediários (auditoria)."""
    tmax, tmin = df["T2M_MAX"], df["T2M_MIN"]
    tmed = (tmax + tmin) / 2.0                       # convencao FAO-56
    # Eq. 7: pressão atmosférica pela altitude; Eq. 8: constante psicrometrica
    pressão = 101.3 * ((293 - 0.0065 * altitude_m) / 293) ** 5.26
    gama = 0.000665 * pressão
    # Eq. 13: declividade da curva de pressão de saturacao em Tmed
    delta = 4098 * pressao_saturacao(tmed) / (tmed + 237.3) ** 2
    # Eq. 12: es como média de e°(Tmax) e e°(Tmin)
    es = (pressao_saturacao(tmax) + pressao_saturacao(tmin)) / 2.0
    if ea_modo == "rh":
        ea = df["RH2M"] / 100.0 * es
    else:
        ea = pressao_saturacao(df["T2MDEW"])
    déficit = es - ea
    ra = radiacao_extraterrestre(LAT, df["data"].dt.day_of_year)
    rs = df["ALLSKY_SFC_SW_DWN"]                     # MJ/m2/dia, céu real
    rso = (0.75 + 2e-5 * altitude_m) * ra            # Eq. 37: céu limpo
    rns = (1 - 0.23) * rs                            # Eq. 38: albedo 0,23
    razao = np.clip(rs / rso, 0, 1)                  # FAO limita Rs/Rso a 1
    # Eq. 39: radiação liquida de onda longa (sigma = 4,903e-9 MJ/K4/m2/dia)
    rnl = (4.903e-9 * ((tmax + 273.16) ** 4 + (tmin + 273.16) ** 4) / 2.0
           * (0.34 - 0.14 * np.sqrt(np.maximum(ea, 0)))
           * (1.35 * razao - 0.35))
    rn = rns - rnl                                   # Eq. 40
    u2 = df["WS2M"]
    et0 = (0.408 * delta * rn
           + gama * 900 / (tmed + 273) * u2 * déficit) / (
           delta + gama * (1 + 0.34 * u2))          # Eq. 6, G = 0
    return pd.DataFrame({
        "tmed_fao": tmed, "pressao_kpa": pressão, "gama": gama, "delta": delta,
        "es_kpa": es, "ea_kpa": ea, "deficit_kpa": déficit, "ra_mj": ra,
        "rs_mj": rs, "rso_mj": rso, "rns_mj": rns, "rnl_mj": rnl, "rn_mj": rn,
        "et0_fao56": et0,
    }, index=df.index)


def et0_hargreaves_samani(df, ra_mj):
    """Hargreaves e Samani (1985): ET0 = 0,0023 (Tmed + 17,8) (Tmax-Tmin)^0,5 Ra,
    com Ra convertido para mm/dia pelo fator 0,408 (1/lambda). Tmed = média
    dos extremos, convencao classica da equação."""
    tmed = (df["T2M_MAX"] + df["T2M_MIN"]) / 2.0
    amplitude = (df["T2M_MAX"] - df["T2M_MIN"]).clip(lower=0)
    return 0.0023 * (tmed + 17.8) * np.sqrt(amplitude) * (0.408 * ra_mj)


# ----------------------------------------------------------------------------
# 3. Métricas e estacoes
# ----------------------------------------------------------------------------
def metricas(y, yhat):
    y, yhat = np.asarray(y, float), np.asarray(yhat, float)
    return {
        "n": len(y),
        "rmse": float(np.sqrt(mean_squared_error(y, yhat))),
        "mae": float(mean_absolute_error(y, yhat)),
        "r2": float(r2_score(y, yhat)),
        "mbe": float(np.mean(yhat - y)),  # positivo = superestima
    }


def estacao(mes):
    """Quadra chuvosa fev a mai; estação seca jun a dez; janeiro e transição
    (início das chuvas no Ceará) e e reportado separadamente, sem ser
    forcado em nenhum dos dois grupos."""
    if 2 <= mes <= 5:
        return "Quadra chuvosa (fev a mai)"
    if mes == 1:
        return "Janeiro (transição)"
    return "Estação seca (jun a dez)"


# ----------------------------------------------------------------------------
# 4. Modelos
# ----------------------------------------------------------------------------
def construir_modelos():
    """Grades pequenas, ajustadas só no treino com TimeSeriesSplit (5 cortes).
    Ridge com padronizacao dentro do pipeline (sem vazamento do teste)."""
    tscv = TimeSeriesSplit(n_splits=5)
    return {
        "Ridge": (Pipeline([("escala", StandardScaler()), ("modelo", Ridge())]),
                  {"modelo__alpha": [0.1, 1.0, 10.0, 100.0, 1000.0]}),
        "Random Forest": (
            RandomForestRegressor(n_estimators=500, n_jobs=-1, random_state=SEED),
            {"max_depth": [None, 10, 20], "min_samples_leaf": [1, 2, 5]}),
        "XGBoost": (
            XGBRegressor(n_estimators=600, learning_rate=0.05, subsample=0.9,
                         colsample_bytree=0.9, objective="reg:squarederror",
                         n_jobs=-1, random_state=SEED),
            {"max_depth": [3, 4, 6], "reg_lambda": [1.0, 5.0],
             "min_child_weight": [1, 3]}),
    }, tscv


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--force-download", action="store_true")
    args = ap.parse_args()

    bruto = baixar_nasa_power(force=args.force_download)
    df = bruto.copy()
    # Fill values da NASA POWER (-999) viram NaN; nada e imputado silenciosamente.
    for c in PARAMS:
        df[c] = df[c].replace(-999, np.nan)
    n_total = len(df)
    esperado = len(pd.date_range("2015-01-01", "2024-12-31", freq="D"))
    lacunas = {c: int(df[c].isna().sum()) for c in PARAMS}
    datas_faltantes = esperado - n_total
    print(f"Linhas: {n_total} (esperado {esperado}); lacunas por variável: {lacunas}")

    fis = et0_fao56(df)
    df = pd.concat([df, fis], axis=1)
    df["et0_hs"] = et0_hargreaves_samani(df, df["ra_mj"])
    df["amplitude_termica"] = df["T2M_MAX"] - df["T2M_MIN"]
    doy = np.minimum(df["data"].dt.day_of_year, 365)
    df["seno_dia_ano"] = np.sin(2 * np.pi * doy / 365)
    df["cosseno_dia_ano"] = np.cos(2 * np.pi * doy / 365)
    df["estacao"] = df["data"].dt.month.map(estacao)
    df["saldo_prec_et0"] = df["PRECTOTCORR"] - df["et0_fao56"]

    # Sensibilidade: altitude e modo de obter ea
    sens = []
    for alt in (0.0, 95.0, 200.0):
        e = et0_fao56(df, altitude_m=alt)["et0_fao56"]
        sens.append({"variante": f"altitude {alt:.0f} m",
                     "et0_media": e.mean(), "diferenca_vs_base": e.mean() - df["et0_fao56"].mean()})
    e_orv = et0_fao56(df, ea_modo="orvalho")["et0_fao56"]
    sens.append({"variante": "ea pelo ponto de orvalho (T2MDEW)",
                 "et0_media": e_orv.mean(),
                 "diferenca_vs_base": e_orv.mean() - df["et0_fao56"].mean(),
                 "rmse_vs_base": float(np.sqrt(np.mean((e_orv - df["et0_fao56"]) ** 2)))})
    sens_df = pd.DataFrame(sens)
    sens_df.to_csv(TABELAS / "sensibilidade_et0.csv", index=False)

    # Cenarios de sensores. Tmed do modelo e o T2M (média diária medida),
    # diferente da média dos extremos usada nas equacoes classicas.
    c1 = ["T2M_MIN", "T2M_MAX", "T2M", "amplitude_termica", "ra_mj",
          "seno_dia_ano", "cosseno_dia_ano"]
    for lag in (1, 2, 3):  # lags usam apenas passado: shift positivo
        df[f"T2M_lag{lag}"] = df["T2M"].shift(lag)
        df[f"RH2M_lag{lag}"] = df["RH2M"].shift(lag)
    c2 = c1 + ["RH2M"] + [f"{v}_lag{l}" for l in (1, 2, 3) for v in ("T2M", "RH2M")]
    rotulos = {"T2M_MIN": "Tmin", "T2M_MAX": "Tmax", "T2M": "Tmed",
               "amplitude_termica": "Amplitude térmica", "ra_mj": "Ra",
               "seno_dia_ano": "Seno do dia do ano",
               "cosseno_dia_ano": "Cosseno do dia do ano", "RH2M": "UR média"}
    for l in (1, 2, 3):
        rotulos[f"T2M_lag{l}"] = f"Tmed lag {l}d"
        rotulos[f"RH2M_lag{l}"] = f"UR lag {l}d"

    treino_mask = df["data"].dt.year.between(2015, 2022)
    teste_mask = df["data"].dt.year.between(2023, 2024)
    df["conjunto"] = np.where(treino_mask, "treino", np.where(teste_mask, "teste", ""))
    df.to_csv(DADOS / "dados_processados.csv", index=False)

    # Treino e avaliacao
    modelos_def, tscv = construir_modelos()
    linhas, linhas_sazonais, predicoes, ajustados, hiper = [], [], {}, {}, []
    for cenario, feats in (("C1 temperatura", c1), ("C2 temperatura e UR", c2)):
        tr = df[treino_mask].dropna(subset=feats + ["et0_fao56"])
        te = df[teste_mask].dropna(subset=feats + ["et0_fao56"])
        for nome, (modelo, grade) in modelos_def.items():
            busca = GridSearchCV(modelo, grade, cv=tscv,
                                 scoring="neg_root_mean_squared_error", n_jobs=-1)
            busca.fit(tr[feats], tr["et0_fao56"])
            pred = busca.predict(te[feats])
            chave = f"{cenario} | {nome}"
            predicoes[chave] = pd.Series(pred, index=te.index)
            ajustados[chave] = (busca.best_estimator_, feats, te)
            hiper.append({"cenario": cenario, "modelo": nome,
                          "melhores_parametros": json.dumps(
                              {k: str(v) for k, v in busca.best_params_.items()}),
                          "rmse_validacao_temporal": float(-busca.best_score_),
                          "n_treino": len(tr), "n_teste": len(te)})
            linhas.append({"cenario": cenario, "modelo": nome,
                           **metricas(te["et0_fao56"], pred)})
            tmp = te.assign(pred=pred)
            for est, grupo in tmp.groupby("estacao"):
                linhas_sazonais.append({"cenario": cenario, "modelo": nome,
                                        "estacao": est,
                                        **metricas(grupo["et0_fao56"], grupo["pred"])})
            print(chave, linhas[-1])

    # Baseline Hargreaves-Samani no mesmo teste
    te = df[teste_mask].dropna(subset=["et0_fao56", "et0_hs"])
    linhas.append({"cenario": "Baseline empírico", "modelo": "Hargreaves-Samani",
                   **metricas(te["et0_fao56"], te["et0_hs"])})
    for est, grupo in te.groupby("estacao"):
        linhas_sazonais.append({"cenario": "Baseline empírico",
                                "modelo": "Hargreaves-Samani", "estacao": est,
                                **metricas(grupo["et0_fao56"], grupo["et0_hs"])})

    res = pd.DataFrame(linhas).sort_values("rmse")
    res.to_csv(TABELAS / "metricas_teste.csv", index=False)
    saz = pd.DataFrame(linhas_sazonais)
    saz.to_csv(TABELAS / "metricas_sazonais_teste.csv", index=False)
    pd.DataFrame(hiper).to_csv(TABELAS / "hiperparametros.csv", index=False)

    pred_df = df.loc[teste_mask, ["data", "et0_fao56", "et0_hs", "estacao"]].copy()
    for chave, série in predicoes.items():
        pred_df[chave] = série
    pred_df.to_csv(DADOS / "predicoes_teste.csv", index=False)

    # Melhor modelo geral e melhor por cenario
    ml = res[res["cenario"] != "Baseline empírico"].reset_index(drop=True)
    melhor = ml.iloc[0]
    chave_melhor = f"{melhor['cenario']} | {melhor['modelo']}"
    melhores_cenario = {c: ml[ml["cenario"] == c].iloc[0] for c in
                        ("C1 temperatura", "C2 temperatura e UR")}

    # Importância por permutação no teste (melhor de cada cenario)
    importancias = {}
    for cenario, linha in melhores_cenario.items():
        chave = f"{cenario} | {linha['modelo']}"
        modelo, feats, te_c = ajustados[chave]
        imp = permutation_importance(modelo, te_c[feats], te_c["et0_fao56"],
                                     n_repeats=20, random_state=SEED, n_jobs=-1,
                                     scoring="neg_root_mean_squared_error")
        tab = pd.DataFrame({
            "variavel": [rotulos[f] for f in feats], "codigo": feats,
            "aumento_rmse_medio": imp.importances_mean,
            "aumento_rmse_dp": imp.importances_std,
        }).sort_values("aumento_rmse_medio", ascending=False)
        importancias[cenario] = tab
        nome_arq = "c1" if cenario.startswith("C1") else "c2"
        tab.to_csv(TABELAS / f"importancia_permutacao_{nome_arq}.csv", index=False)

    # Faixas de estresse: percentis definidos no TREINO, aplicados ao teste
    pct = df[treino_mask]["et0_fao56"].quantile([0.25, 0.5, 0.75, 0.9])
    def faixa_et0(v):
        if v < pct.iloc[0]:
            return "Baixa (abaixo do P25 do treino)"
        if v < pct.iloc[2]:
            return "Moderada (P25 a P75)"
        if v < pct.iloc[3]:
            return "Alta (P75 a P90)"
        return "Muito alta (acima do P90)"
    te2 = df[teste_mask].copy()
    te2["faixa_et0"] = te2["et0_fao56"].map(faixa_et0)
    ordem = ["Baixa (abaixo do P25 do treino)", "Moderada (P25 a P75)",
             "Alta (P75 a P90)", "Muito alta (acima do P90)"]
    freq = (te2.groupby("faixa_et0")
            .agg(dias=("et0_fao56", "size"), et0_media=("et0_fao56", "mean"),
                 prec_media=("PRECTOTCORR", "mean"),
                 saldo_medio=("saldo_prec_et0", "mean"),
                 dias_saldo_negativo=("saldo_prec_et0", lambda s: int((s < 0).sum())))
            .reindex(ordem))
    freq["percentual_dias"] = 100 * freq["dias"] / freq["dias"].sum()
    freq.to_csv(TABELAS / "faixas_estresse_teste.csv")
    saldo_mensal = (te2.set_index("data").resample("ME")
                    .agg(et0_total=("et0_fao56", "sum"),
                         prec_total=("PRECTOTCORR", "sum")))
    saldo_mensal["saldo"] = saldo_mensal["prec_total"] - saldo_mensal["et0_total"]
    saldo_mensal.to_csv(TABELAS / "balanco_mensal_teste.csv")

    # Climatologia mensal (2015 a 2024)
    clim = (df.groupby(df["data"].dt.month)
            .agg(et0_media=("et0_fao56", "mean"), et0_hs_media=("et0_hs", "mean"),
                 prec_media_diaria=("PRECTOTCORR", "mean"),
                 ur_media=("RH2M", "mean"), tmed_media=("T2M", "mean"),
                 rs_media=("rs_mj", "mean"), vento_medio=("WS2M", "mean")))
    clim.index.name = "mes"
    clim.to_csv(TABELAS / "climatologia_mensal.csv")

    figuras(df, pred_df, melhores_cenario, chave_melhor, importancias, clim)
    exemplo = exemplo_passo_a_passo(df)
    escrever_resultados(df, res, saz, hiper, importancias, freq, pct, clim,
                        sens_df, lacunas, n_total, esperado, datas_faltantes,
                        melhor, exemplo, saldo_mensal)
    resumo = {
        "n_dias": n_total, "esperado": esperado, "lacunas": lacunas,
        "et0_fao56": {"media": float(df["et0_fao56"].mean()),
                      "min": float(df["et0_fao56"].min()),
                      "max": float(df["et0_fao56"].max()),
                      "p1": float(df["et0_fao56"].quantile(0.01)),
                      "p99": float(df["et0_fao56"].quantile(0.99))},
        "melhor_modelo": chave_melhor,
        "metricas_teste": res.to_dict("records"),
    }
    (BASE / "resumo.json").write_text(json.dumps(resumo, indent=2, ensure_ascii=False),
                                      encoding="utf-8")
    print("Concluido. Melhor modelo:", chave_melhor)


def figuras(df, pred_df, melhores_cenario, chave_melhor, importancias, clim):
    meses_pt = ["jan", "fev", "mar", "abr", "mai", "jun",
                "jul", "ago", "set", "out", "nov", "dez"]

    # 1. Serie mensal FAO-56 vs Hargreaves-Samani, 2015 a 2024
    mensal = df.set_index("data").resample("ME")[["et0_fao56", "et0_hs"]].mean()
    fig, ax = plt.subplots(figsize=(10, 4.2))
    ax.plot(mensal.index, mensal["et0_fao56"], color=COR["fao"], lw=1.8,
            label="ET0 FAO-56 Penman-Monteith (referência)")
    ax.plot(mensal.index, mensal["et0_hs"], color=COR["hs"], lw=1.4, ls="--",
            label="ET0 Hargreaves-Samani")
    ax.axvspan(pd.Timestamp("2023-01-01"), pd.Timestamp("2024-12-31"),
               color="gray", alpha=0.12, label="Período de teste (2023 a 2024)")
    ax.set_ylabel("ET0 média mensal (mm/dia)")
    ax.set_title("ET0 mensal em Acarape, CE: FAO-56 e Hargreaves-Samani (2015 a 2024)")
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout(); fig.savefig(FIGURAS / "fig1_serie_mensal_et0.png"); plt.close(fig)

    # 2. Dispersao predito vs observado, melhor modelo de cada cenario
    fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), sharex=True, sharey=True)
    for ax, (cenario, linha) in zip(axes, melhores_cenario.items()):
        chave = f"{cenario} | {linha['modelo']}"
        cor = COR["c1"] if cenario.startswith("C1") else COR["c2"]
        ax.scatter(pred_df["et0_fao56"], pred_df[chave], s=8, alpha=0.45, color=cor)
        lim = [2, 8]
        ax.plot(lim, lim, color="black", lw=1, ls="--")
        ax.set_xlim(lim); ax.set_ylim(lim); ax.set_aspect("equal")
        ax.set_xlabel("ET0 FAO-56 observada (mm/dia)")
        ax.set_title(f"{cenario}\n{linha['modelo']}: RMSE {linha['rmse']:.3f} mm/dia, "
                     f"R2 {linha['r2']:.3f}")
    axes[0].set_ylabel("ET0 predita (mm/dia)")
    fig.suptitle("Predito e observado no teste (2023 a 2024)")
    fig.tight_layout(); fig.savefig(FIGURAS / "fig2_dispersao_melhores.png"); plt.close(fig)

    # 3. Resíduos por mês do melhor modelo geral e do baseline
    tmp = pred_df.copy()
    tmp["mes"] = tmp["data"].dt.month
    tmp["res_modelo"] = tmp[chave_melhor] - tmp["et0_fao56"]
    tmp["res_hs"] = tmp["et0_hs"] - tmp["et0_fao56"]
    fig, ax = plt.subplots(figsize=(10, 4.4))
    dados_box = [tmp.loc[tmp["mes"] == m, "res_modelo"] for m in range(1, 13)]
    ax.boxplot(dados_box, tick_labels=meses_pt, patch_artist=True,
               boxprops=dict(facecolor="#aed6f1", alpha=0.7),
               medianprops=dict(color="black"))
    medias_hs = tmp.groupby("mes")["res_hs"].mean()
    ax.plot(range(1, 13), medias_hs.values, color=COR["hs"], marker="o", lw=1.6,
            label="Viés médio mensal de Hargreaves-Samani")
    ax.axhline(0, color="black", lw=1)
    ax.set_ylabel("Residuo: predito menos observado (mm/dia)")
    ax.set_title(f"Resíduos mensais no teste: {chave_melhor} (caixas) e baseline (linha)")
    ax.legend(frameon=False)
    fig.tight_layout(); fig.savefig(FIGURAS / "fig3_residuos_mensais.png"); plt.close(fig)

    # 4. Importância por permutação do melhor cenario de cada tipo
    fig, axes = plt.subplots(1, 2, figsize=(11, 5), sharex=True)
    for ax, (cenario, tab) in zip(axes, importancias.items()):
        t = tab.sort_values("aumento_rmse_medio")
        cor = COR["c1"] if cenario.startswith("C1") else COR["c2"]
        ax.barh(t["variavel"], t["aumento_rmse_medio"],
                xerr=t["aumento_rmse_dp"], color=cor, alpha=0.8, error_kw=dict(lw=0.8))
        ax.set_title(cenario)
        ax.set_xlabel("Aumento do RMSE ao permutar (mm/dia)")
    fig.suptitle("Importância por permutação no teste (20 repetições)")
    fig.tight_layout(); fig.savefig(FIGURAS / "fig4_importancia_permutacao.png"); plt.close(fig)

    # 5. Climatologia mensal
    fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharex=True)
    x = clim.index.values
    ax = axes[0, 0]
    ax.plot(x, clim["et0_media"], marker="o", color=COR["fao"], label="FAO-56")
    ax.plot(x, clim["et0_hs_media"], marker="s", color=COR["hs"], ls="--",
            label="Hargreaves-Samani")
    ax.set_ylabel("ET0 (mm/dia)"); ax.set_title("ET0 média diária"); ax.legend(frameon=False)
    ax = axes[0, 1]
    ax.bar(x, clim["prec_media_diaria"] * 30.44, color=COR["prec"])
    ax.set_ylabel("Precipitação (mm/mês, aprox.)"); ax.set_title("Precipitação mensal aproximada")
    ax = axes[1, 0]
    ax.plot(x, clim["ur_media"], marker="o", color=COR["ur"])
    ax.set_ylabel("UR média (%)"); ax.set_title("Umidade relativa média")
    ax = axes[1, 1]
    ax.plot(x, clim["tmed_media"], marker="o", color=COR["temp"])
    ax.set_ylabel("Temperatura média (°C)"); ax.set_title("Temperatura média a 2 m")
    for ax in axes[1]:
        ax.set_xticks(x); ax.set_xticklabels(meses_pt)
    fig.suptitle("Climatologia mensal de Acarape, CE (NASA POWER, 2015 a 2024)")
    fig.tight_layout(); fig.savefig(FIGURAS / "fig5_climatologia_mensal.png"); plt.close(fig)

    # 6. Serie diária do teste: observado, melhor modelo e baseline (médias moveis 7d)
    fig, ax = plt.subplots(figsize=(10, 4.4))
    for col, rot, cor, ls in (("et0_fao56", "FAO-56 (referência)", COR["fao"], "-"),
                              (chave_melhor, chave_melhor, COR["c2"], "-"),
                              ("et0_hs", "Hargreaves-Samani", COR["hs"], "--")):
        série = pred_df.set_index("data")[col].rolling(7, center=True).mean()
        ax.plot(série.index, série.values, color=cor, ls=ls, lw=1.5, label=rot)
    ax.set_ylabel("ET0 (mm/dia), média móvel de 7 dias")
    ax.set_title("Serie diária no teste (2023 a 2024), suavizada em 7 dias")
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout(); fig.savefig(FIGURAS / "fig6_serie_teste.png"); plt.close(fig)


def exemplo_passo_a_passo(df):
    """Um dia do teste recalculado a mao a partir das formulas, para auditoria."""
    linha = df[df["data"] == "2024-10-15"].iloc[0]
    campos = ["data", "T2M_MAX", "T2M_MIN", "T2M", "RH2M", "WS2M", "rs_mj",
              "tmed_fao", "pressao_kpa", "gama", "delta", "es_kpa", "ea_kpa",
              "deficit_kpa", "ra_mj", "rso_mj", "rns_mj", "rnl_mj", "rn_mj",
              "et0_fao56", "et0_hs"]
    return {c: (str(linha[c].date()) if c == "data" else float(linha[c]))
            for c in campos}


def tabela_md(df_tab, fmt="{:.3f}"):
    cols = list(df_tab.columns)
    linhas = ["| " + " | ".join(cols) + " |",
              "|" + "---|" * len(cols)]
    for _, r in df_tab.iterrows():
        celulas = [fmt.format(v) if isinstance(v, (float, np.floating)) else str(v)
                   for v in r]
        linhas.append("| " + " | ".join(celulas) + " |")
    return "\n".join(linhas)


def escrever_resultados(df, res, saz, hiper, importancias, freq, pct, clim,
                        sens_df, lacunas, n_total, esperado, datas_faltantes,
                        melhor, exemplo, saldo_mensal):
    hs = res[res["modelo"] == "Hargreaves-Samani"].iloc[0]
    c1 = res[res["cenario"] == "C1 temperatura"].sort_values("rmse").iloc[0]
    c2 = res[res["cenario"] == "C2 temperatura e UR"].sort_values("rmse").iloc[0]
    ganho_c2_hs = 100 * (hs["rmse"] - c2["rmse"]) / hs["rmse"]
    ganho_c1_hs = 100 * (hs["rmse"] - c1["rmse"]) / hs["rmse"]
    ganho_ur = 100 * (c1["rmse"] - c2["rmse"]) / c1["rmse"]
    et0 = df["et0_fao56"]
    res_tab = res.copy()
    res_tab.columns = ["Cenário", "Modelo", "n teste", "RMSE", "MAE", "R2", "MBE"]
    saz_tab = saz.copy()
    saz_tab.columns = ["Cenário", "Modelo", "Estação", "n", "RMSE", "MAE", "R2", "MBE"]
    imp_c2 = importancias["C2 temperatura e UR"].head(6)
    imp_tab = imp_c2[["variavel", "aumento_rmse_medio", "aumento_rmse_dp"]].copy()
    imp_tab.columns = ["Variável", "Aumento médio do RMSE", "Desvio padrão"]
    freq_tab = freq.reset_index().rename(columns={
        "faixa_et0": "Faixa de ET0", "dias": "Dias", "et0_media": "ET0 média",
        "prec_media": "Precip. média diária", "saldo_medio": "Saldo médio diário",
        "dias_saldo_negativo": "Dias com saldo negativo",
        "percentual_dias": "% dos dias"})
    clim_tab = clim.reset_index().rename(columns={
        "mes": "Mês", "et0_media": "ET0 FAO", "et0_hs_media": "ET0 HS",
        "prec_media_diaria": "Precip. mm/dia", "ur_media": "UR %",
        "tmed_media": "Tmed C", "rs_media": "Rs MJ/m2/dia",
        "vento_medio": "Vento m/s"})
    sens_tab = sens_df.rename(columns={"variante": "Variante",
                                       "et0_media": "ET0 média",
                                       "diferenca_vs_base": "Diferença vs base",
                                       "rmse_vs_base": "RMSE vs base"})
    hiper_tab = pd.DataFrame(hiper).rename(columns={
        "cenario": "Cenário", "modelo": "Modelo",
        "melhores_parametros": "Parâmetros escolhidos",
        "rmse_validacao_temporal": "RMSE validação temporal",
        "n_treino": "n treino", "n_teste": "n teste"})
    ex = exemplo
    texto = f"""# Resultados do experimento: ET0 com variáveis reduzidas em Acarape, CE

Gerado automaticamente por `pipeline.py`. Período: 2015 a 2024 (NASA POWER).
Treino: 2015 a 2022. Teste: 2023 a 2024. Alvo: ET0 diária FAO-56
Penman-Monteith calculada dos próprios dados NASA POWER (referência
computacional, não medição de campo; ver limitações no README.md).

## Verificações dos dados

- Dias na série: {n_total} (esperado {esperado} de 2015-01-01 a 2024-12-31;
  datas faltantes: {datas_faltantes}).
- Valores de preenchimento (-999) por variável após conversão para NaN: {lacunas}.
- ET0 FAO-56 em toda a série: média {et0.mean():.2f} mm/dia, mínimo
  {et0.min():.2f}, máximo {et0.max():.2f}, percentis 1 e 99 em
  {et0.quantile(0.01):.2f} e {et0.quantile(0.99):.2f} mm/dia. A faixa é
  compatível com o esperado para o semiárido cearense (cerca de 2 a 7 mm/dia
  na maior parte dos dias).

## Métricas no teste (2023 a 2024), ordenadas por RMSE

Unidades em mm/dia. MBE positivo indica superestimativa média.

{tabela_md(res_tab)}

## Leitura dos números principais

- Melhor modelo geral: {melhor['cenario']} com {melhor['modelo']}
  (RMSE {melhor['rmse']:.3f} mm/dia, MAE {melhor['mae']:.3f}, R2 {melhor['r2']:.3f},
  MBE {melhor['mbe']:+.3f}).
- Melhor do Cenário 1 (só temperatura e variáveis determinísticas):
  {c1['modelo']}, RMSE {c1['rmse']:.3f} mm/dia, o que corresponde a uma
  redução de {ganho_c1_hs:.1f}% no RMSE em relação a Hargreaves-Samani
  (RMSE {hs['rmse']:.3f} mm/dia, MBE {hs['mbe']:+.3f}).
- Melhor do Cenário 2 (com umidade relativa e lags): {c2['modelo']},
  RMSE {c2['rmse']:.3f} mm/dia, redução de {ganho_c2_hs:.1f}% frente a
  Hargreaves-Samani e de {ganho_ur:.1f}% frente ao melhor do Cenário 1.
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

{tabela_md(saz_tab)}

## Hiperparâmetros escolhidos (validação temporal só no treino)

{tabela_md(hiper_tab)}

## Importância de variáveis (permutação no teste)

Melhor modelo do Cenário 2, seis variáveis de maior impacto. O valor e o
aumento médio do RMSE quando a variável e embaralhada (20 repetições).
Tabelas completas dos dois cenários em `tabelas/importancia_permutacao_*.csv`
e figura `figuras/fig4_importancia_permutacao.png`.

{tabela_md(imp_tab)}

## Faixas de demanda e estresse hídrico no teste

Faixas definidas pelos percentis da ET0 do período de treino
(P25 = {pct.iloc[0]:.2f}, P50 = {pct.iloc[1]:.2f}, P75 = {pct.iloc[2]:.2f},
P90 = {pct.iloc[3]:.2f} mm/dia) e aplicadas aos dias de 2023 a 2024.
Saldo diário = precipitação menos ET0 (mm/dia), sem considerar solo,
escoamento nem irrigação: e um indicador atmosférico, não um balanço
hídrico da cultura.

{tabela_md(freq_tab)}

Balanço mensal do teste (totais em mm) em `tabelas/balanco_mensal_teste.csv`.
Resumo: em {int((saldo_mensal['saldo'] < 0).sum())} dos {len(saldo_mensal)}
meses do teste o saldo precipitação menos ET0 foi negativo; o saldo
acumulado dos dois anos foi de {saldo_mensal['saldo'].sum():.0f} mm
(precipitação total {saldo_mensal['prec_total'].sum():.0f} mm contra ET0
acumulada de {saldo_mensal['et0_total'].sum():.0f} mm).

## Climatologia mensal (2015 a 2024)

{tabela_md(clim_tab)}

## Sensibilidade do cálculo FAO-56

{tabela_md(sens_tab)}

A altitude adotada foi 95 m (sede de Acarape, IPECE/IBGE). Variar a altitude
entre 0 e 200 m muda a ET0 média em poucos centésimos de mm/dia, porque a
altitude afeta apenas a pressão atmosférica e a radiação de céu limpo.
A variante com ea obtido do ponto de orvalho mostra o efeito da aproximação
de usar a umidade relativa média diária: ela deve ser citada como fonte de
incerteza do alvo de referência.

## Exemplo auditável de um dia (15/10/2024, estação seca)

Entradas NASA POWER: Tmax {ex['T2M_MAX']:.2f} C, Tmin {ex['T2M_MIN']:.2f} C,
Tmed medida {ex['T2M']:.2f} C, UR média {ex['RH2M']:.1f}%, vento a 2 m
{ex['WS2M']:.2f} m/s, Rs {ex['rs_mj']:.2f} MJ/m2/dia.

1. Tmed FAO (média dos extremos): {ex['tmed_fao']:.2f} C.
2. Pressao atmosférica a 95 m (Eq. 7): {ex['pressao_kpa']:.3f} kPa;
   gama (Eq. 8): {ex['gama']:.5f} kPa/C.
3. Delta (Eq. 13): {ex['delta']:.4f} kPa/C.
4. es (Eq. 12): {ex['es_kpa']:.3f} kPa; ea = UR/100 x es: {ex['ea_kpa']:.3f} kPa;
   déficit: {ex['deficit_kpa']:.3f} kPa.
5. Ra (Eqs. 21 a 25, latitude -4,225): {ex['ra_mj']:.2f} MJ/m2/dia;
   Rso (Eq. 37): {ex['rso_mj']:.2f}; Rns (Eq. 38): {ex['rns_mj']:.2f};
   Rnl (Eq. 39): {ex['rnl_mj']:.2f}; Rn (Eq. 40): {ex['rn_mj']:.2f} MJ/m2/dia.
6. ET0 FAO-56 (Eq. 6, G = 0): {ex['et0_fao56']:.3f} mm/dia.
   No mesmo dia, Hargreaves-Samani estima {ex['et0_hs']:.3f} mm/dia.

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
"""
    (BASE / "resultados.md").write_text(texto, encoding="utf-8")


if __name__ == "__main__":
    main()
