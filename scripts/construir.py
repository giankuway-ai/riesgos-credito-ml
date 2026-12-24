#!/usr/bin/env python3
"""Arma un HTML autocontenido por módulo con los fragmentos de contenido/<módulo>/trabajo/*.html (en orden).

Uso: python3 scripts/construir.py [módulo o tema extra]
Reutiliza estilos y KaTeX de ../../estadistica-no-parametrica/html.
"""
import base64, glob, json, os, re, subprocess, sys
import html as H

AQUI = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # raíz del repositorio
BASE = os.path.join(AQUI, "../../estadistica-no-parametrica/html")
leer = lambda *p: open(os.path.join(*p), encoding="utf8").read()
MODULOS = {"provisiones": "Provisiones y NIIF 9", "pricing": "Pricing de créditos",
           "proyecto": "Proyecto: construcción del modelo"}
EXTRAS = {"supervivencia": "Supervivencia: cuándo cae cada cliente",
          "lgd": "Regresión para la LGD: cuánto se pierde",
          "precio_causal": "Efecto causal del precio: qué pasa si cambio la tasa",
          "precios_que_aprenden": "Precios que aprenden: probar tasas mientras vendes",
          "rechazados": "Inferencia de rechazados: aprender de los aprobados",
          "contrafactuales": "Explicaciones contrafactuales: qué tendría que cambiar"}
EXTRA_PY = """
pre.salida::before{content:"lo que imprime"}
main details.codigo-py>:not(summary){margin:0}main details.codigo-py pre{border:0;border-radius:0}
main details.codigo-py{margin:14px 0 0}main details.codigo-py+pre.salida{margin-top:8px}
"""
EXTRA = """
nav.toc a.sub{display:none}nav.toc a.sub.ver{display:block}
nav.toc a.clase{font-weight:600}nav.toc a.clase::before{content:"▸ ";font-size:.8em}nav.toc a.clase.abierta::before{content:"▾ "}
@media(max-width:900px){nav.toc a.sub.ver{display:none}nav.toc a.clase::before{content:none}}
.ruta{margin:14px 0}
.etapa{border:1px solid var(--li);border-radius:12px;background:#fff;padding:10px 12px}
.etapa>b{display:block;font-size:.75rem;letter-spacing:.07em;text-transform:uppercase;color:var(--su);margin-bottom:8px}
.etapa>div{display:flex;gap:6px;align-items:stretch}
.etapa a{flex:1;min-width:0;border:1px solid #b7ddd6;background:#effaf7;border-radius:8px;padding:7px 10px;text-decoration:none;color:var(--tx);line-height:1.3}
.etapa a:hover{background:#dff3ee;border-color:var(--ac)}
.etapa a small,.etapa a strong,.etapa a span{display:block}
.etapa a small{color:var(--ac);font-weight:700;font-size:.72rem}
.etapa a strong{font-size:.9rem}
.etapa a span{color:var(--su);font-size:.8rem;margin-top:2px}
.etapa i{align-self:center;color:var(--su);font-style:normal}
.paso{text-align:center;color:var(--ac);padding:4px 0}.paso span{font-size:.82rem;color:var(--su)}
@media(max-width:700px){.etapa>div{flex-direction:column}.etapa i{transform:rotate(90deg)}}
nav.toc a.clase[href="#mapa"]::before{content:none}
svg{max-width:100%;height:auto}
main details,main details.ejemplo{display:block;background:#fff;border:1px solid var(--li);border-radius:10px;padding:0;margin:10px 0;overflow:hidden;transition:border-color .15s,box-shadow .15s}
main details:hover{border-color:#9fd3ca}
main details[open]{border-color:var(--ac);box-shadow:0 2px 10px rgba(15,118,110,.10)}
main details>summary,main details.ejemplo>summary,main details.res>summary{display:flex;gap:12px;align-items:flex-start;list-style:none;cursor:pointer;padding:12px 16px;color:var(--tx);font-size:.97rem;font-weight:600;line-height:1.45}
main details>summary::-webkit-details-marker{display:none}
main details>summary::before{content:"+";flex:none;width:22px;height:22px;border-radius:50%;background:#e6f4f1;color:var(--ac);display:grid;place-items:center;font-weight:700;line-height:1}
main details[open]>summary{background:#f0f9f7;border-bottom:1px solid #cfe7e2}
main details[open]>summary::before{content:"−";background:var(--ac);color:#fff}
main details>:not(summary){margin-left:50px;margin-right:16px}
button.todas{font:600 13px system-ui;color:var(--ac);background:#fff;border:1px solid #b7ddd6;border-radius:99px;padding:4px 14px;cursor:pointer}
@media(max-width:600px){main details>:not(summary){margin-left:16px}}
html{-webkit-text-size-adjust:100%;text-size-adjust:100%}
#ver-toc,.desliza{display:none}
nav.toc label{display:block;margin:0 0 8px;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--su)}
@media(max-width:900px){
nav.toc{position:sticky;top:0;z-index:5;background:var(--bg);max-height:70vh;overflow:auto;padding:0}
nav.toc label{margin:0;padding:12px 0;cursor:pointer}
nav.toc label::after{content:" · índice ▾";color:var(--ac)}
#ver-toc:not(:checked)~a{display:none!important}
html{scroll-padding-top:56px}}
@media(max-width:600px){
.svgw{overflow-x:auto}
.svgw svg{min-width:var(--w)}
.desliza{display:block;margin:8px 0 0;font-size:.78rem;color:var(--su)}
.katex-display>.katex{font-size:1.05em}
.katex-display{overflow-x:auto;overflow-y:hidden;padding:2px 0}
table{font-size:.85rem}th,td{padding:5px 6px}
td.n{white-space:nowrap}
.ejemplo{padding-left:10px;padding-right:10px}
.scroll table:not(.fichas) tr>:first-child{position:sticky;left:0;background:#f7faf9;z-index:1;max-width:38vw}
table.fichas,table.fichas thead,table.fichas tbody,table.fichas tr,table.fichas td,table.fichas th{display:block;width:auto;text-align:left;white-space:normal}
table.fichas{border:0}
table.fichas tr:first-child{display:none}
table.fichas tr{border:1px solid #cbd5e1;border-radius:8px;background:#fff;margin:0 0 10px;overflow:hidden}
table.fichas tbody tr:first-child{display:block}
table.fichas>tr:first-child,table.fichas thead tr,table.fichas>tbody:first-child>tr:first-child{display:none}
table.fichas td,table.fichas th{border:0;border-top:1px solid #eef2f2;max-width:none}
table.fichas tr>:first-child{border-top:0;background:#eef7f5;font-weight:700}
table.fichas td[data-l]::before{content:attr(data-l);display:block;font-size:.68rem;letter-spacing:.06em;text-transform:uppercase;color:#0f766e;font-weight:700}
}
h3 small{display:block;font-size:.85rem;font-weight:500;color:var(--su)}
.arriba{display:none}
@media(max-width:900px){.arriba{display:grid;place-items:center;position:fixed;right:14px;bottom:18px;width:44px;height:44px;border-radius:50%;background:var(--ac);color:#fff;text-decoration:none;font-size:1.3rem;box-shadow:0 2px 8px rgba(0,0,0,.25);opacity:.85;z-index:6}}
"""

