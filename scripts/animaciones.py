#!/usr/bin/env python3
"""Genera ecl.svg y las animaciones de cada módulo. Uso: python3 scripts/animaciones.py

El banner de la portada sale de banner.py.

Cada animación usa un ejemplo del material. Los números se recalculan aquí y los `assert`
los comparan con los publicados en contenido/. Solo CSS: sin animación se ve el estado final.
"""
from math import exp, log
from pathlib import Path

# color = significado, igual en todas
PROB, DIN, LGD, RES, DATO = '#fb923c', '#79a8ff', '#c084fc', '#4ade80', '#22d3ee'
TXT, GRIS, EJE, FONDO = '#e6edf3', '#8b949e', '#30363d', '#0d1117'
DUR = 14


def soles(v):
    return f'S/ {v:,.0f}'.replace(',', ' ')


class Lienzo:
    def __init__(self, titulo, sub, w=440, h=260, t=17):
        self.w, self.h, self.css, self.c = w, h, {}, []
        self.titulo = f'{titulo}: {sub}'
        self.texto(20, 14 + t, titulo, TXT, t, peso=700)
        self.texto(20, 18 + 2 * t, sub, GRIS, t * .74)

    def clase(self, tipo, a, b=96):
        """op = aparece; sy = crece desde abajo; sx = se dibuja de izquierda a derecha."""
        n = f'{tipo}{a:g}_{b:g}'.replace('.', 'd')
        ini, fin = {'op': ('opacity:0', 'opacity:1'),
                    'sy': ('transform:scaleY(0)', 'transform:scaleY(1)'),
                    'sx': ('clip-path:inset(0 100% 0 0)', 'clip-path:inset(0 0 0 0)')}[tipo]
        entra = {'op': 2, 'sy': 6, 'sx': 16}[tipo]
        self.css[n] = f'@keyframes {n}{{0%,{a:g}%{{{ini}}}{a+entra:g}%,{b:g}%{{{fin}}}{min(b+2,100):g}%,100%{{{ini}}}}}'
        return n

    def add(self, s, a=None, b=96, tipo='op', final=True):
        """a, b: % del ciclo en que se ve. final=False: no forma parte del cuadro final."""
        if a is not None:
            oculto = '' if final else ' opacity="0"'
            s = f'<g class="{self.clase(tipo, a, b)}"{oculto}>{s}</g>'
        self.c.append(s)

    def texto(self, x, y, s, color=TXT, t=13, ancla='start', peso=400, **k):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" fill="{color}" font-size="{t:g}" font-weight="{peso}" text-anchor="{ancla}">{s}</text>', **k)

    def linea(self, pts, color, ancho=2.2, extra='', **k):
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        self.add(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{ancho}" stroke-linejoin="round" {extra}/>', **k)

    def barra(self, x, y, w, h, color, extra='', **k):
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="2" fill="{color}" {extra}/>', **k)

    def guarda(self, archivo):
        usos = ''.join(f'.{n}{{animation:{n} {DUR}s linear infinite}}' for n in self.css)
        (Path(__file__).parents[1] / 'assets' / archivo).write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" font-family="system-ui,-apple-system,\'Segoe UI\',Roboto,sans-serif">\n'
            f'<title>{self.titulo}</title>\n<style>[class^=sy]{{transform-box:fill-box;transform-origin:bottom}}'
            f'{"".join(self.css.values())}@media (prefers-reduced-motion:no-preference){{{usos}}}</style>\n'
            f'<rect width="{self.w}" height="{self.h}" rx="12" fill="{FONDO}"/>\n' + '\n'.join(self.c) + '\n</svg>\n', encoding='utf-8')


