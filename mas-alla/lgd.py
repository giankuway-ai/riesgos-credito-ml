"""Regresión para la LGD: cuánto se pierde, según cada crédito. Código del tema extra del módulo Provisiones.

Cartera simulada: no son datos de ningún banco.
Uso: uv run --with statsmodels python lgd.py
"""
# %% clase7
import numpy as np
import pandas as pd

def severidad(ltv):
    """Recta de la clase 7: plana hasta un LTV de 39% y luego sube."""
    return 0.0756 + 0.5668 * np.maximum(0, ltv - 0.39)

p_cura, lgd_cura = 0.5167, 0.0519
print("tramo 70-85%, con la tabla: ", f"{p_cura * lgd_cura + (1 - p_cura) * 0.2887:.2%}")
print("LTV 69%, con la recta:      ", f"{p_cura * lgd_cura + (1 - p_cura) * severidad(0.69):.2%}")

# %% datos
rng = np.random.default_rng(2026)
n = 4000
d = pd.DataFrame({"ltv": rng.beta(4, 3, n) * 1.1 + 0.05,       # deuda entre garantía
                  "formal": rng.binomial(1, 0.6, n)})          # ingreso formal
p_cero = 1 / (1 + np.exp(-(-0.6 + 1.1 * d.formal)))            # se cura y no se pierde nada
media, phi = severidad(d.ltv), 4.0                             # la severidad es la recta de la clase 7
d["real"] = (1 - p_cero) * media                               # LGD esperada de cada crédito: la verdad
d["lgd"] = np.where(rng.random(n) < p_cero, 0, rng.beta(media * phi, (1 - media) * phi).clip(1e-4, 1 - 1e-4))
prueba = d.sample(frac=0.30, random_state=1).index
entrena, val = d.drop(prueba), d.loc[prueba]
print(d.describe().loc[["mean", "50%", "max"]].round(3).to_string())
print(f"\npierden cero: {(d.lgd == 0).mean():.1%}   pierden más de 50%: {(d.lgd > 0.5).mean():.1%}")

# %% lineal
import statsmodels.api as sm
import statsmodels.formula.api as smf

lineal = smf.ols("lgd ~ ltv + formal", entrena).fit()
print(lineal.params.round(3).to_string())
print(f"R2 {lineal.rsquared:.1%}   predicción más baja {lineal.predict(d).min():.1%}")

# %% beta
from statsmodels.othermod.betareg import BetaModel

for eps in (0.01, 0.001, 0.0001):
    y = entrena.lgd.clip(eps, 1 - eps)                         # la beta no admite ceros: se cambian por eps
    b = BetaModel.from_formula("y ~ ltv + formal", entrena.assign(y=y)).fit(disp=0)
    print(f"ceros cambiados por {eps:<7} LGD media predicha {b.predict(val).mean():.1%}")
print(f"LGD media observada {val.lgd.mean():.1%}   verdadera {val.real.mean():.1%}")

# %% dos_partes
pierde = smf.logit("pierde ~ ltv + formal", entrena.assign(pierde=(entrena.lgd > 0).astype(int))).fit(disp=0)
cuanto = BetaModel.from_formula("lgd ~ ltv + formal", entrena[entrena.lgd > 0]).fit(disp=0)
print("¿pierde algo?  ", pierde.params.round(2).to_dict())
print("si pierde, ¿cuánto?", cuanto.params.round(2).to_dict())

def dos_partes(x):
    return pierde.predict(x) * cuanto.predict(x)

# %% fraccional
fracc = smf.glm("lgd ~ ltv + formal", entrena, family=sm.families.Binomial()).fit(cov_type="HC1")
print(fracc.params.round(3).to_string())

# %% comparar
pred = pd.DataFrame({"promedio": entrena.lgd.mean(), "lineal": lineal.predict(val),
                     "fraccional": fracc.predict(val), "dos partes": dos_partes(val)}, index=val.index)
tramo = pd.cut(val.ltv, [0, .5, .7, .85, 1.2], labels=["<50%", "50-70%", "70-85%", ">85%"])
tabla = pred.assign(observada=val.lgd, verdad=val.real).groupby(tramo, observed=True).mean()
print((100 * tabla).round(1).to_string())

# %% error
print("raíz del error cuadrático medio, en puntos de LGD")
r = pd.DataFrame({"contra lo observado": [((pred[c] - val.lgd) ** 2).mean() ** .5 for c in pred],
                  "contra la verdad": [((pred[c] - val.real) ** 2).mean() ** .5 for c in pred]}, index=pred.columns)
print((100 * r).round(1).to_string())

# %% cliente
c = pd.DataFrame({"ltv": [0.80, 0.80], "formal": [1, 0]}, index=["con ingreso formal", "sin ingreso formal"])
print(pd.DataFrame({"P(pierde)": pierde.predict(c), "severidad": cuanto.predict(c), "LGD": dos_partes(c)}).round(3).to_string())

# %% caida
for baja in (0, 0.10, 0.20):
    x = val.assign(ltv=val.ltv / (1 - baja))                   # si la garantía vale menos, el LTV sube
    dentro = (x.ltv <= entrena.ltv.max()).mean()
    print(f"garantías {-baja:>4.0%}:  LGD media {dos_partes(x).mean():.1%}   créditos dentro del LTV visto {dentro:.0%}")

# %% ejercicio
print("dos partes a mano:", round(0.45 * 0.32, 3), " ECL:", round(0.04 * 0.45 * 0.32 * 20000, 1))
