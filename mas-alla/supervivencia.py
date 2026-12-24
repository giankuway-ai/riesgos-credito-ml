"""Supervivencia: cuándo cae cada cliente. Código del tema extra del módulo Provisiones.

Cartera simulada: no son datos de ningún banco.
Uso: uv run --with lifelines,statsmodels python supervivencia.py
"""
# %% km
import numpy as np
import pandas as pd

def kaplan_meier(tiempo, cayo, peso=None):
    d = pd.DataFrame({"t": tiempo, "cayo": cayo, "n": 1 if peso is None else peso})
    d["caen"] = d.n * d.cayo
    tabla = d.groupby("t")[["n", "caen"]].sum()
    tabla["en_riesgo"] = tabla.n[::-1].cumsum()[::-1]      # los que llegan vivos y visibles a t
    tabla["hazard"] = tabla.caen / tabla.en_riesgo
    tabla["S"] = (1 - tabla.hazard).cumprod()
    return tabla[["en_riesgo", "caen", "hazard", "S"]]

mes  = [2, 3, 4, 4, 5, 6, 7, 8, 8, 8]
cayo = [1, 0, 1, 0, 1, 0, 1, 0, 0, 0]
print(kaplan_meier(mes, cayo).round(4))

# %% clase5
# B12 de la clase 5, por cada 100 000 clientes: (mes, cayó, cuántos)
b12 = pd.DataFrame([(1, 1, 12520), (1, 0, 900),
                    (2, 1, 9155),  (2, 0, 745),
                    (3, 1, 6755),  (3, 0, 69925)], columns=["mes", "cayo", "n"])
print(kaplan_meier(b12.mes, b12.cayo, b12.n).round(4))

# %% datos
rng = np.random.default_rng(2026)
n, plazo = 8000, 36
x = pd.DataFrame({
    "cuota_ing": rng.normal(0.30, 0.08, n).clip(0.08, 0.60),   # cuota entre ingreso
    "atraso":    rng.binomial(1, 0.30, n),                     # se atrasó antes de este crédito
    "nuevo":     rng.binomial(1, 0.25, n)})                    # sin historial en el banco

meses = np.arange(1, plazo + 1)
base = -6.0 + 1.3 * (meses / 12) * np.exp(1 - meses / 12)      # sube hasta el mes 12 y luego baja
efecto = 4.0 * (x.cuota_ing - 0.30) + 1.0 * x.atraso + 0.5 * x.nuevo
h_real = 1 / (1 + np.exp(-(base + efecto.to_numpy()[:, None])))  # una fila por crédito, una columna por mes

def primer_mes(prob):
    ocurre = rng.random((n, plazo)) < prob
    return np.where(ocurre.any(axis=1), ocurre.argmax(axis=1) + 1, 999)

t_default, t_cancela = primer_mes(h_real), primer_mes(0.012)
visible = rng.integers(1, plazo + 1, n)          # meses desde el desembolso hasta hoy

d = x.assign(mes=np.minimum.reduce([t_default, t_cancela, visible]))
d["cayo"] = (t_default <= np.minimum(t_cancela, visible)).astype(int)
print(d.head().round(3).to_string())
print(f"\ncréditos: {n}   defaults vistos: {d.cayo.sum()}   censurados: {(1 - d.cayo).mean():.1%}")

# %% ingenuos
H = 24
real = (1 - (1 - h_real[:, :H]).prod(axis=1)).mean()
todos = ((d.cayo == 1) & (d.mes <= H)).mean()
cerrados = d[(d.mes >= H) | (d.cayo == 1)]
solo_cerrados = ((cerrados.cayo == 1) & (cerrados.mes <= H)).mean()
km = kaplan_meier(d.mes, d.cayo)
print(f"verdad de la simulación              {real:.1%}")
print(f"contar los no caídos como buenos     {todos:.1%}")
print(f"botar los que no llegaron a {H}       {solo_cerrados:.1%}")
print(f"Kaplan-Meier                         {1 - km.S[H]:.1%}")

# %% persona_mes
prueba = d.sample(frac=0.30, random_state=1).index
entrena = d.drop(prueba)

def a_meses(d):
    """Una fila por cada mes que el crédito estuvo vivo y a la vista."""
    largo = d.loc[d.index.repeat(d.mes)].copy()
    largo["m"] = largo.groupby(level=0).cumcount() + 1
    largo["cae"] = ((largo.m == largo.mes) & (largo.cayo == 1)).astype(int)
    largo["trim"] = (largo.m - 1) // 3 + 1
    return largo

