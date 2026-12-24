"""Genera proceso.svg y proceso-celular.svg: qué entró, cómo se procesó y qué salió. Uso: python3 scripts/proceso.py

La forma es la del diagrama de Estadística Bayesiana. Las fechas salen del historial de git; lo que
ya se puede abrir se cuenta aquí en los archivos. Las cantidades de las entradas se contaron en la PC.
"""
import json, re
from pathlib import Path

RAIZ = Path(__file__).parents[1]
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
FUTURO = '#f472b6'

leer = lambda p: (RAIZ / p).read_text(encoding='utf-8')
CLASES = sorted((RAIZ / 'contenido').glob('*/trabajo/*.html'))
N_CLASES = len(CLASES)
N_PREG = sum(p.read_text(encoding='utf-8').count('<summary') for p in CLASES)
N_FUENTES = len(re.findall(r'(?m)^- \*\*(?!Nota)', leer('FUENTES.md')))
N_TEMAS = sum(x['estado'] != 'profesor' for u in json.loads(leer('scripts/inventario.json'))['unidades'] for x in u['temas'])
N_AQUI = sum(x['estado'] == 'aqui' for u in json.loads(leer('scripts/inventario.json'))['unidades'] for x in u['temas'])
N_ANIM = len([p for p in (RAIZ / 'assets').glob('*.svg') if re.fullmatch(r'banner|ecl|(provisiones|pricing|proyecto)-\d', p.stem)])

# lo que vino de fuera: color, nombre, dos líneas, texto corto para el celular
FUENTES = {
    'dia': ('#facc15', 'Diapositivas', '7 archivos,', '146 láminas', 'Diapositivas: 146 láminas'),
    'cua': ('#22d3ee', 'Cuadernos', '13 en Python,', 'con sus datos', 'Cuadernos en Python: 13'),
    'hoj': ('#4ade80', 'Hojas de cálculo', '15, con ejemplos', 'paso a paso', 'Hojas de cálculo: 15'),
    'nor': ('#60a5fa', 'Normas', 'NIIF 9, SBS,', 'Basilea y otras', 'Normas: NIIF 9, SBS, Basilea'),
    'bel': ('#c084fc', 'Bellini (2019)', 'el libro base', 'de Provisiones', 'Libro: Bellini (2019)'),
    'lec': ('#f87171', 'Lecturas', 'papers, libros y', 'guías gratuitas', 'Lecturas gratuitas')}
# etapa, nombre, fecha, color, entradas, proceso, qué se hizo, con qué, salida, detalle. Una entrada que es número es la salida de esa etapa
ETAPAS = [
    (1, 'Ordenar', 'hasta el 21 dic', '#fb923c', ['dia', 'cua', 'hoj'], 'Ordenar', 'Juntar lo de cada clase', 'y ver qué cubre', 'Claude', 'Material por clase', '3 módulos;', 'no se publica'),
    (2, 'Escribir', '21 al 23 dic', '#facc15', [1], 'Escribir', 'Explicar cada concepto y', 'calcular sus ejemplos', 'Claude y Python', f'{N_CLASES} clases', 'Teoría, ejemplos', 'y preguntas'),
    (3, 'Contrastar', '23 dic', '#60a5fa', [2, 'nor', 'bel', 'lec'], 'Contrastar', 'Comparar con el texto', 'original y corregir', 'Claude', 'Fuentes', f'{N_FUENTES}, con enlace,', 'y precisiones'),
    (4, 'Animar', '23 dic', '#2dd4bf', [2], 'Animar', 'Dibujar ejemplos con', 'las cifras de las clases', 'Python', f'{N_ANIM} animaciones', 'La portada, la idea', 'central y los módulos'),
    (5, 'Mapear', '24 dic', '#f87171', [3, 'bel', 'lec'], 'Mapear', 'Buscar qué sigue a cada', 'clase y por dónde ir', 'Claude y Python', f'{N_TEMAS} temas', 'Más allá del curso;', f'{N_AQUI} para leer aquí'),
    (6, 'Armar', '21 al 24 dic', '#22d3ee', [2, 3, 5], 'Armar y comprobar', 'Unir todo y probarlo', 'en PC y celular', 'Python', '3 módulos en HTML', 'En línea o para', 'descargar'),
    (7, 'Guiar', '24 dic', '#a3e635', [5, 6], 'Guiar', 'Contar los temas y', 'explicar los símbolos', 'Claude y Python', 'Guías y conteo', 'Cómo leer y cuánto', 'hay para estudiar')]