def ecl():
    """Provisiones, clase 1, «Ejemplo hecho a mano»: crédito de 3 años, r = 8 %."""
    ead, esc = [100_000, 80_000, 50_000], [(.7, .20, [.02, .03, .03]), (.3, .35, [.05, .07, .06])]
    perd = [sum(w * pd[t] * lgd * ead[t] / 1.08 ** (t + 1) for w, lgd, pd in esc) for t in range(3)]
    assert round(perd[0]) == 745 and round(sum(perd)) == 1954
    L = Lienzo('La pérdida esperada (ECL)', 'Crédito a 3 años: ¿cuánto guardar hoy por si no se cobra?', 760, 330, 27)
    for i, (s, d, col) in enumerate([('PD', '¿va a caer?', PROB), ('LGD', '¿qué fracción pierdo?', LGD), ('EAD', '¿cuánto me deberá?', DIN)]):
        y = 104 + 52 * i
        L.add(f'<rect x="22" y="{y}" width="248" height="42" rx="8" fill="{col}" fill-opacity=".13" stroke="{col}"/>'
              f'<text x="36" y="{y+28}" fill="{col}" font-size="20" font-weight="700">{s}</text>'
              f'<text x="92" y="{y+27}" fill="{TXT}" font-size="16">{d}</text>', a=3 + 5 * i)
    L.texto(22, 288, 'PD × LGD × EAD, descontado', RES, 17, peso=700, a=20)
    L.texto(22, 310, 'y ponderado por escenario = ECL', RES, 17, peso=700, a=20)
    base, esc_y = 278, .165
    L.add(f'<path d="M330,{base}H736" stroke="{EJE}"/>')
    for t in range(3):
        x, a, h = 350 + 130 * t, [28, 54, 61][t], perd[t] * esc_y
        L.barra(x, base - h, 100, h, RES, 'fill-opacity=".85"' if t == 0 else 'fill-opacity=".5"', a=a, tipo='sy')
        L.texto(x + 50, base - h - 9, soles(perd[t]), TXT, 17, 'middle', a=a + 5)
        L.texto(x + 50, base + 24, f'año {t+1}', GRIS, 16, 'middle')
    L.texto(738, 104, f'Stage 1 · 12 meses: {soles(perd[0])}', TXT, 20, 'end', 700, a=35, b=50, final=False)
    L.texto(738, 104, f'Stage 2 · toda la vida: {soles(sum(perd))}', TXT, 20, 'end', 700, a=68)
    L.guarda('ecl.svg')


def provisiones_1():
    """Clase 5, «100 clientes en B12, tres meses»."""
    vivos, marg = [1.0], []
    for h in (.1252, .1057, .0881):
        marg.append(vivos[-1] * h)
        vivos.append(vivos[-1] * (1 - h))
    assert [round(100 * m, 2) for m in marg] == [12.52, 9.25, 6.89] and round(100 * (1 - vivos[3]), 2) == 28.66
    L = Lienzo('PD de vida: ¿cuándo cae?', 'Bucket B12, el más riesgoso: cada mes cae parte de los que quedan')
    base, k = 220, 128
    L.add(f'<path d="M24,{base}H416" stroke="{EJE}"/>')
    for i in range(4):
        x, a = 34 + 98 * i, 3 + 20 * i
        L.barra(x, base - k * vivos[i], 78, k * vivos[i], DIN, 'fill-opacity=".45"', a=a)
        L.texto(x + 39, base - 12, f'{100*vivos[i]:.1f}%', TXT, 14, 'middle', a=a)
        L.texto(x + 39, base + 16, 'hoy' if i == 0 else f'mes {i}', GRIS, 12, 'middle')
        if i:
            L.barra(x, base - k * vivos[i-1], 78, k * marg[i-1], PROB, a=a + 6)
            L.texto(x + 39, base - k * vivos[i-1] - 6, f'cae {100*marg[i-1]:.1f}%', PROB, 13, 'middle', a=a + 6)
    L.texto(20, 255, 'sin default', DIN, 12)
    L.texto(420, 255, f'PD acumulada a 3 meses: {100*(1-vivos[3]):.1f}%', PROB, 13, 'end', 700, a=76)
    L.guarda('provisiones-1.svg')