# Aspecto común con el repo de estadística bayesiana: fondo cálido, títulos con serifa y una tarjeta por sección.
TEMA = """
:root{--tx:#23262f;--su:#6a6f7c;--bg:#f5f4f0;--li:#e7e4dc;--ac:#2d3142;--p:#15803d;--v:#0e7490;--cod:#f8f7f3;--titulo:"Source Serif 4","Source Serif Pro",Charter,Georgia,serif;--sombra:0 1px 2px #0000000a,0 12px 32px #2d31420d}
body{font:16px/1.75 Inter,"Segoe UI",system-ui,-apple-system,Roboto,sans-serif}
.pagina{grid-template-columns:288px minmax(0,1fr);max-width:none;margin:0;padding:0;gap:0}
main{padding:36px clamp(14px,4vw,56px) 80px;max-width:1240px}
nav.toc{height:100vh;background:#fbfaf7;border-right:1px solid var(--li);padding:26px 16px;font-size:13px;line-height:1.45}
nav.toc label{font:700 17px var(--titulo);letter-spacing:0;text-transform:none;color:var(--tx);margin:0 8px 14px}
nav.toc a,nav.toc a.clase{border:0;border-radius:8px;padding:6px 10px;color:#4b505c;font-weight:400;margin:1px 0}
nav.toc a.clase{display:grid;grid-template-columns:20px 1fr;font-weight:500}
nav.toc a.clase::before,nav.toc a.clase.abierta::before,nav.toc a.clase[href="#mapa"]::before{content:attr(data-n);color:#6a6f7c;font-size:1em}
nav.toc a:hover{background:#efede6;color:var(--tx)}
nav.toc a.sub{padding:4px 10px 4px 30px;font-size:12.5px;color:var(--su)}
nav.toc a.clase.abierta{background:var(--ac);color:#fff}nav.toc a.clase.abierta::before{color:#c3c7d3}
header{background:#fff;border:1px solid var(--li);border-radius:20px;box-shadow:var(--sombra);padding:28px 32px}
header h1{font:700 clamp(26px,3.4vw,38px)/1.2 var(--titulo);margin:8px 0 0}
header p.chip{margin:0}.chip{background:#eef3ff;color:#1d4ed8;border:1px solid #cfdcfb}
h2{display:flex;flex-wrap:wrap;align-items:center;gap:0 14px;border:0;padding:0;margin:52px 0 16px;font:700 23px/1.3 var(--titulo)}
h2::after{content:"";flex:1;min-width:30px;height:1px;background:#d9d5ca}
h2 small{order:1;flex-basis:100%;font:400 14px/1.5 Inter,"Segoe UI",system-ui,sans-serif}
article{background:#fff;border:1px solid var(--li);border-radius:18px;box-shadow:var(--sombra);padding:26px 32px;margin:0 0 20px}
article>:first-child{margin-top:0}article>:last-child{margin-bottom:0}
h3{font:700 19px/1.35 var(--titulo);margin:0 0 12px}
h3 small{font:400 14px/1.5 Inter,"Segoe UI",system-ui,sans-serif;margin-top:2px}
h3 .num{display:inline-grid;place-items:center;width:30px;height:30px;margin-right:10px;border-radius:50%;background:#efede6;font:700 13px Inter,"Segoe UI",system-ui,sans-serif;vertical-align:2px}
h3.connum{position:relative;padding-left:42px;min-height:30px}h3.connum .num{position:absolute;left:0;top:-2px;margin:0}
h4{color:var(--tx);font-size:15.5px;margin:24px 0 6px}
a{color:#1d4ed8}
table{border-collapse:separate;border-spacing:0;border:1px solid var(--li);border-radius:12px;overflow:hidden;font-size:14.5px;background:#fff}
th,td{border:0;border-bottom:1px solid var(--li);padding:8px 12px}
tr:last-child>td{border-bottom:0}
th{background:#f5f3ed;color:var(--su);font-size:12.5px}
.formula{background:#f8f7f3;border-radius:10px;padding:6px 16px;margin:14px 0}
.caja{border:1px solid #cfe5d5;border-left:4px solid var(--p);background:#eef6f0;border-radius:12px;padding:12px 18px}
.caja.ojo{border-color:#f0dfae;border-left-color:#d97706;background:#fff4d6}
.ejemplo,main details.ejemplo{border:1px solid #eadfc4;background:#faf6ec;border-radius:12px}
.ejemplo{padding:4px 18px 10px}
.ejemplo>b.t{color:#7c5a12}
.ficha{border-radius:12px;background:var(--li)}
.ficha>div b{display:inline;font-size:inherit;letter-spacing:0;text-transform:none;color:inherit;margin:0}
.ficha>div>b:first-child{display:block;font-size:.72rem;letter-spacing:.07em;text-transform:uppercase;color:var(--v);margin-bottom:2px}
.ficha>div.wide{background:#faf9f5}
main details,main details.ejemplo{background:#fff;border:1px solid var(--li);border-radius:12px;padding:0}
main details:hover{border-color:#c9c4b6}
main details[open]{border-color:#b9b4a6;box-shadow:none}
main details>summary::before{background:#efede6;color:var(--ac)}
main details[open]>summary{background:#faf9f5;border-bottom-color:var(--li)}
button.todas{color:var(--ac);border-color:#d9d5ca}
.etapa{border-radius:18px;box-shadow:var(--sombra);padding:14px 16px;border-color:var(--li)}
.etapa a{border-color:#cfdcfb;background:#f3f6ff;border-radius:12px;padding:9px 12px}
.etapa a:hover{background:#e6edff;border-color:#1d4ed8}
.etapa a small{color:#1d4ed8}.paso{color:var(--su)}
pre.salida{background:#23262f;color:#e7e4dc}
.arriba{display:grid;place-items:center;position:fixed;right:18px;bottom:18px;width:44px;height:44px;border-radius:50%;background:var(--ac);color:#fff;text-decoration:none;font-size:1.2rem;box-shadow:0 2px 8px #0004;z-index:6}
@media(max-width:900px){
.pagina{display:block}
main{padding:16px 14px 80px}
nav.toc{height:auto;background:#fbfaf7;border-right:0;border-bottom:1px solid var(--li);padding:0 14px}
nav.toc label{margin:0;padding:12px 0;font-size:16px}
nav.toc label::after{color:var(--su);font:500 13px Inter,system-ui,sans-serif}
nav.toc a.clase::before{content:attr(data-n)}
nav.toc a.clase{padding:10px}
header{padding:20px 18px}
article{padding:20px 16px;border-radius:16px}
h2{margin:36px 0 14px}}
@media(max-width:600px){
th,td{padding:6px 8px}table{font-size:13.5px}
.formula{padding:4px 10px}
.ejemplo{overflow-x:auto}
.scroll table:not(.fichas) tr>:first-child{background:#faf9f5}
table.fichas{overflow:visible;background:none}
table.fichas tr{border-color:var(--li);border-radius:12px}
table.fichas td,table.fichas th{border-top-color:#f0eee7}
table.fichas tr>:first-child{background:#f5f3ed}
table.fichas td[data-l]::before{color:var(--v)}}
.fuentes li{margin:.6em 0;overflow-wrap:anywhere}
@media print{article,header{box-shadow:none}.arriba{display:none}}
"""


