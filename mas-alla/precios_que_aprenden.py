"""Precios que aprenden: probar tasas sin perder tanto mientras se aprende. Tema extra del módulo Pricing.

Clientes simulados: no son datos de ningún banco.
Uso: uv run --with numpy,pandas python precios_que_aprenden.py
"""
# %% clase5
import numpy as np
import pandas as pd

def utilidad(tasa):   return 54 + 60 * (tasa - 9.9)                            # lead A de la clase 5
def acepta(tasa):     return 1 / (1 + np.exp(-(3.249 - 0.13 * tasa)))

tasas = np.array([14.9, 19.9, 24.9, 29.9, 34.9, 39.9])
gana = utilidad(tasas) * acepta(tasas)
print(pd.DataFrame({"TEA": tasas, "UN": utilidad(tasas), "p": acepta(tasas), "UN x p": gana}).round(3).to_string(index=False))

# %% paso
rng = np.random.default_rng(5)
si, no = np.array([8, 5, 2]), np.array([4, 5, 6])                              # aceptaron y rechazaron
tres = np.array([19.9, 24.9, 29.9])
sorteo = rng.beta(1 + si, 1 + no)                                              # una p creíble para cada tasa
print(pd.DataFrame({"TEA": tres, "aceptaron": si, "ofertas": si + no, "p observada": si / (si + no),
                    "p sorteada": sorteo, "UN x p sorteada": sorteo * utilidad(tres)}).round(3).to_string(index=False))
print("se ofrece:", tres[np.argmax(sorteo * utilidad(tres))])

# %% politicas
CLIENTES, REP = 6000, 300

def simular(politica, p_real, semilla=2026, clientes=CLIENTES):
    """Repite REP veces. Devuelve lo que se deja de ganar frente a la mejor tasa y qué tasa se ofreció."""
    rng = np.random.default_rng(semilla)
    si, no = np.zeros((REP, 6)), np.zeros((REP, 6))
    pierde, usada = np.zeros((REP, clientes)), np.zeros((REP, clientes), int)
    fila, un = np.arange(REP), utilidad(tasas)
    for t in range(clientes):
        p = p_real(t)
        k = politica(t, si, no, rng)
        compra = rng.random(REP) < p[k]
        si[fila, k] += compra; no[fila, k] += ~compra
        pierde[:, t], usada[:, t] = (un * p).max() - (un * p)[k], k
    return pierde, usada

def mejor_hasta_ahora(si, no):
    return np.argmax(utilidad(tasas) * (si + 1) / (si + no + 2), axis=1)

def probar_y_elegir(prueba):                                                    # reparte igual y luego se queda con la mejor
    def politica(t, si, no, rng):
        if t < prueba: return np.full(REP, t % 6)
        if t == prueba: politica.fija = mejor_hasta_ahora(si, no)
        return politica.fija
    return politica
def epsilon(t, si, no, rng):                                                   # 10% al azar, para siempre
    return np.where(rng.random(REP) < 0.10, rng.integers(0, 6, REP), mejor_hasta_ahora(si, no))
def thompson(t, si, no, rng):                                                  # sortea una p creíble y ofrece la mejor
    return np.argmax(rng.beta(1 + si, 1 + no) * utilidad(tasas), axis=1)

# %% resultados
estable = lambda t: acepta(tasas)
res = {"probar con 600 y elegir": simular(probar_y_elegir(600), estable),
       "probar con 1800 y elegir": simular(probar_y_elegir(1800), estable),
       "10% al azar": simular(epsilon, estable), "Thompson": simular(thompson, estable)}
filas = []
for nombre, (pierde, usada) in res.items():
    total = pierde.sum(axis=1)
    cerca = np.isin(usada[:, -1000:], [2, 3]).mean()
    filas.append((nombre, total.mean() / 1000, total.std() / 1000, 100 * total.mean() / (gana.max() * CLIENTES), 100 * cerca))
tabla = pd.DataFrame(filas, columns=["forma", "deja de ganar (S/ miles)", "varía ±", "% del máximo", "% en 24.9 o 29.9 al final"])
print(tabla.round(1).to_string(index=False))

# %% reparto
u = res["Thompson"][1]
print("Thompson: % de clientes que recibe cada tasa")
print(pd.DataFrame({f"{a+1}-{a+1000}": [100 * (u[:, a:a + 1000] == k).mean() for k in range(6)] for a in (0, 1000, 5000)}, index=tasas).round(1).to_string())

# %% cambia
def cambia(t):                                                                 # a mitad de camino la competencia baja sus tasas
    return acepta(tasas) if t < 3000 else 1 / (1 + np.exp(-(3.249 - 0.20 * tasas)))

def thompson_olvida(t, si, no, rng, memoria=0.998):                            # lo viejo pesa cada vez menos
    si *= memoria; no *= memoria
    return thompson(t, si, no, rng)

nueva = utilidad(tasas) * cambia(3000)
print("mejor tasa antes:", tasas[gana.argmax()], "  después:", tasas[nueva.argmax()])
for nombre, pol in (("probar con 1800 y elegir", probar_y_elegir(1800)), ("Thompson", thompson), ("Thompson que olvida", thompson_olvida)):
    pierde, _ = simular(pol, cambia)
    print(f"{nombre:25s} deja de ganar S/ {pierde[:, :3000].sum(1).mean() / 1000:.0f} mil antes y S/ {pierde[:, 3000:].sum(1).mean() / 1000:.0f} mil después")