def provisiones_2():
    """Clase 6, tabla «Por bucket»."""
    filas = [('B1', .18, 4.60, 11.89), ('B6', .78, 6.85, 20.30), ('B9', 4.20, 14.96, 31.67), ('B12', 48.62, 55.86, 61.56)]
    fuente = (Path(__file__).parents[1] / 'contenido/provisiones/trabajo/06.html').read_text(encoding='utf-8')
    for f in filas:
        assert f'<td>{f[0]}</td>' + ''.join(f'<td class="n">{v:.2f}%</td>' for v in f[1:]) in fuente, f
    L = Lienzo('Mirar 12 meses o toda la vida', 'La misma cuenta, tres horizontes: cambia lo que se provisiona')
    k = 300 / 70
    for i, (b, *v) in enumerate(filas):
        y = 78 + 38 * i
        L.texto(44, y + 17, b, TXT, 14, 'end', 700)
        L.barra(54, y, 300, 24, EJE, 'fill-opacity=".45"')
        for j, (val, op) in reversed(list(enumerate(zip(v, (1, .55, .28))))):
            L.barra(54, y, val * k, 24, PROB, f'fill-opacity="{op}"', a=5 + 27 * j, tipo='sx')
        for j, val in enumerate(v):
            L.texto(424, y + 17, f'{val + 1e-9:.1f}%', TXT, 14, 'end', a=8 + 27 * j, b=30 + 27 * j if j < 2 else 96, final=j == 2)
    for j, s in enumerate(['PD a 12 meses → stage 1', 'PD a 5 años', 'PD de vida → stage 2']):
        L.texto(54, 248, s, PROB, 14, peso=700, a=8 + 27 * j, b=30 + 27 * j if j < 2 else 96, final=j == 2)
    L.guarda('provisiones-2.svg')


def pricing_1():
    """Clase 5, extracto del lead A (S/ 10 000)."""
    lg = lambda p: log(p / (1 - p))
    beta = (lg(.126) - lg(.877)) / 30
    p = lambda r: 1 / (1 + exp(-(lg(.877) + beta * (r - 9.9))))
    un = lambda r: 60 * r - 540                       # recta que pasa por la tabla
    for r, u, q, e in [(19.9, 654, 66, 431.6), (24.5, 930, 51.6, 480.1), (29.9, 1254, 34.6, 433.8)]:
        assert abs(un(r) - u) < .5 and abs(100 * p(r) - q) < .2 and abs(un(r) * p(r) - e) < 2, r
    mejor = max((r / 10 for r in range(99, 600)), key=lambda r: un(r) * p(r))
    assert abs(mejor - 24.5) < .4
    L = Lienzo('¿Qué tasa conviene cobrar?', 'Subir la tasa gana más por crédito, pero menos clientes aceptan')
    X = lambda r: 34 + 376 * (r - 9.9) / 30
    Y = lambda v: 214 - 122 * v                       # v entre 0 y 1
    rs = [9.9 + .5 * i for i in range(61)]
    L.add(f'<path d="M34,214H410" stroke="{EJE}"/>')
    for r in (10, 20, 30, 40):
        L.texto(min(X(r), 408), 230, f'{r}%', GRIS, 11.5, 'middle')
    L.texto(222, 248, 'tasa anual (TEA)', GRIS, 12, 'middle')
    L.linea([(X(r), Y(un(r) / 1900)) for r in rs], DIN, a=4, tipo='sx')
    L.texto(404, 86, 'utilidad si acepta', DIN, 12.5, 'end', a=16)
    L.linea([(X(r), Y(p(r))) for r in rs], PROB, a=26, tipo='sx')
    L.texto(74, 92, 'probabilidad de aceptar', PROB, 12.5, a=38)
    zona = [(X(r), Y(un(r) * p(r) / 640)) for r in rs]
    L.linea([(34, 214)] + zona + [(410, 214)], RES, 2.6, f'style="fill:{RES};fill-opacity:.16"', a=50, tipo='sx')
    L.add(f'<path d="M{X(24.5):.1f},214V{Y(480/640):.1f}" stroke="{RES}" stroke-dasharray="4 4"/>'
          f'<circle cx="{X(24.5):.1f}" cy="{Y(480/640):.1f}" r="5" fill="{RES}"/>', a=70)
    L.texto(X(24.5), 113, 'mejor tasa: 24.5% → S/ 480', TXT, 13.5, 'middle', 700, a=72)
    L.texto(X(23), 202, 'utilidad × probabilidad', RES, 12.5, 'middle', a=66)
    L.guarda('pricing-1.svg')


