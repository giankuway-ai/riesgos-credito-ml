"""Genera proceso.svg y proceso-celular.svg: cómo se construyó el repositorio. Uso: python3 scripts/proceso.py"""
from pathlib import Path

N, V, M = '#fb923c', '#4ade80', '#c084fc'     # fuentes, contenido, publicación
TXT, GRIS, EJE, FONDO, CAJA = '#e6edf3', '#a3acb7', '#30363d', '#0d1117', '#161b22'
DUR = 14
PASOS = [
    (N, 'Reunir', 'El material del curso,', 'ordenado por clase'),
    (V, 'Escribir', '20 clases en 3 módulos,', 'con una guía común'),
    (V, 'Calcular', 'Los ejemplos numéricos', 'se hacen en Python'),
    (M, 'Armar', 'Un HTML por módulo que', 'funciona sin internet'),
    (M, 'Ajustar a celular', 'Índice plegable, tablas en', 'tarjetas y fórmulas listas'),
    (M, 'Publicar', 'GitHub, con un botón de', 'descarga por módulo'),
    (M, 'Animar', '8 animaciones; 7 con', 'ejemplos del material'),
    (N, 'Contrastar', 'Normas y libro en su texto', 'original, con enlaces'),
    (V, 'Ampliar', '12 temas más allá del', 'curso, con su lectura'),
]

# icono animado de cada paso, en 36 x 30; {c} es el color. Sin animación queda dibujado completo
ICONOS = [
    # documentos que se apilan
    '<rect class="cae a" x="2" y="8" width="17" height="21" rx="2"/><rect class="cae b" x="9" y="4" width="17" height="21" rx="2"/>'
    '<g class="cae d"><rect x="16" y="0" width="17" height="21" rx="2"/><path d="M20,6H29M20,11H29M20,16H26"/></g>',
    # libro abierto que se llena
    '<path d="M18,5C13,1 7,1 2,3V26C7,24 13,24 18,28C23,24 29,24 34,26V3C29,1 23,1 18,5V28"/><path class="raya a" pathLength="1" d="M6,10H14"/>'
    '<path class="raya b" pathLength="1" d="M6,16H14"/><path class="raya d" pathLength="1" d="M22,10H30"/><path class="raya d" pathLength="1" d="M22,16H30"/>',
    # barras que se recalculan
    '<path class="sube a" d="M2,28V20H11V28Z" fill="{c}"/><path class="sube b" d="M13,28V6H22V28Z" fill="{c}"/><path class="sube d" d="M24,28V13H33V28Z" fill="{c}"/>',
    # piezas que entran en la página
    '<rect x="2" y="1" width="32" height="28" rx="3"/><path d="M2,8H34"/><rect class="entra a" x="6" y="12" width="10" height="13" fill="{c}"/>'
    '<rect class="entra b" x="20" y="12" width="10" height="5" fill="{c}"/><rect class="entra d" x="20" y="20" width="10" height="5" fill="{c}"/>',
    # celular con visto bueno
    '<rect x="9" y="0" width="18" height="29" rx="3"/><path class="raya a" pathLength="1" stroke-width="2.6" d="M13,15l4,4l7,-9"/>',
    # flecha que sube
    '<path d="M4,20V28H32V20"/><path class="vuela" d="M18,21V3M11,10L18,3L25,10"/>',
    # curva que se dibuja
    '<path d="M2,1V28H34"/><path class="raya a" pathLength="1" d="M4,25C12,25 13,6 19,6S27,20 34,21"/>',
    # lupa con visto bueno
    '<circle cx="14" cy="13" r="11"/><path d="M22,21L31,29"/><path class="raya a" pathLength="1" stroke-width="2.6" d="M9,13l4,4l7,-8"/>',
    # un tema que se abre en tres
    '<circle cx="5" cy="15" r="4" fill="{c}"/><path class="raya a" pathLength="1" d="M9,15H27"/><path class="raya b" pathLength="1" d="M9,15C18,15 17,4 27,4"/>'
    '<path class="raya d" pathLength="1" d="M9,15C18,15 17,26 27,26"/><circle cx="31" cy="4" r="3.5"/><circle cx="31" cy="15" r="3.5"/><circle cx="31" cy="26" r="3.5"/>',
]
RITMO = {'vuela': 2.4}                                 # segundos; el resto, 4.2
MINI = {
    'cae': '0%,8%{opacity:0;transform:translateY(-8px)}22%,92%{opacity:1;transform:none}100%{opacity:0}',
    'gota': '0%{opacity:0;transform:none}15%{opacity:1}55%{opacity:1;transform:translate(var(--x,4px),16px)}70%,100%{opacity:0;transform:translate(var(--x,4px),20px)}',
    'raya': '0%,8%{stroke-dashoffset:1}35%,90%{stroke-dashoffset:0}100%{stroke-dashoffset:1}',
    'entra': '0%,8%{opacity:0;transform:translateY(-14px)}28%,92%{opacity:1;transform:none}100%{opacity:0}',
    'sube': '0%,8%{transform:scaleY(0)}28%,92%{transform:none}100%{transform:scaleY(0)}',
    'vuela': '0%,100%{transform:translateY(3px)}50%{transform:translateY(-2px)}',
}


