"""Genera mapa.svg y mapa-celular.svg: qué hay más allá del curso y de qué clase sale. Uso: python3 assets/mapa.py"""
from pathlib import Path

TXT, GRIS, FONDO, CAJA, DUR = '#e6edf3', '#a3acb7', '#0d1117', '#161b22', 12
# color, módulo, temas: título, dos líneas, de qué clase sale
MODULOS = [
    ('#fb923c', 'Desde Provisiones', [
        ('Supervivencia', '¿Cuándo cae cada cliente,', 'según sus características?', 'clase 5'),
        ('Riesgos en competencia', '¿Y si puede caer o cancelar,', 'pero no las dos cosas?', 'clases 5 y 8'),
        ('Regresión para la LGD', 'Pérdidas entre 0 y 1 que', 'se amontonan en los extremos', 'clase 7'),
        ('Pocos defaults', '¿Qué PD pongo si casi', 'nadie ha caído?', 'clase 4'),
        ('Escenarios macro', 'Variables que comparten', 'una tendencia de largo plazo', 'clase 6'),
        ('Riesgo climático', 'De un ajuste puntual a', 'una gestión permanente', 'clase 10')]),
    ('#22d3ee', 'Desde Pricing', [
        ('Efecto causal del precio', '¿Cuántos se van por la tasa', 'y no por otra cosa?', 'clase 4'),
        ('Precios que aprenden', 'Probar tasas sin perder', 'tanto mientras aprendo', 'clases 4 y 5'),
        ('Capital de cartera', '¿De dónde sale la fórmula', 'de Basilea y qué supone?', 'clase 2')]),
    ('#4ade80', 'Desde Proyecto', [
        ('Rechazados', '¿Cómo corrijo que solo vi', 'pagar a los aprobados?', 'clase 1'),
        ('Equidad del modelo', '¿Trata peor a algún grupo', 'sin usar esa variable?', 'clase 3'),
        ('Contrafactuales', '¿Qué debe cambiar el cliente', 'para que lo aprueben?', 'clases 4 y 5')]),
]


def dibuja(archivo, w, cols, cw, ch, g, x0, ft, fl):
    y, capas, css, usos = 62, [], '', ''
    for n, (col, modulo, temas) in enumerate(MODULOS):
        s = f'<text x="{x0}" y="{y+16}" fill="{col}" font-size="{fl+2}" font-weight="700">{modulo}</text>'
        y += 30
        for i, (titulo, a, b, clase) in enumerate(temas):
            x, yy = x0 + (i % cols) * (cw + g), y + (i // cols) * (ch + 14)
            s += (f'<rect x="{x}" y="{yy}" width="{cw}" height="{ch}" rx="11" fill="{CAJA}" stroke="{col}" stroke-opacity=".55" stroke-width="1.5"/>'
                  f'<text x="{x+14}" y="{yy+27}" fill="{TXT}" font-size="{ft}" font-weight="700">{titulo}</text>'
                  f'<text x="{x+14}" y="{yy+50}" fill="{GRIS}" font-size="{fl}">{a}</text>'
                  f'<text x="{x+14}" y="{yy+70}" fill="{GRIS}" font-size="{fl}">{b}</text>'
                  f'<text x="{x+14}" y="{yy+94}" fill="{col}" font-size="{fl}" font-weight="600">Sale de: {clase}</text>')
        y += -(-len(temas) // cols) * (ch + 14) + 16
        t = 4 + 15 * n
        css += f'@keyframes n{n}{{0%,{t}%{{opacity:.25}}{t+7}%,95%{{opacity:1}}100%{{opacity:.25}}}}'
        usos += f'.n{n}{{animation:n{n} {DUR}s ease-in-out infinite}}'
        capas.append(f'<g class="n{n}">{s}</g>')
    Path(__file__).with_name(archivo).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {y}" font-family="system-ui,sans-serif">\n'
        f'<title>Doce temas más allá del curso y la clase de la que sale cada uno</title>\n'
        f'<style>{css}@media (prefers-reduced-motion:no-preference){{{usos}}}</style>\n'
        f'<rect width="{w}" height="{y}" rx="14" fill="{FONDO}"/>\n'
        f'<text x="{x0}" y="40" fill="{TXT}" font-size="22" font-weight="700">¿Y después del curso?</text>\n'
        + '\n'.join(capas) + '\n</svg>\n', encoding='utf-8')


dibuja('mapa.svg', 960, 3, 288, 108, 20, 28, 17, 14.5)
dibuja('mapa-celular.svg', 440, 1, 400, 108, 0, 20, 19, 16)
