"""Ejecuta el código de un tema extra, sección por sección, y guarda lo que imprime.

Uso: uv run --with lifelines,statsmodels python scripts/salidas.py supervivencia
Lee mas-alla/TEMA.py, separado con «# %% nombre», y mas-alla/trabajo/TEMA_valores.py, que llena V con
las cifras y figuras del texto. Escribe mas-alla/trabajo/TEMA.json, de donde las toma construir.py.
"""
import contextlib, io, json, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def lineas(series, xs, alto=300, ancho=640, eje_x='mes', sufijo='%', titulo='', cada=6):
    """Gráfico de líneas en SVG. series: (nombre, valores, color, punteada). El nombre va al final de su línea."""
    x0, y0, w, h = 48, 16, ancho - 230, alto - 56
    tope = max(max(v) for _, v, *_ in series); paso = next(p for p in (.5, 1, 2, 5, 10, 20, 50, 100) if tope / p <= 6); tope = paso * -(-tope // paso)
    X = lambda x: x0 + w * (x - xs[0]) / (xs[-1] - xs[0]); Y = lambda v: y0 + h * (1 - v / tope)
    s = [f'<svg viewBox="0 0 {ancho} {alto}" role="img" font-family="system-ui,sans-serif" font-size="13"><title>{titulo}</title>']
    k = 0
    while k * paso <= tope + 1e-9:
        s.append(f'<path d="M{x0},{Y(k*paso):.1f}H{x0+w}" stroke="#e5e1d6"/><text x="{x0-8}" y="{Y(k*paso)+4:.1f}" text-anchor="end" fill="#6a6f7c">{k*paso:g}{sufijo}</text>'); k += 1
    s += [f'<text x="{X(x):.1f}" y="{y0+h+20}" text-anchor="middle" fill="#6a6f7c">{x}</text>' for x in xs if x % cada == 0 or x == xs[0]]
    s.append(f'<text x="{x0+w/2}" y="{alto-4}" text-anchor="middle" fill="#6a6f7c">{eje_x}</text>')
    fin = sorted((Y(v[-1]), n, c) for n, v, c, _ in series); y = -99
    for n, v, c, punteada in series:
        s.append(f'<path d="M' + 'L'.join(f'{X(a):.1f},{Y(b):.1f}' for a, b in zip(xs, v)) + f'" fill="none" stroke="{c}" stroke-width="2.4"' + (' stroke-dasharray="6 5"' if punteada else '') + '/>')
    for yy, n, c in fin:
        y = max(yy + 4, y + 17); s.append(f'<text x="{x0+w+8}" y="{y:.1f}" fill="{c}" font-weight="600">{n}</text>')
    return ''.join(s) + '</svg>'


if __name__ == '__main__':
    tema = sys.argv[1]; T = RAIZ / 'mas-alla' / 'trabajo'
    g, bloques = {'V': {}, 'lineas': lineas}, {}
    for trozo in (RAIZ / 'mas-alla' / f'{tema}.py').read_text(encoding='utf-8').split('# %% ')[1:]:
        nombre, codigo = trozo.split('\n', 1)
        sale = io.StringIO()
        with contextlib.redirect_stdout(sale), contextlib.redirect_stderr(io.StringIO()): exec(compile(codigo, nombre, 'exec'), g)
        bloques[nombre.strip()] = {'codigo': codigo.strip(), 'salida': sale.getvalue().rstrip()}
    exec(compile((T / f'{tema}_valores.py').read_text(encoding='utf-8'), 'valores', 'exec'), g)
    (T / f'{tema}.json').write_text(json.dumps({'bloques': bloques, 'valores': {k: str(v) for k, v in g['V'].items()}}, ensure_ascii=False, indent=1), encoding='utf-8')
    print(tema, len(bloques), 'secciones,', len(g['V']), 'valores')