largo = a_meses(entrena)
print(len(entrena), "créditos ->", len(largo), "filas;", largo.cae.sum(), "defaults")
print(largo.loc[largo.index[largo.cae == 1][0], ["cuota_ing", "atraso", "nuevo", "m", "trim", "cae"]].round(3).to_string())

# %% logistica
import statsmodels.formula.api as smf

modelo = smf.logit("cae ~ 0 + C(trim) + cuota_ing + atraso + nuevo", largo).fit(disp=0)
ver = pd.DataFrame({"real": [4.0, 1.0, 0.5], "estimado": modelo.params[-3:], "error_est": modelo.bse[-3:]})
ver["odds_ratio"] = np.exp(ver.estimado)
print(ver.round(3))

# %% cox
from lifelines import CoxPHFitter

cox = CoxPHFitter().fit(entrena, "mes", "cayo")
print(cox.summary[["coef", "se(coef)", "exp(coef)"]].round(3))

# %% proporcional
from lifelines.statistics import proportional_hazard_test

print(proportional_hazard_test(cox, entrena, time_transform="rank").summary.round(3))

# %% curvas
def curva(cliente):
    """Hazard mes a mes de cada cliente, con el modelo logístico."""
    f = cliente.loc[cliente.index.repeat(plazo)].copy()
    f["trim"] = np.tile((meses - 1) // 3 + 1, len(cliente))
    return modelo.predict(f).to_numpy().reshape(len(cliente), plazo)

dos = pd.DataFrame({"cuota_ing": [0.22, 0.42], "atraso": [0, 1], "nuevo": [0, 1]}, index=["A", "B"])
h = curva(dos)
S = (1 - h).cumprod(axis=1)
marginal = h * np.hstack([np.ones((2, 1)), S[:, :-1]])      # h_t por S_{t-1}, como en la clase 5
for i, c in enumerate(dos.index):
    print(c, "PD 12 meses", f"{1 - S[i, 11]:.2%}", "  PD de vida", f"{1 - S[i, -1]:.2%}")

# %% ecl
monto, tem, LGD = 10_000, 0.02, 0.45
cuota = monto * tem / (1 - (1 + tem) ** -plazo)
EAD = monto * (1 + tem) ** (meses - 1) - cuota * ((1 + tem) ** (meses - 1) - 1) / tem   # saldo al iniciar cada mes
perdida = marginal * LGD * EAD / (1 + tem) ** meses
for i, c in enumerate(dos.index):
    print(c, f"ECL 12 meses S/ {perdida[i, :12].sum():.0f}   ECL de vida S/ {perdida[i].sum():.0f}")

# %% validar
from lifelines.utils import concordance_index

val = d.loc[prueba]
pd24 = 1 - (1 - curva(val)[:, :H]).prod(axis=1)
print("C de Harrell:", round(concordance_index(val.mes, -pd24, val.cayo), 3), "\n")

grupo = pd.qcut(pd24, 5, labels=[1, 2, 3, 4, 5])
real24 = 1 - (1 - h_real[prueba][:, :H]).prod(axis=1)
filas = [(g, pd24[grupo == g].mean(), 1 - kaplan_meier(v.mes, v.cayo).S.loc[:H].iloc[-1], real24[grupo == g].mean())
         for g, v in val.groupby(grupo, observed=True)]
print(pd.DataFrame(filas, columns=["quintil", "modelo", "observado_KM", "verdad"]).round(3).to_string(index=False))

# %% competencia
sale = kaplan_meier(d.mes, d.cayo)
cancela = ((t_cancela < t_default) & (t_cancela <= visible)).astype(int)
hc = kaplan_meier(d.mes, cancela).hazard
sigue = ((1 - sale.hazard) * (1 - hc)).cumprod().shift(fill_value=1)    # ni cayó ni canceló
print(f"a {plazo} meses, 1 - S (como si nadie cancelara):  {1 - sale.S.iloc[-1]:.1%}")
print(f"a {plazo} meses, los que de verdad llegan a caer:  {(sale.hazard * sigue).sum():.1%}")

# %% bellini
mes  = [3, 3, 6, 5, 1, 7, 3, 4, 2, 6, 8, 8]
cayo = [0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0]
t12 = kaplan_meier(mes, cayo)
print(t12[t12.caen > 0].round(3))