def katex_css():
    css = leer(BASE, "vendor/katex.min.css")
    def fuente(m):
        b = base64.b64encode(open(os.path.join(BASE, "vendor/fonts", os.path.basename(m.group(1))), "rb").read()).decode()
        return f"url(data:font/woff2;base64,{b}) format('woff2')"
    css = re.sub(r"url\((fonts/[^)]+\.woff2)\) format\([\"']woff2[\"']\)", fuente, css)
    return re.sub(r",url\(fonts/[^)]+\) format\([\"'](?:woff|truetype)[\"']\)", "", css)


# Mapa de cada módulo: etapas en orden; cada etapa = (título, [(n.º de clase, tema, pregunta que responde)], qué entrega)
MAPAS = {
"provisiones": [
 ("Las reglas del juego", [(1, "Fundamentos NIIF 9", "¿Qué se provisiona y por qué?"), (2, "Staging y SICR", "¿12 meses o toda la vida?")], "la fórmula del ECL y las piezas a construir"),
 ("PD: ¿va a caer?", [(3, "Base de la PD", "¿Con qué datos?"), (4, "Scorecard 12 meses", "¿Quién y cuántos?"), (5, "PD lifetime", "¿En qué momento?"), (6, "Forward looking", "¿Y si cambia la economía?")], "PD por escenario y periodo"),
 ("Cuánto se pierde", [(7, "LGD", "¿Qué fracción pierdo?"), (8, "EAD", "¿Cuánto me deberá?")], "LGD y EAD"),
 ("Ensamblaje", [(9, "Motor de ECL", "PD × LGD × EAD, con stages y escenarios")], "la provisión de cada cuenta"),
 ("Control", [(10, "Backtesting y gestión", "¿Acertamos? ¿Por qué subió el gasto?")], "seguimiento y overlays"),
],
"pricing": [
 ("Lado del banco: cuánto cuesta prestar", [(1, "Estructura del precio", "¿De qué está hecha la tasa?"), (2, "PLV, riesgo y capital", "¿Cuánto gana el crédito en su vida?"), (3, "Usos del PLV", "¿Cuál es el precio mínimo y quién lo autoriza?")], "rentabilidad y piso de tasa"),
 ("Lado del cliente: cuánto acepta", [(4, "Elasticidad y WTP", "¿Qué probabilidad hay de que tome la oferta?")], "curva de aceptación"),
 ("Juntar ambos lados", [(5, "Optimización de tasas", "¿Qué tasa maximiza el beneficio esperado?")], "tasa óptima y monitoreo"),
],
"proyecto": [
 ("Diseñar", [(1, "Problema y diseño", "¿Qué se predice y sobre quién?")], "target, ventanas y exclusiones"),
 ("Preparar los datos", [(2, "Exploración y default", "¿Qué dicen los datos?"), (3, "Variables y logística", "¿Cuáles entran y cómo?")], "variables y modelo base"),
 ("Mejorar el modelo", [(4, "LightGBM y SHAP", "¿Se puede ordenar mejor y explicarlo?")], "modelo retador"),
 ("Decidir y entregar", [(5, "Comparar y calibrar", "¿Cuál se queda y qué probabilidad da?")], "PD calibrada"),
],
}