def genera(archivo, w, cols, cw, ch, gx, gy, x0, y0):
    filas = -(-len(PASOS) // cols)
    h = y0 + filas * ch + (filas - 1) * gy + 24
    css, cajas, flechas, xy = [], [], [], []
    for i in range(len(PASOS)):
        f, c = divmod(i, cols)
        c = c if f % 2 == 0 else cols - 1 - c              # recorrido en zigzag
        xy.append((x0 + c * (cw + gx), y0 + f * (ch + gy)))
    for i, (col, titulo, a, b) in enumerate(PASOS):
        x, y = xy[i]
        an = cols * cw + (cols - 1) * gx if i == len(PASOS) - 1 and i % cols == 0 else cw   # sola en su fila: a todo el ancho
        t = 3 + 7 * i
        css.append(f'@keyframes p{i}{{0%,{t}%{{opacity:0}}{t+3}%,96%{{opacity:1}}99%,100%{{opacity:0}}}}')
        cajas.append(
            f'<rect x="{x}" y="{y}" width="{an}" height="{ch}" rx="12" fill="{CAJA}" stroke="{EJE}"/>'
            f'<circle cx="{x+30}" cy="{y+31}" r="15" fill="{EJE}"/>'
            f'<g class="p{i}"><rect x="{x}" y="{y}" width="{an}" height="{ch}" rx="12" fill="{col}" fill-opacity=".08" stroke="{col}" stroke-width="2"/>'
            f'<circle cx="{x+30}" cy="{y+31}" r="15" fill="{col}" fill-opacity=".3" stroke="{col}" stroke-width="1.5"/></g>'
            f'<text x="{x+30}" y="{y+36.5}" fill="{TXT}" font-size="15" font-weight="700" text-anchor="middle">{i+1}</text>'
            f'<text x="{x+54}" y="{y+37}" fill="{TXT}" font-size="18" font-weight="700">{titulo}</text>'
            f'<text x="{x+18}" y="{y+68}" fill="{GRIS}" font-size="15">{a}</text>'
            f'<text x="{x+18}" y="{y+88}" fill="{GRIS}" font-size="15">{b}</text>'
            f'<g class="ico" transform="translate({x+an-50},{y+15})" fill="none" stroke="{col}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONOS[i].replace("{c}", col)}</g>')
        if i:
            px, py = xy[i - 1]
            if py == y:
                s = 1 if x > px else -1
                ini, fin = (px + cw + 5, x - 5) if s > 0 else (px - 5, x + cw + 5)
                cy = y + ch / 2
                d = f'M{ini},{cy}H{fin}M{fin-6*s},{cy-5}L{fin},{cy}L{fin-6*s},{cy+5}'
            else:
                cx, fin = x + cw / 2, y - 5
                d = f'M{cx},{py+ch+5}V{fin}M{cx-5},{fin-6}L{cx},{fin}L{cx+5},{fin-6}'
            linea = f'<path d="{d}" fill="none" stroke-width="2.2" stroke-linecap="round" stroke="'
            flechas.append(f'{linea}{EJE}"/><g class="p{i}">{linea}{col}"/></g>')
    usos = ''.join(f'.p{i}{{animation:p{i} {DUR}s linear infinite}}' for i in range(len(PASOS)))
    css += [f'@keyframes {n}{{{k}}}' for n, k in MINI.items()]
    usos += ''.join(f'.{n}{{animation:{n} {RITMO.get(n, 4.2)}s ease-in-out infinite}}' for n in MINI)
    usos += '.a{animation-delay:0s}.b{animation-delay:.35s;--x:-4px}.d{animation-delay:.7s}'
    fijo = '.raya{stroke-dasharray:1}.sube{transform-box:fill-box;transform-origin:bottom;fill-opacity:.35}.cae{fill:#161b22}'
    (Path(__file__).parents[1] / 'assets' / archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n'
        f'<title>Cómo se construyó este repositorio, en nueve pasos</title>\n'
        f'<style>{fijo}{"".join(css)}@media (prefers-reduced-motion:no-preference){{{usos}}}</style>\n'
        f'<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n'
        f'<text x="{x0}" y="42" fill="{TXT}" font-size="22" font-weight="700">Del curso a este repositorio</text>\n'
        + '\n'.join(flechas + cajas) + '\n</svg>\n', encoding='utf-8')


genera('proceso.svg', 900, 3, 256, 108, 30, 34, 36, 66)
genera('proceso-celular.svg', 440, 1, 392, 104, 0, 26, 24, 66)