def pricing_2():
    """Clase 1, «Dos flujos completos»: S/ 10 000, TEA 30 %, 12 meses."""
    i = 1.30 ** (1 / 12) - 1
    cuota = lambda s, n: s * i / (1 - (1 + i) ** -n)
    plan, real, c = [10_000], [10_000], cuota(10_000, 12)
    for m in range(1, 13):
        plan.append(plan[-1] * (1 + i) - c)
    q = c
    for m in range(1, 9):
        s = real[-1] * (1 + i) - q
        if m == 3:                                    # adelanta dos cuotas y baja la cuota
            s -= 2 * c
            q = cuota(s, 9)
        real.append(0 if m == 8 else s)
    for saldos, prom, ing in ((plan[:12], 5634, 1494), (real[:8], 4237, 1124)):
        assert abs(sum(saldos) / 12 - prom) < 4 and abs(sum(saldos) * i - ing) < 2, (sum(saldos) / 12, sum(saldos) * i)
    L = Lienzo('El saldo no dura lo prometido', 'S/ 10 000 a 12 meses: qué pasa si el cliente paga antes')
    X, Y = lambda m: 40 + 370 * m / 12, lambda s: 212 - 134 * s / 10_000
    L.add(f'<path d="M40,212H410" stroke="{EJE}"/>')
    for m in (0, 3, 8, 12):
        L.texto(X(m), 229, f'mes {m}' if m else 'hoy', GRIS, 12, 'middle')
    L.linea([(X(m), Y(s)) for m, s in enumerate(plan)], DIN, 2.4, 'stroke-dasharray="6 5"', a=4, tipo='sx')
    L.texto(212, 112, 'según contrato: gana S/ 520', DIN, 13.5, a=20)
    pts = [(X(0), Y(real[0]))]
    for m in range(1, 9):
        if m in (3, 8):                               # el pago extra es una caída vertical
            pts.append((X(m), Y(real[m-1] * (1 + i) - (c if m == 3 else q))))
        pts.append((X(m), Y(real[m])))
    L.linea([(40, 212)] + pts, RES, 2.6, f'style="fill:{RES};fill-opacity:.16"', a=36, tipo='sx')
    L.add(f'<circle cx="{X(3):.1f}" cy="{Y(real[3]):.1f}" r="4.5" fill="{TXT}"/>', a=46)
    L.texto(52, 186, 'adelanta 2 cuotas', TXT, 12.5, a=46)
    L.add(f'<circle cx="{X(8):.1f}" cy="212" r="4.5" fill="{TXT}"/>', a=56)
    L.texto(X(8) - 8, 203, 'cancela todo', TXT, 12.5, 'end', a=56)
    L.texto(220, 250, 'con pagos adelantados: gana S/ 321', RES, 14, 'middle', 700, a=66)
    L.guarda('pricing-2.svg')