# lo que ya se puede abrir: color, para qué, cantidad, qué es, dos líneas
N_PAPERS = len(re.findall(r'(?m)^\| \d{4} \|', (Path(__file__).resolve().parents[1] / 'PAPERS.md').read_text(encoding='utf-8')))
HOY = [('#2dd4bf', 'Para ver', N_ANIM, 'animaciones', 'En la portada y', 'en cada módulo'),
       ('#22d3ee', 'Para leer o descargar', 3, 'módulos en HTML', f'{N_CLASES} clases y', f'{N_PREG} preguntas'),
       ('#60a5fa', 'Para consultar', N_FUENTES, 'fuentes', 'Libros, normas y', 'guías, con enlace'),
       ('#f87171', 'Para explorar', N_TEMAS, 'temas para seguir', 'Con mapa, lecturas', f'y {N_PAPERS} papers'),
       ('#f87171', 'Para estudiar más', N_AQUI, 'temas extra', 'Con código y', 'ejercicios resueltos'),
       ('#a3e635', 'Para ubicarte', 2, 'guías', 'Cómo leer y cómo', 'se construyó')]
PROXIMOS = [('Videos', 'Cada módulo,', 'en YouTube'), ('Clips cortos', 'Una idea por video,', 'para TikTok'),
            ('Sistema de estudio', 'Todo el material', 'para practicar'), ('Más temas', 'Los otros seis', 'del mapa')]
CICLO, PASO = 18, 2.1       # segundos: la luz recorre una etapa tras otra
E = {x[0]: x for x in ETAPAS}


def t(x, y, s, c=TXT, f=14, b=False, a='middle'):
    return f'<text x="{x:.1f}" y="{y}" fill="{c}" font-size="{f}"' + (' font-weight="700"' if b else '') + f' text-anchor="{a}">{s}</text>'


def linea(d, col, s):
    return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.4" opacity=".65"/>'
            f'<path class="sav" style="animation-delay:{s:.2f}s" pathLength="100" d="{d}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>')


def futura(d): return f'<path d="{d}" fill="none" stroke="{FUTURO}" stroke-width="2.4" stroke-dasharray="7 6" opacity=".8"/>'


def numero(x, y, n, col, r=17):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle class="aro" style="animation-delay:{(n-1)*PASO:.2f}s" cx="{x}" cy="{y}" r="{r+5}" fill="none" stroke="{col}" stroke-width="2.5"/>'
            + t(x, y + 6, n, FONDO, 18, True))