def mapa(mod):
    h = ['<h2 id="mapa">Mapa del curso<small>Se lee de arriba hacia abajo; toca una clase para ir a ella</small></h2><div class="ruta">']
    for i, (etapa, clases, entrega) in enumerate(MAPAS[mod]):
        if i:
            h.append(f'<div class="paso">↓ <span>{MAPAS[mod][i-1][2]}</span></div>')
        h.append(f'<div class="etapa"><b>{etapa}</b><div>')
        union = "+" if etapa == "Cuánto se pierde" else "→"  # LGD y EAD van en paralelo
        h.append(f'<i>{union}</i>'.join(f'<a href="#c{n}"><small>Clase {n}</small><strong>{t}</strong><span>{q}</span></a>' for n, t, q in clases))
        h.append('</div></div>')
    h.append(f'<div class="paso">↓ <span>{MAPAS[mod][-1][2]}</span></div></div>')
    return "".join(h)


def diagramas(cuerpo):
    """En el celular los SVG anchos no se encogen: se deslizan hacia los lados."""
    def envolver(m):
        vb = re.search(r'viewBox="\s*[\d.-]+[ ,]+[\d.-]+[ ,]+([\d.]+)', m.group(0))
        if not vb or float(vb.group(1)) <= 420:
            return m.group(0)
        return (f'<p class="desliza">Desliza el diagrama hacia los lados →</p>'
                f'<div class="svgw" style="--w:{round(float(vb.group(1)) * .85)}px">{m.group(0)}</div>')
    return re.sub(r"<svg\b.*?</svg>", envolver, cuerpo, flags=re.S)


