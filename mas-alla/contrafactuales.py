"""Explicaciones contrafactuales: qué tendría que cambiar para que lo aprueben. Tema extra del módulo Proyecto.

Clientes simulados: no son datos de ningún banco.
Uso: uv run --with lightgbm,scikit-learn,pandas python contrafactuales.py
"""
# %% clase3
import numpy as np
import pandas as pd

logis = lambda z: 1 / (1 + np.exp(-z))
logit = lambda p: np.log(p / (1 - p))
b0, b_bancos, b_atraso = -2.8869, -0.8755, -0.9354             # clase 3, en WOE

z = b0 + b_bancos * -0.5 + b_atraso * -0.5
corte = 0.08
falta = z - logit(corte)                                       # cuánto debe bajar el puntaje
print(f"PD hoy {logis(z):.1%}   puntaje {z:.3f}   corte {logit(corte):.3f}   falta bajar {falta:.3f}")
print(f"solo con bancos: WOE de -0.5 a {-0.5 + falta / -b_bancos:.3f}")
print(f"solo con atraso: WOE de -0.5 a {-0.5 + falta / -b_atraso:.3f}")

# %% datos
rng = np.random.default_rng(2026)
n = 20000
apuro = rng.normal(0, 1, n)                                    # apuro económico: causa todo y nadie lo registra
d = pd.DataFrame({
    "bancos": rng.poisson(np.exp(0.6 + 0.35 * apuro)).clip(0, 9),            # bancos en los que debe
    "atraso": (rng.gamma(1.2, 8, n) * np.exp(0.7 * apuro)).clip(0, 90).round(),   # atraso máximo, 12 meses
    "cuota_ing": (rng.normal(0.28, 0.08, n) + 0.03 * apuro).clip(0.05, 0.70).round(2),
    "edad": rng.integers(21, 70, n)})
def pd_real(x, apuro):                                         # la cuota y el atraso cuentan; los bancos, por sí solos, no
    return logis(-3.4 + 0.9 * apuro + 5.0 * (x.cuota_ing - 0.28) + 0.015 * x.atraso - 0.01 * (x.edad - 40))
d["cae"] = rng.binomial(1, pd_real(d, apuro))
print(d.groupby(d.bancos.clip(upper=5)).agg(clientes=("cae", "size"), cae=("cae", "mean")).round(3).T.to_string())

# %% modelo
from lightgbm import LGBMClassifier
from sklearn.metrics import roc_auc_score

cols = ["bancos", "atraso", "cuota_ing", "edad"]
prueba = d.sample(frac=0.30, random_state=1).index
entrena = d.drop(prueba)
def entrenar(datos):
    return LGBMClassifier(n_estimators=150, learning_rate=0.04, max_depth=3, min_child_samples=200,
                          monotone_constraints=[1, 1, 1, 0], random_state=1, n_jobs=1, verbose=-1).fit(datos[cols], datos.cae)
modelo = entrenar(entrena)
PD = lambda x, m=modelo: m.predict_proba(x[cols])[:, 1]
print(f"Gini en prueba {2 * roc_auc_score(d.cae[prueba], PD(d.loc[prueba])) - 1:.1%}   PD media {PD(d.loc[prueba]).mean():.1%}   default {d.cae[prueba].mean():.1%}")

# %% buscar
from itertools import product

def contrafactuales(cliente, corte, m=None):
    """Prueba cambios posibles y devuelve los que bajan la PD del corte, del más fácil al más difícil."""
    op = {"bancos": range(0, int(cliente.bancos) + 1),                         # solo puede bajar
          "atraso": [a for a in (0, 5, 10, 15, 20, 30, 45, 60) if a < cliente.atraso] + [cliente.atraso],
          "cuota_ing": [c for c in np.arange(0.10, 0.71, 0.02).round(2) if c < cliente.cuota_ing] + [cliente.cuota_ing],
          "edad": [cliente.edad]}                                              # no se puede pedir otra edad
    x = pd.DataFrame(product(*op.values()), columns=cols)
    x["PD"] = PD(x, m or modelo)
    dif = (x[cols] - cliente[cols].astype(float)).abs()
    x["cambian"] = (dif > 0).sum(axis=1)
    x["esfuerzo"] = (dif[cols[:3]] / entrena[cols[:3]].std()).sum(axis=1)      # en desviaciones típicas
    return x[x.PD <= corte].sort_values(["esfuerzo", "cambian"])

