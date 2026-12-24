"""Genera banner.svg: créditos migrando entre etapas NIIF 9 (ilustrativo). Uso: python3 scripts/banner.py"""
from pathlib import Path

CAJAS = [(40, "Etapa 1", "pérdida esperada a 12 meses", "#3fb950"),
         (330, "Etapa 2", "subió el riesgo: toda la vida", "#d29922"),
         (620, "Etapa 3", "deteriorado: toda la vida", "#f85149")]
T = "0;0.2;0.35;0.55;0.7;0.9;1"


def lugar(etapa, i):
    return CAJAS[etapa][0] + 35 + (i % 6) * 38, 165 + (i // 6) * 28


# recorrido de etapas de cada crédito (i = posición fija dentro de la caja)
rutas = {i: [0] * 7 for i in range(18)}
rutas.update({3: [0, 0, 1, 1, 2, 2, 0], 8: [0, 1, 1, 2, 2, 2, 0], 13: [0, 0, 1, 1, 0, 0, 0],
              16: [0, 1, 1, 1, 1, 0, 0]})

s = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300" font-family="system-ui,sans-serif">',
     '<rect width="900" height="300" rx="14" fill="#0d1117"/>',
     '<text x="40" y="42" fill="#e6edf3" font-size="24" font-weight="700">ML para Riesgo de Crédito</text>',
     '<text x="40" y="66" fill="#8b949e" font-size="15">NIIF 9 · pérdida esperada = PD × LGD × EAD</text>']
for x, nombre, nota, color in CAJAS:
    s.append(f'<rect x="{x}" y="90" width="240" height="180" rx="10" fill="{color}" fill-opacity="0.07" stroke="{color}"/>'
             f'<text x="{x + 120}" y="117" fill="{color}" font-size="18" font-weight="700" text-anchor="middle">{nombre}</text>'
             f'<text x="{x + 120}" y="138" fill="#8b949e" font-size="13" text-anchor="middle">{nota}</text>')
for i, ruta in rutas.items():
    pos = [lugar(e, i) for e in ruta]
    colores = ";".join(CAJAS[e][3] for e in ruta)
    x, y = pos[0]
    s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="{CAJAS[0][3]}">' + "".join(
        f'<animate attributeName="{attr}" values="{vals}" keyTimes="{T}" dur="12s" repeatCount="indefinite"/>'
        for attr, vals in (("cx", ";".join(str(p[0]) for p in pos)),
                           ("cy", ";".join(str(p[1]) for p in pos)), ("fill", colores))) + "</circle>")
s.append('<text x="860" y="290" fill="#6e7681" font-size="11" text-anchor="end">ilustrativo</text></svg>')
(Path(__file__).parents[1] / 'assets/banner.svg').write_text("\n".join(s), encoding="utf-8")