def tablas(cuerpo):
    """Tablas de texto anchas: en el celular cada fila es una tarjeta. Las numéricas se deslizan."""
    sys.path.insert(0, BASE)
    from movil import fichas
    def una(m):
        t = m.group(0)
        filas = re.findall(r"<tr>.*?</tr>", t, re.S)
        if len(filas) < 2 or len(filas) != len(re.findall(r"<tr\b", t)) or "colspan" in t or "rowspan" in t:
            return t
        celdas = [re.findall(r"<t[dh]\b[^>]*>(.*?)</t[dh]>", f, re.S) for f in filas]
        n = len(celdas[0])
        if n < 3 or any(len(c) != n for c in celdas) or filas[0].count("<th") != n or "\\" in filas[0]:
            return t
        textos = [len(re.sub(r"<[^>]+>", "", c)) for fila in celdas[1:] for c in fila[1:]]
        if sum(textos) / len(textos) <= 18:
            return t
        # la primera celda de cada tarjeta también dice de qué columna viene (p. ej. "Stage: 1")
        primero = H.escape(H.unescape(re.sub(r"<[^>]+>|\$", "", celdas[0][0])).strip())
        return re.sub(r"(<tr>\s*)<td\b", lambda m: f'{m.group(1)}<td data-l="{primero}"', fichas(t))
    return re.sub(r"<table\b.*?</table>", una, cuerpo, flags=re.S)


def indice(cuerpo):
    """Índice escrito en el HTML, para que exista aunque el visor no ejecute JavaScript."""
    enlaces = []
    def titulo(m):
        nivel, attrs, dentro = m.groups()
        propio = re.search(r'\sid="([^"]+)"', attrs)
        ident = propio.group(1) if propio else f"s{len(enlaces)}"
        texto = re.sub(r"<[^>]+>", "", dentro.split("<small")[0]).strip()
        clase = re.fullmatch(r"c(\d+)", ident)
        if clase:  # el número va en su propia columna
            texto = re.sub(r"^Clase \d+\s*[—–:-]\s*", "", texto)
        numero = f' data-n="{clase.group(1) if clase else "◆"}"' if nivel == "2" else ""
        enlaces.append(f'<a class="{"clase" if nivel == "2" else "sub"}"{numero} href="#{ident}"><span>{texto}</span></a>')
        return f'<h{nivel}{attrs if propio else attrs + f" id={chr(34)}{ident}{chr(34)}"}>{dentro}</h{nivel}>'
    cuerpo = re.sub(r"<h([23])\b([^>]*)>(.*?)</h\1>", titulo, cuerpo, flags=re.S)
    return "".join(enlaces), cuerpo