def proyecto_1():
    """Clase 2, «La edad en train»: WOE crudo por tramo y su versión monótona."""
    tramos = ['≤25', '30', '33', '36', '39', '42', '45', '48', '53', '&gt;53']
    n = [1289, 1361, 1047, 1201, 1247, 1310, 1199, 1022, 1159, 1128]
    malos = [56, 64, 57, 53, 58, 71, 68, 43, 55, 60]
    G, B = sum(n) - sum(malos), sum(malos)
    assert (G, B) == (11378, 585)
    woe = [log((g - b + .5) / (G + 5) / ((b + .5) / (B + 5))) for g, b in zip(n, malos)]
    bloques = []                                      # PAVA decreciente, pesos iguales
    for w in woe:
        bloques.append([w, 1])
        while len(bloques) > 1 and bloques[-2][0] < bloques[-1][0]:
            v, m = bloques.pop()
            u, k = bloques.pop()
            bloques.append([(u * k + v * m) / (k + m), k + m])
    mono = [v for v, m in bloques for _ in range(m)]
    assert [round(w, 3) for w in woe] == [.124, .042, -.113, .107, .053, -.107, -.155, .155, .031, -.088]
    assert all(abs(a - b) < .0011 for a, b in zip(mono, [.124, .042] + [.015] * 3 + [-.019] * 4 + [-.088]))
    L = Lienzo('Del ruido a una regla estable', 'Riesgo por edad (tope de cada tramo), antes y después')
    X, Y = lambda i: 42 + 37.5 * i, lambda w: 146 - 360 * w
    L.add(f'<path d="M24,{Y(0)}H416" stroke="{EJE}"/>')
    L.texto(22, 78, '↑ mejor cliente', GRIS, 12)
    L.texto(22, 212, '↓ peor cliente', GRIS, 12)
    for i, w in enumerate(woe):
        L.add(f'<path d="M{X(i):.1f},{Y(0)}V{Y(w):.1f}" stroke="{DATO}" stroke-opacity=".45" stroke-width="2"/>'
              f'<circle cx="{X(i):.1f}" cy="{Y(w):.1f}" r="5" fill="{DATO}"/>', a=4 + 3 * i)
        L.texto(X(i), 230, tramos[i], GRIS, 11.5, 'middle')
    L.texto(416, 78, '● dato por tramo', DATO, 12.5, 'end', a=6)
    esc = [(X(i) + d, Y(m)) for i, m in enumerate(mono) for d in (-18.7, 18.7)]
    L.linea(esc, RES, 3.2, a=44, tipo='sx')
    L.texto(220, 250, 'a más edad, el puntaje nunca sube', RES, 14, 'middle', 700, a=62)
    L.guarda('proyecto-1.svg')


def proyecto_2():
    """Clase 5, «Calibración por ventiles» (LightGBM en train)."""
    pd = [3.31, 3.47, 3.57, 3.65, 3.74, 3.82, 3.91, 3.99, 4.07, 4.16, 4.25, 4.35, 4.46, 4.59, 4.76, 5.01, 5.59, 6.76, 7.99, 11.27]
    obs = [1.17, 1.34, 1.17, 1.84, 1.68, 2.01, 1.34, 2.17, 2.84, 4.84, 3.51, 3.85, 5.85, 4.85, 5.69, 6.19, 5.35, 7.02, 10.70, 24.37]
    fuente = (Path(__file__).parents[1] / 'contenido/proyecto/trabajo/05.html').read_text(encoding='utf-8')
    for j, (a, b) in enumerate(zip(pd, obs)):
        assert f'<td class="n">{j+1}</td><td class="n">{a:.2f}%</td><td class="n">{b:.2f}%</td>' in fuente, j + 1
    L = Lienzo('Ordenar bien no es acertar', 'LightGBM en train: 20 grupos, del menos al más riesgoso')
    base, k = 220, 5.9
    X = lambda j: 26 + 19.6 * j
    L.add(f'<path d="M22,{base}H418" stroke="{EJE}"/>')
    for j in range(20):
        L.barra(X(j), base - k * obs[j], 14, k * obs[j], DATO, 'fill-opacity=".6"', a=round(30 + 1.6 * j, 1), tipo='sy')
    L.linea([(X(j) + 7, base - k * v) for j, v in enumerate(pd)], PROB, 2.6, a=6, tipo='sx')
    L.texto(26, 84, '— PD del modelo', PROB, 13, a=8)
    L.texto(26, 103, '▮ default que ocurrió', DATO, 13, a=32)
    L.texto(X(19) - 8, 84, f'{obs[19]:.1f}% real', DATO, 13, 'end', 700, a=68)
    L.texto(X(18) + 2, base - k * pd[19] - 6, f'{pd[19]:.1f}% dicho', PROB, 13, 'end', 700, a=68)
    L.texto(220, 246, 'el orden es bueno; el nivel, no: falta calibrar', RES, 13.5, 'middle', 700, a=74)
    L.guarda('proyecto-2.svg')


for f in (ecl, provisiones_1, provisiones_2, pricing_1, pricing_2, proyecto_1, proyecto_2):
    f()
print('SVG generados; las cifras coinciden con el material')
