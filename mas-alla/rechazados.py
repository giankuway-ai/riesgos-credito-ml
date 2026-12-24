"""Inferencia de rechazados: aprender de los aprobados y decidir sobre todos. Tema extra del módulo Proyecto.

Solicitudes simuladas: no son datos de ningún banco.
Uso: uv run --with statsmodels,scikit-learn python rechazados.py
"""
# %% clase3
import numpy as np
import pandas as pd

logis = lambda z: 1 / (1 + np.exp(-z))

def pd_clase(bancos, atraso):
    """Modelo de la clase 3 con dos de sus variables, en WOE; las demás, en cero."""
    return logis(-2.8869 - 0.8755 * bancos - 0.9354 * atraso)

print("ambas en -0.5:", f"{pd_clase(-0.5, -0.5):.1%}", "  ambas en +0.5:", f"{pd_clase(0.5, 0.5):.1%}")

# %% datos
rng = np.random.default_rng(2026)
n = 40000
s = pd.DataFrame({"bancos": rng.normal(0, 0.8, n), "atraso": rng.normal(0, 0.8, n)})
señal = rng.normal(0, 1, n)                                    # lo que nota el analista y no queda registrado
s["pd_real"] = logis(-2.8869 - 0.8755 * s.bancos - 0.9354 * s.atraso - 0.8 * señal)
s["cae"] = rng.binomial(1, s.pd_real)                          # en la vida real, solo se ve en los aprobados

puntaje = 0.8755 * s.bancos + 0.9354 * s.atraso
def aprueba(nota, parte=0.60):
    return nota >= np.quantile(nota, 1 - parte)

politicas = {"solo con lo registrado": aprueba(puntaje + rng.normal(0, 0.3, n)),
             "con ojo del analista": aprueba(puntaje + 1.0 * señal)}
for nombre, ok in politicas.items():
    print(f"{nombre:24s} default de aprobados {s.cae[ok].mean():.1%}   de rechazados {s.cae[~ok].mean():.1%}   de todos {s.cae.mean():.1%}")

# %% aprobados
import statsmodels.api as sm
import statsmodels.formula.api as smf

formula = "cae ~ bancos + atraso"
def ajusta(datos, peso=None):
    return smf.glm(formula, datos, family=sm.families.Binomial(), freq_weights=peso).fit()

ideal = ajusta(s)                                              # imposible en la práctica: ve a todos
no_ok = ~politicas["con ojo del analista"]
filas = [("todos (ideal)", *ideal.params, ideal.predict(s[no_ok]).mean(), s.cae[no_ok].mean())]
for nombre, ok in politicas.items():
    m = ajusta(s[ok])
    filas.append((nombre, *m.params, m.predict(s[~ok]).mean(), s.cae[~ok].mean()))
print(pd.DataFrame(filas, columns=["aprende de", "constante", "b_bancos", "b_atraso", "PD predicha a rechazados", "la que ocurre"]).round(3).to_string(index=False))

# %% gini
from sklearn.metrics import roc_auc_score

ok = politicas["solo con lo registrado"]
m = ajusta(s[ok]).predict(s)
gini = lambda y, p: 2 * roc_auc_score(y, p) - 1
print(f"el mismo modelo: Gini en aprobados {gini(s.cae[ok], m[ok]):.1%}   en todos los que solicitan {gini(s.cae, m):.1%}")

# %% arreglos
ok = politicas["con ojo del analista"]
base = ajusta(s[ok])
ap, rz = s[ok], s[~ok]
real = rz.cae.mean()

p_ok = smf.logit("ok ~ bancos + atraso", s.assign(ok=ok.astype(int))).fit(disp=0).predict(ap)
pesos = ajusta(ap, 1 / p_ok.clip(0.02))                        # 1. pesar más a los aprobados que se parecen a rechazados

def parcelas(factor):                                          # 2. suponer que caen "factor" veces más que lo predicho
    p = (base.predict(rz) * factor).clip(0, 1)
    junta = pd.concat([ap.assign(w=1.0), rz.assign(cae=1, w=p), rz.assign(cae=0, w=1 - p)])
    return ajusta(junta, junta.w)

print(f"{'':28s}PD predicha a rechazados")
print(f"{'solo aprobados':28s}{base.predict(rz).mean():.1%}")
print(f"{'repesar aprobados':28s}{pesos.predict(rz).mean():.1%}")
for f in (1.0, 1.5, 2.0): print(f"{f'suponer {f} veces más':28s}{parcelas(f).predict(rz).mean():.1%}")
print(f"{'lo que ocurre':28s}{real:.1%}")

# %% siembra
azar = rng.random(len(rz)) < 0.05                              # se aprueba al azar a 5% de los rechazados
sembrados = rz[azar]
junta = pd.concat([ap.assign(w=1.0), sembrados.assign(w=1 / 0.05)])   # cada uno representa a 20
siembra = ajusta(junta, junta.w)
obs = sembrados.cae.mean(); ee = np.sqrt(obs * (1 - obs) / len(sembrados))
print(f"sembrados {len(sembrados)}   cayeron {sembrados.cae.sum()} ({obs:.1%}, intervalo {obs - 1.96 * ee:.1%} a {obs + 1.96 * ee:.1%})")
print(f"PD predicha a rechazados: {siembra.predict(rz).mean():.1%}   lo que ocurre: {real:.1%}")

# %% costo
credito, lgd, margen = 5000, 0.60, 0.12
perdida = sembrados.cae.sum() * credito * lgd
ingreso = (len(sembrados) - sembrados.cae.sum()) * credito * margen
print(f"pierde S/ {perdida:,.0f}   gana S/ {ingreso:,.0f}   costo neto S/ {perdida - ingreso:,.0f}")

# %% decidir
corte = 0.10
for nombre, mod in (("solo aprobados", base), ("con siembra", siembra)):
    pasa = mod.predict(rz) <= corte
    print(f"{nombre:16s} aceptaría a {pasa.mean():.0%} de los rechazados; de ellos caen {rz.cae[pasa].mean():.1%}")