def tarjetas(cuerpo):
    """Cada sección (h3) y lo que la sigue va en una tarjeta. Solo corta en títulos que no estén dentro de otro bloque."""
    hondo, cortes = 0, []
    for m in re.finditer(r"<(/?)(div|section|details|figure|ul|ol|table|h2|h3)\b[^>]*>", cuerpo):
        cierra, et = m.groups()
        if et in ("h2", "h3"):
            if hondo == 0:
                cortes.append((m.end() if cierra else m.start(), et, bool(cierra)))
        else:
            hondo += -1 if cierra else 1
    assert hondo == 0, "bloques sin cerrar"
    sal, ini = [], 0
    puntos = [p for p, et, c in cortes if (et == "h3" and not c) or et == "h2"] + [len(cuerpo)]
    for p in puntos:
        t = cuerpo[ini:p]
        suelto = t.strip().startswith("<h2") or not re.sub(r"<!--.*?-->", "", t, flags=re.S).strip() or 'class="ruta"' in t
        sal.append(t if suelto else f"<article>{t}</article>")
        ini = p
    # «3. Título» pasa a número en círculo
    return re.sub(r"<h3([^>]*)>\s*(\d+)\.\s+", r'<h3\1 class="connum"><span class="num">\2</span> ', "".join(sal))


def seccion(archivo, mod):
    """La sección del módulo en un .md de la raíz, con negritas, cursivas y enlaces en HTML. Así cada lista se escribe una sola vez."""
    nombre = {"provisiones": "Provisiones", "pricing": "Pricing", "proyecto": "Proyecto"}[mod]
    t = H.escape(leer(AQUI, archivo).split(f"## {nombre}\n")[1].split("\n## ")[0], quote=False)
    def enlace(m):
        propio = f"https://giankuway-ai.github.io/riesgos-credito-ml/{mod}.html#"
        if m.group(2).startswith(propio):
            return f'<a href="#{m.group(2)[len(propio):]}">{m.group(1)}</a>'
        return f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>'
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", enlace, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", t).strip().splitlines()


def fuentes(mod):
    items = "".join(f"<li>{x[2:]}</li>" for x in seccion("FUENTES.md", mod) if x.startswith("- "))
    return f'<h2 id="fuentes">Fuentes<small>De dónde sale este módulo</small></h2><section><ul class="fuentes">{items}</ul></section>'


def mas_alla(mod):
    filas = [[c.strip() for c in x.strip("|").split("|")] for x in seccion("MAS-ALLA.md", mod) if x.startswith("|") and not x.startswith("|---")]
    unidad = json.loads(leer(AQUI, "scripts/inventario.json"))["unidades"][list(MODULOS).index(mod)]
    if [re.sub("<[^>]+>", "", f[0]) for f in filas[1:]] != [x["tema"] for x in unidad["temas"] if x["estado"] != "profesor"]:
        print(f"  AVISO {mod}: MAS-ALLA.md y scripts/inventario.json no tienen los mismos temas")
    tabla = "".join("<tr>" + "".join(f"<{e}>{c}</{e}>" for c in f) + "</tr>" for e, f in zip(["th"] + ["td"] * len(filas), filas))
    nota = " Bellini es el libro de pago que figura en Fuentes." if any("Bellini" in c for f in filas for c in f) else ""
    return ('<h2 id="mas-alla">Más allá del curso<small>Temas que siguen a estas clases</small></h2><section>'
            f'<p>El curso no los desarrolla; la selección es de este repositorio. Las lecturas para empezar son gratuitas y están en inglés.{nota}</p>'
            f'<div class="scroll"><table>{tabla}</table></div></section>')


def armar(mod):
    partes = sorted(glob.glob(os.path.join(AQUI, "contenido", mod, "trabajo", "*.html")))
    if not partes:
        return
    cuerpo = "\n".join(leer(p) for p in partes) + "\n" + mas_alla(mod) + "\n" + fuentes(mod)
    ids = re.findall(r'\sid="([^"]+)"', cuerpo)
    rep = sorted({i for i in ids if ids.count(i) > 1})
    if rep:
        print(f"  AVISO {mod}: id repetidos {rep}")
    estilo = leer(BASE, "clase1.tpl.html").split("<style>")[2].split("</style>")[0] + EXTRA + TEMA
    escribir(f"{mod}.html", MODULOS[mod], "material teórico", mapa(mod) + "\n" + diagramas(tablas(cuerpo)), estilo)
    print(f"{mod}.html", len(partes), "fragmentos")


