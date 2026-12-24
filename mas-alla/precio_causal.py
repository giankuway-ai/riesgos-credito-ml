"""Efecto causal del precio: qué pasa si cambio la tasa. Código del tema extra del módulo Pricing.

Clientes simulados: no son datos de ningún banco.
Uso: uv run --with statsmodels python precio_causal.py
"""
# %% clase4
import numpy as np
import pandas as pd

logis = lambda z: 1 / (1 + np.exp(-z))

def acepta_S1(tasa):
    """Segmento S1 de la clase 4: S/ 25 000 a 24 meses, con indicador de menor tasa."""
    return logis(-1.104 - 0.704 - 0.2746 * (tasa - 25))

print("aceptación a 25%:", f"{acepta_S1(25):.1%}", "  a 27%:", f"{acepta_S1(27):.1%}")

# %% datos
rng = np.random.default_rng(2026)
n = 20000
riesgo = rng.normal(0, 1, n)                                   # lo que el banco ve al fijar la tasa
urgencia = rng.normal(0, 1, n)                                 # lo que nota el ejecutivo y no se registra

def probabilidad(tasa, riesgo, urgencia):
    """La verdad: subir la tasa baja la aceptación; más riesgo o más urgencia la suben."""
    return logis(-1.9 - 0.2746 * (tasa - 25) + 0.9 * riesgo + 0.6 * urgencia)

tasa = (25 + 2.0 * riesgo + 1.0 * urgencia + rng.normal(0, 1.5, n)).clip(14, 36)
hist = pd.DataFrame({"tasa": tasa, "riesgo": riesgo, "acepta": rng.binomial(1, probabilidad(tasa, riesgo, urgencia))})
rango = pd.cut(hist.tasa, [0, 22, 24, 26, 28, 40], labels=["<22", "22-24", "24-26", "26-28", ">28"])
print(hist.groupby(rango, observed=True).agg(ofertas=("acepta", "size"), acepta=("acepta", "mean"), riesgo=("riesgo", "mean")).round(3).to_string())

# %% verdad
def verdad(t):
    """Aceptación si a TODOS se les ofreciera la tasa t."""
    return probabilidad(t, riesgo, urgencia).mean()

print(f"a 23%: {verdad(23):.1%}   a 27%: {verdad(27):.1%}   efecto de subir de 23 a 27: {100 * (verdad(27) - verdad(23)):.1f} puntos")

# %% modelos
import statsmodels.formula.api as smf

def efecto(modelo, base):
    """Predice con todos a 27% y con todos a 23%, y resta."""
    return 100 * (modelo.predict(base.assign(tasa=27)).mean() - modelo.predict(base.assign(tasa=23)).mean())

solo_tasa = smf.logit("acepta ~ tasa", hist).fit(disp=0)
con_riesgo = smf.logit("acepta ~ tasa + riesgo", hist).fit(disp=0)
print(f"solo con la tasa:        {efecto(solo_tasa, hist):.1f} puntos")
print(f"comparando mismo riesgo: {efecto(con_riesgo, hist):.1f} puntos")
print(f"verdad:                  {100 * (verdad(27) - verdad(23)):.1f} puntos")

# %% experimento
m = 2000                                                       # clientes por grupo
quien = rng.choice(n, 2 * m, replace=False)
grupo = rng.permutation(np.repeat([23, 27], m))                # el azar decide la tasa
exp = pd.DataFrame({"tasa": grupo, "riesgo": riesgo[quien], "acepta": rng.binomial(1, probabilidad(grupo, riesgo[quien], urgencia[quien]))})
g = exp.groupby("tasa").agg(clientes=("acepta", "size"), acepta=("acepta", "mean"), riesgo=("riesgo", "mean"))
print(g.round(3).to_string())
p23, p27 = g.acepta
ee = np.sqrt(p23 * (1 - p23) / m + p27 * (1 - p27) / m)
print(f"\nefecto {100 * (p27 - p23):.1f} puntos, intervalo de 95%: {100 * (p27 - p23 - 1.96 * ee):.1f} a {100 * (p27 - p23 + 1.96 * ee):.1f}")

# %% tamano
def por_grupo(p1, p2, z_alfa=1.96, z_poder=0.8416):
    """Clientes por grupo para ver la diferencia: 5% de falsa alarma y 80% de poder."""
    return (z_alfa + z_poder) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2)) / (p1 - p2) ** 2

for a, b in ((25, 27), (25, 26), (25, 25.5)):
    print(f"S1, {a}% contra {b}%: {acepta_S1(a):.1%} y {acepta_S1(b):.1%} -> {np.ceil(por_grupo(acepta_S1(a), acepta_S1(b))):.0f} por grupo")

# %% decidir
tasas = np.arange(15, 36, 0.5)
utilidad = 2000 + 200 * (tasas - 25)                           # la de la clase 4: 1 600 a 23%, 2 000 a 25%, 2 400 a 27%
real = np.array([verdad(t) for t in tasas]) * utilidad
curva_exp = smf.logit("acepta ~ tasa", exp).fit(disp=0)

def elegida(modelo):
    p = modelo.predict(pd.DataFrame({"tasa": tasas}))
    return int(np.argmax(p.to_numpy() * utilidad))

for nombre, i in (("histórico, solo tasa", elegida(solo_tasa)), ("experimento", elegida(curva_exp)), ("mejor posible", int(real.argmax()))):
    print(f"{nombre:22s} elige {tasas[i]:.1f}%   gana de verdad S/ {real[i]:.0f} por oferta")

# %% segmentos
# otra prueba, con dos segmentos de la clase 4: S1 (elástico) y S4 (inelástico)
coef = {"S1": (-1.808, -0.2746), "S4": (1.939, -0.079)}
filas = []
for s, (a, b) in coef.items():
    x23, x27 = (rng.binomial(m, logis(a + b * (t - 25))) / m for t in (23, 27))
    filas.append((s, x23, x27, 100 * (x27 - x23), 1600 * x23, 2400 * x27))
print(pd.DataFrame(filas, columns=["segmento", "acepta_23", "acepta_27", "efecto", "gana_23", "gana_27"]).round(3).to_string(index=False))