corte = 0.08
cliente = pd.Series({"bancos": 4, "atraso": 25, "cuota_ing": 0.36, "edad": 34})
print("PD hoy:", f"{PD(cliente.to_frame().T)[0]:.1%}")
cf = contrafactuales(cliente, corte)
print(len(cf), "combinaciones pasan el corte; las cinco más fáciles:")
print(cf.head(5).round(3).to_string(index=False))

# %% opciones
def opcion(nombre, filtro):
    v = cf[filtro(cf)]
    if v.empty: print(f"{nombre:26s} no alcanza por sí solo"); return None
    f = v.iloc[0]
    print(f"{nombre:26s} bancos {f.bancos:.0f}, atraso {f.atraso:.0f}, cuota/ingreso {f.cuota_ing:.2f} -> PD {f.PD:.1%}")
    return f

igual = lambda x, c: x[c] == cliente[c]
print(f"{'hoy':26s} bancos 4, atraso 25, cuota/ingreso 0.36")
solo_cuota  = opcion("solo pedir menos", lambda x: igual(x, "bancos") & igual(x, "atraso"))
solo_bancos = opcion("solo cerrar deudas", lambda x: igual(x, "cuota_ing") & igual(x, "atraso"))
solo_atraso = opcion("solo ponerse al día", lambda x: igual(x, "cuota_ing") & igual(x, "bancos"))
de_todo     = opcion("un poco de cada una", lambda x: x.cambian == 3)

# %% causal
# clientes parecidos: ¿qué pasa de verdad si hacen el cambio?
pareja = (d.bancos.between(3, 5)) & (d.atraso.between(18, 32)) & (d.cuota_ing.between(0.32, 0.40))
g, ap = d[pareja], apuro[pareja]
print(f"{pareja.sum()} clientes parecidos")
for nombre, cambio in (("como están", {}), ("bancos a 1", {"bancos": 1}),
                       ("atraso a 0", {"atraso": 0}), ("cuota/ingreso a 0.24", {"cuota_ing": 0.24})):
    x = g.assign(**cambio)
    print(f"{nombre:22s} el modelo dice {PD(x).mean():.1%}   de verdad caería {pd_real(x, ap).mean():.1%}")

# %% robusto
r = np.random.default_rng(1)
otros = [entrenar(entrena.iloc[r.integers(0, len(entrena), len(entrena))]) for _ in range(20)]
val = d.loc[prueba]
rechazados = val[PD(val) > corte].sample(100, random_state=1)
margenes = (0, 0.01, 0.02)
filas = {m: [] for m in margenes}
for _, x in rechazados.iterrows():
    todos = contrafactuales(x, corte)
    opciones = [todos[todos.PD <= corte - m] for m in margenes]
    if len(opciones[-1]):                                      # los mismos clientes en los tres márgenes
        for m, o in zip(margenes, opciones): filas[m].append(o.iloc[0])
print(f"{len(filas[0])} de {len(rechazados)} rechazados tienen un cambio que alcanza con los tres márgenes")
aguanta = {}
for m in margenes:
    x = pd.DataFrame(filas[m])
    aguanta[m] = np.mean([PD(x, otro) <= corte for otro in otros])
    print(f"margen de {100 * m:.0f} puntos: siguen aprobados {aguanta[m]:.0%}   esfuerzo medio {x.esfuerzo.mean():.2f}")