def extra(tema):
    """Un tema extra: el texto de mas-alla/trabajo/TEMA.html con el código y las cifras de TEMA.json, que escribe salidas.py."""
    datos = json.loads(leer(AQUI, "mas-alla/trabajo", tema + ".json"))
    def bloque(m):
        b = datos["bloques"][m.group(1)]
        sale = f'<pre class="salida">{H.escape(b["salida"], quote=False)}</pre>' if b["salida"] else ""
        return f'<details class="codigo-py"><summary>Ver el código</summary><pre class="codigo">{H.escape(b["codigo"], quote=False)}</pre></details>{sale}'
    cuerpo = re.sub(r"<!-- py:(\w+) -->", bloque, leer(AQUI, "mas-alla/trabajo", tema + ".html"))
    cuerpo = re.sub(r"\{\{(\w+)\}\}", lambda m: datos["valores"][m.group(1)], cuerpo)
    estilo = leer(BASE, "clase1.tpl.html").split("<style>")[2].split("</style>")[0] + (EXTRA + TEMA).replace('[href="#mapa"]', ".mapa") + EXTRA_PY  # sin mapa del curso
    escribir(f"mas-alla/{tema}.html", EXTRAS[tema], "material extra", diagramas(tablas(cuerpo)), estilo)
    print(f"mas-alla/{tema}.html")


def escribir(archivo, titulo, chip, cuerpo, estilo):
    enlaces, cuerpo = indice(cuerpo)
    cuerpo = tarjetas(cuerpo)
    html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title><style>{katex_css()}</style><style>{estilo}</style></head>
<body><div class="pagina"><nav class="toc" id="toc"><input type="checkbox" id="ver-toc"><label for="ver-toc">{titulo}</label>{enlaces}</nav><main>
<header><p class="chip">ML Riesgo de Crédito · {chip}</p><h1>{titulo}</h1></header>
{cuerpo}
</main></div><a class="arriba" href="#toc" aria-label="Volver arriba">↑</a>
<script>
var t=document.getElementById("toc"),grupo=null,grupos=[];
t.querySelectorAll("a").forEach(function(a){{var h=document.getElementById(a.hash.slice(1));
if(a.className=="clase"){{grupo={{h:h,a:a,subs:[]}};grupos.push(grupo)}}else if(grupo)grupo.subs.push(a);
a.addEventListener("click",function(){{document.getElementById("ver-toc").checked=false;if(a.className=="clase")abrir(a)}})}});
function abrir(a){{grupos.forEach(function(g){{var si=g.a===a;g.a.classList.toggle("abierta",si);g.subs.forEach(function(s){{s.classList.toggle("ver",si)}})}})}}
function actual(){{var g=grupos[0];grupos.forEach(function(x){{if(x.h.getBoundingClientRect().top<innerHeight/3)g=x}});if(g&&!g.a.classList.contains("abierta"))abrir(g.a)}}
addEventListener("scroll",actual,{{passive:true}});actual();
var vistos=new Set();
document.querySelectorAll("main details").forEach(function(d){{if(vistos.has(d))return;var lista=[d],n=d.nextElementSibling;while(n&&n.tagName=="DETAILS"){{lista.push(n);n=n.nextElementSibling}}lista.forEach(function(x){{vistos.add(x)}});
if(lista.length<3)return;var b=document.createElement("button");b.className="todas";b.textContent="Mostrar todas";b.onclick=function(){{var abre=lista.some(function(x){{return !x.open}});lista.forEach(function(x){{x.open=abre}});b.textContent=abre?"Ocultar todas":"Mostrar todas"}};d.before(b)}});
</script></body></html>"""
    p = subprocess.run(["node", os.path.join(BASE, "prerender.js")], input=html, capture_output=True, text=True, encoding="utf8")
    if p.returncode:
        sys.exit(f"{archivo}: fórmula con error\n{p.stderr[-1500:]}")
    html = p.stdout
    open(os.path.join(AQUI, archivo), "w", encoding="utf8").write(html)


for m in (sys.argv[1:] or [*MODULOS, *EXTRAS]):
    (extra if m in EXTRAS else armar)(m)