def guarda(archivo, w, h, cuerpo):
    a = 100 * 1.5 / CICLO
    css = ('.sav{stroke-dasharray:6 200;stroke-dashoffset:7;opacity:0}.aro{opacity:0}'
           f'@keyframes sav{{0%{{stroke-dashoffset:7;opacity:0}}1%{{opacity:1}}{a-1:.1f}%{{opacity:1}}{a:.1f}%,100%{{stroke-dashoffset:-100;opacity:0}}}}'
           f'@keyframes aro{{0%,{a+6:.1f}%,100%{{opacity:0}}2%,{a+2:.1f}%{{opacity:1}}}}'
           f'@media (prefers-reduced-motion:no-preference){{.sav{{animation:sav {CICLO}s linear infinite}}.aro{{animation:aro {CICLO}s linear infinite}}}}')
    (RAIZ / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        '<title>Cómo se construyó este repositorio, en siete etapas de diciembre de 2026: qué entró, cómo se procesó, qué salió y qué falta</title>\n'
        f'<style>{css}</style>\n<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(cuerpo) + '\n</svg>\n', encoding='utf-8')


def escritorio():
    """Árbol de entradas, proceso y salidas; el número y la fecha de cada proceso dan el orden."""
    w, x0, fin, P = 1120, 58, 1100, 120
    caj, lin, num, cx = [], [], [], {}
    ENT, ORD, PRO, SAL, ARM, REPO, ALTO = 92, 218, 386, 548, 690, 868, 212
    PROX = REPO + ALTO + 66

    def franja(y1, y2, txt, col):
        caj.append(f'<rect x="12" y="{y1}" width="32" height="{y2-y1}" rx="8" fill="{col}" fill-opacity=".16" stroke="{col}" stroke-opacity=".6"/>'
                   f'<text transform="translate(33,{(y1+y2)/2}) rotate(-90)" text-anchor="middle" fill="{col}" font-size="15" font-weight="700">{txt}</text>')

    def une(x1, y1, x2, y2, col, n, recto=0, mas=0):
        a = y1 + recto          # baja recto un tramo, para no pasar por detrás de otra caja
        lin.append(linea(f'M{x1:.1f},{y1}V{a}C{x1:.1f},{a+(y2-a)*.55:.0f} {x2:.1f},{y2-(y2-a)*.55:.0f} {x2:.1f},{y2}', col, (n - 1) * PASO + mas))

    def proceso(n, x, y, a):
        _, _, f, col, _, nom, l1, l2, con = E[n][:9]
        m = cx[n] = x + a / 2
        caj.extend([f'<rect x="{x}" y="{y}" width="{a}" height="{P}" rx="26" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(m, y + 27, nom, col, 16, True),
                    t(m, y + 48, l1), t(m, y + 65, l2), t(m, y + 85, f'con {con}', GRIS, 13.5), t(m, y + 106, f, col, 14, True)])
        num.append(numero(x + 8, y + 8, n, col))

    def salida(n, x, a):
        col = E[n][3]
        caj.extend([f'<rect x="{x}" y="{SAL}" width="{a}" height="78" rx="10" fill="{col}"/>', t(x + a / 2, SAL + 25, E[n][9], FONDO, 16, True),
                    t(x + a / 2, SAL + 46, E[n][10], FONDO), t(x + a / 2, SAL + 64, E[n][11], FONDO)])
        une(x + a / 2, PRO + P, x + a / 2, SAL, col, n, mas=.6)

    fw = (fin - x0 - 50) / 6
    for k, (c, (col, nom, l1, l2, _)) in enumerate(FUENTES.items()):
        x = x0 + k * (fw + 10); m = cx[c] = x + fw / 2
        caj += [f'<rect x="{x:.1f}" y="{ENT}" width="{fw:.1f}" height="80" rx="12" fill="{CAJA}" stroke="{col}" stroke-width="1.8"/>', t(m, ENT + 26, nom, TXT, 15, True), t(m, ENT + 48, l1, GRIS, 13.5), t(m, ENT + 66, l2, GRIS, 13.5)]
    proceso(1, 206, ORD, 220); proceso(2, 206, PRO, 220); proceso(3, 566, PRO, 220); proceso(5, 860, PRO, 220)
    salida(2, 206, 220); salida(3, 566, 220); salida(5, 860, 220)
    proceso(4, 66, ARM, 210); proceso(6, 350, ARM, 270); proceso(7, 890, ARM, 200)
    for i, c in enumerate(('dia', 'cua', 'hoj')): une(cx[c], ENT + 80, 206 + 55 * (i + 1), ORD, FUENTES[c][0], 1)
    une(cx[1], ORD + P, cx[2], PRO, E[1][3], 2)
    baja = ORD + P - ENT - 80
    une(cx['nor'], ENT + 80, 625, PRO, FUENTES['nor'][0], 3, baja)
    une(cx['bel'] - 14, ENT + 80, 680, PRO, FUENTES['bel'][0], 3, baja)
    une(cx['lec'] - 14, ENT + 80, 735, PRO, FUENTES['lec'][0], 3, baja)
    une(cx['bel'] + 14, ENT + 80, 930, PRO, FUENTES['bel'][0], 5, baja)
    une(cx['lec'] + 14, ENT + 80, 1010, PRO, FUENTES['lec'][0], 5, baja)
    # las clases pasan de una etapa a la siguiente
    for a, b, n, txt in ((426, 566, 2, 'las clases'), (786, 860, 3, 'revisadas')):
        lin.append(linea(f'M{a},{PRO+60}H{b}', E[n][3], n * PASO + (0 if n == 2 else PASO))); caj.append(t((a + b) / 2, PRO + 50, txt, GRIS, 13))
    lin.append(linea(f'M620,{ARM+60}H890', E[6][3], 6 * PASO)); caj.append(t(792, ARM + 50, 'los módulos', GRIS, 13))
    une(cx[2] - 60, SAL + 78, cx[4], ARM, E[2][3], 4)
    une(cx[2] + 40, SAL + 78, 420, ARM, E[2][3], 6)
    une(cx[3] - 60, SAL + 78, 485, ARM, E[3][3], 6)
    une(cx[5] - 70, SAL + 78, 550, ARM, E[5][3], 6)
    une(cx[5] + 30, SAL + 78, cx[7], ARM, E[5][3], 7)
    ancho = (fin - x0 - 28 - 5 * 12) / 6
    caj.append(f'<rect x="{x0}" y="{REPO}" width="{fin-x0}" height="{ALTO}" rx="16" fill="{CAJA}" stroke="{TXT}" stroke-width="2.4"/>')
    meta = []
    for k, (col, para, cant, que, l1, l2) in enumerate(HOY):
        x, y = x0 + 14 + k * (ancho + 12), REPO + 14; m = x + ancho / 2; meta.append(m)
        caj += [f'<rect x="{x:.1f}" y="{y}" width="{ancho:.1f}" height="142" rx="10" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(m, y + 22, para, col, 13.5, True),
                t(m, y + 60, cant, col, 34, True), t(m, y + 84, que, TXT, 15, True), t(m, y + 106, l1, GRIS, 13.5), t(m, y + 124, l2, GRIS, 13.5)]
    caj.append(t((x0 + fin) / 2, REPO + 188, 'Este repositorio, hoy', TXT, 19, True))
    tope, pasa = REPO + 14, ARM + P - SAL - 78
    une(cx[4], ARM + P, meta[0], tope, E[4][3], 4, mas=.8)
    une(cx[6], ARM + P, meta[1], tope, E[6][3], 6, mas=.8)
    une(cx[3] + 20, SAL + 78, meta[2] + 20, tope, E[3][3], 3, pasa, 1.2)
    une(868, SAL + 78, meta[3] + 20, tope, E[5][3], 5, pasa, 1.2)
    une(880, SAL + 78, meta[4] - 20, tope, E[5][3], 5, pasa, 1.2)
    une(cx[7], ARM + P, meta[5], tope, E[7][3], 7, mas=.8)
    pw = 226
    for k, (n, a, b) in enumerate(PROXIMOS):
        x = x0 + k * (fin - x0 - pw) / (len(PROXIMOS) - 1); x1, m, y1 = (x0 + fin) / 2 + (k - (len(PROXIMOS) - 1) / 2) * 110, x + pw / 2, REPO + ALTO
        lin.append(futura(f'M{x1},{y1}C{x1},{y1+36} {m:.1f},{PROX-36} {m:.1f},{PROX}'))
        caj += [f'<rect x="{x:.1f}" y="{PROX}" width="{pw}" height="80" rx="12" fill="{FONDO}" stroke="{FUTURO}" stroke-width="1.8" stroke-dasharray="7 6"/>',
                t(m, PROX + 26, n, TXT, 16, True), t(m, PROX + 48, a, GRIS), t(m, PROX + 66, b, GRIS)]
    for a, b, txt, col in ((ENT, ENT + 80, 'Entradas', '#fb923c'), (ORD, PRO + P, 'Proceso', TXT), (SAL, SAL + 78, 'Salidas', '#4ade80'),
                           (ARM, ARM + P, 'Proceso', TXT), (REPO, REPO + ALTO, 'Salidas finales', '#4ade80'), (PROX, PROX + 80, 'Falta', FUTURO)): franja(a, b, txt, col)
    guarda('proceso.svg', w, PROX + 100, [t(x0, 38, 'Qué entró, cómo se procesó y qué salió', TXT, 23, True, 'start'),
           t(x0, 66, 'Los números, del 1 al 7, identifican cada etapa. Todas son de diciembre de 2026.', GRIS, 15, a='start')] + lin + caj + num)


def celular():
    w, tx, x0, cw, y = 440, 26, 56, 370, 126
    s, lin, ini = [t(16, 40, 'Siete etapas, del curso', TXT, 23, True, 'start'), t(16, 68, 'a este repositorio', TXT, 23, True, 'start'), t(16, 94, 'Diciembre de 2026', GRIS, 15, a='start')], [], y
    for n, nom, fecha, col, ent, pr, a, b, con, sal, c, d in ETAPAS:
        s += [numero(tx, y + 6, n, col, 15), t(x0, y + 12, nom, TXT, 19, True, 'start'), t(x0 + cw, y + 12, fecha, GRIS, 15, a='end')]
        y += 30; yp = y + 40 + 31 * len(ent); h = yp + 148 - y
        s += [f'<rect x="{x0}" y="{y}" width="{cw}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-width="1.8"/>', t(x0 + 14, y + 23, 'ENTRA', GRIS, 13, True, 'start')]
        for i, e in enumerate(ent):         # contorno si vino de fuera, rellena si salió de otra etapa
            propia = e in E; cc, txt = (E[e][3], f'{E[e][9]} (etapa {e})') if propia else (FUENTES[e][0], FUENTES[e][4]); yy = y + 32 + 31 * i
            s += [f'<rect x="{x0+12}" y="{yy}" width="260" height="26" rx="13" fill="{cc}" fill-opacity="{1 if propia else .14}" stroke="{cc}" stroke-width="1.5"/>', t(x0 + 142, yy + 18, txt, FONDO if propia else TXT, 14.5, propia)]
        s += [t(x0 + 14, yp + 14, 'PROCESO', GRIS, 13, True, 'start'), t(x0 + 92, yp + 14, f'{pr}, con {con}' if len(pr + con) < 27 else pr, col, 15.5, True, 'start'),
              t(x0 + 14, yp + 36, a, TXT, 15, a='start'), t(x0 + 14, yp + 55, b, TXT, 15, a='start'), t(x0 + 14, yp + 78, 'SALE', GRIS, 13, True, 'start'),
              f'<rect x="{x0+12}" y="{yp+86}" width="{cw-24}" height="52" rx="9" fill="{col}"/>', t(x0 + 26, yp + 108, sal, FONDO, 16.5, True, 'start'), t(x0 + 26, yp + 128, f'{c} {d}', FONDO, 14.5, a='start')]
        y += h + 28
    lin.append(f'<path d="M{tx},{ini}V{y}" stroke="{EJE}" stroke-width="5"/>')
    alto = 44 + 70 * len(HOY)
    s += [f'<rect x="12" y="{y}" width="{w-24}" height="{alto}" rx="14" fill="{CAJA}" stroke="{TXT}" stroke-width="2.4"/>', t(w / 2, y + 28, 'Este repositorio, hoy', TXT, 19, True)]
    for k, (col, para, cant, que, l1, l2) in enumerate(HOY):
        yy = y + 42 + 70 * k
        s += [f'<rect x="22" y="{yy}" width="{w-44}" height="62" rx="10" fill="{FONDO}" stroke="{col}" stroke-width="1.8"/>', t(50, yy + 41, cant, col, 30, True), t(80, yy + 25, que, TXT, 16, True, 'start'),
              t(w - 32, yy + 25, para, col, 13, True, 'end'), t(80, yy + 47, f'{l1} {l2}', GRIS, 14, a='start')]
    y += alto; ini = y; y += 48
    s.append(t(x0, y - 14, 'Falta: todavía sin hacer', FUTURO, 15.5, True, 'start'))
    for n, a, b in PROXIMOS:
        s += [f'<rect x="{x0}" y="{y}" width="{cw}" height="62" rx="12" fill="{FONDO}" stroke="{FUTURO}" stroke-width="1.8" stroke-dasharray="7 6"/>', t(x0 + 14, y + 26, n, TXT, 17, True, 'start'), t(x0 + 14, y + 48, f'{a} {b}', GRIS, 15, a='start')]
        lin.append(futura(f'M{tx},{y+31}H{x0}')); ult = y + 31; y += 74
    lin.append(futura(f'M{tx},{ini}V{ult}'))
    guarda('proceso-celular.svg', w, y + 4, lin + s)


escritorio(); celular()
print(f'{N_CLASES} clases, {N_PREG} preguntas, {N_FUENTES} fuentes, {N_TEMAS} temas, {N_ANIM} animaciones')
