"""Papers por módulo: de una sola lista salen PAPERS.md (tablas) y assets/papers*.svg (línea de tiempo).

Uso: python3 scripts/papers.py
Cada paper se comprobó en arXiv, Crossref o el sitio de sus autores, y se resume desde su resumen (abstract).
"""
from html import escape
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
W = 'https://giankuway-ai.github.io/riesgos-credito-ml/'
TXT, GRIS, FONDO, CAJA = '#e6edf3', '#a3acb7', '#0d1117', '#161b22'
EPOCAS = [('Hasta 2015', 0, 2015), ('2016 a 2020', 2016, 2020), ('2021 a 2024', 2021, 2024), ('2025 y 2026', 2025, 2099)]
ax = lambda i: (f'arXiv {i}', f'https://arxiv.org/abs/{i}')
# (año, quién, línea 1, línea 2, título, (texto, enlace), qué aportó, clase, marca)   marca: '' | 'postura' | '★'
GRUPOS = [
 ('Provisiones', 'provisiones', '#fb923c', [
  ('PD a lo largo de la vida del crédito', '¿cuándo cae cada cliente?', [
   (2004, 'Pluto y Tasche', 'Una PD prudente aunque', 'casi nadie haya caído', 'Estimating Probabilities of Default for Low Default Portfolios', ax('cond-mat/0411699'), 'usa el límite superior de un intervalo de confianza y respeta el orden de los ratings', 4, ''),
   (2011, 'Tasche', 'Lo mismo con Bayes, sin', 'elegir nivel de confianza', 'Bayesian estimation of probabilities of default for low default portfolios', ax('1112.5550'), 'muestra que esos límites se pueden leer como cuantiles de una posterior; publicado en 2013', 4, ''),
   (2017, 'Dirick y otros', 'Supervivencia comparada en', '10 carteras reales', 'Time to default in credit scoring using survival analysis: a benchmark study', ('JORS', 'https://doi.org/10.1057/s41274-016-0128-9'), 'los modelos con *splines* y el de cura con un solo evento salen bien parados', 5, '★'),
   (2025, 'Botha y Verster', 'Tutorial: supervivencia en', 'tiempo discreto, NIIF 9', 'Approaches for modelling the term-structure of default risk under IFRS 9', ax('2507.15441'), 'explica paso a paso la PD de por vida y cómo diagnosticarla', 5, '★'),
   (2025, 'Botha y otros', 'Matrices de transición que', 'dependen de cada crédito', 'Modelling the term-structure of default risk under IFRS 9 within a multistate regression framework', ax('2502.14479'), 'compara cadena de Markov, regresión beta y multinomial en hipotecas: cada una supera a la anterior', 4, '')]),
  ('LGD: cuánto se pierde', 'una pérdida entre 0 y 1, amontonada en los extremos', [
   (1996, 'Papke y Wooldridge', 'Regresión para fracciones,', 'con ceros y unos', 'Econometric methods for fractional response variables', ('versión libre en NBER', 'https://www.nber.org/papers/t0147'), 'la logística fraccional del tema extra: no hace falta retocar los extremos', 7, '★'),
   (2012, 'Loterman y otros', '24 métodos en 6 carteras:', 'R² de 4 a 43%', 'Benchmarking regression algorithms for loss given default modeling', ('IJF', 'https://doi.org/10.1016/j.ijforecast.2011.01.006'), 'buena parte de la variación de la LGD queda sin explicar, con cualquier método', 7, ''),
   (2026, 'Botha y otros', 'Hipotecas: una etapa le', 'ganó a dos', 'Deriving the term-structure of loan write-off risk under IFRS 9 by using survival analysis', ax('2603.11897'), 'modela el castigo con supervivencia; aun así, el modelo de una sola etapa fue el mejor en sus datos', 7, '★'),
   (2026, 'Qiang y Sigrist', 'Un solo modelo para ceros,', 'unos y lo del medio', 'A Censored Transformed Model for Proportional Outcomes with Boundary Mass', ax('2606.21515'), 'con árboles y un efecto de lugar y fecha, es el que mejor predice en hipotecas de EE. UU.', 7, ''),
   (2026, 'Botha y otros', 'Tarjetas: la regresión', 'supera a los triángulos', 'Comparing two approaches for modelling the loss given default of credit cards', ax('2610.05926'), 'los triángulos de recuperación se apartan de la pérdida real; la regresión en dos etapas la sigue mejor', 7, '')])]),
 ('Pricing', 'pricing', '#4ade80', [
  ('Qué pasa si cambio la tasa', 'aceptación, selección adversa y efecto causal', [
   (2008, 'Karlan y Zinman', 'Tasas por sorteo a clientes', 'reales en Sudáfrica', 'Credit Elasticities in Less-Developed Economies: Implications for Microfinance', ('versión libre en CGD', 'https://cgdev.org/sites/default/files/12328_file_DemandCredit.KarlanZinman.pdf'), 'la demanda baja con la tasa, sobre todo por encima de la habitual; el monto responde más al plazo que a la tasa', 4, '★'),
   (2011, 'Phillips y Raffard', 'Subir la tasa espanta', 'primero a los buenos', 'Price-Driven Adverse Selection in Consumer Lending', ('texto completo', 'https://business.columbia.edu/sites/default/files-efs/imce-uploads/CPRM/2011-3-Price-Driven-Adverse-Selection.pdf'), 'si los buenos clientes son más sensibles al precio, puede haber segmentos sin ninguna tasa rentable', 4, '★'),
   (2012, 'Einav y otros', 'Cuota inicial y tasa en', 'créditos para autos', 'Contract Pricing in Consumer Credit Markets', ('Econometrica', 'https://web.stanford.edu/~leinav/pubs/ECMA2012.pdf'), 'modela a la vez quién acepta y quién paga, con datos de cada operación', 4, ''),
   (2013, 'Phillips', 'Optimizar la tasa: el que', 'cita el curso', 'Optimizing Prices for Consumer Credit', ('texto completo', 'https://business.columbia.edu/sites/default/files-efs/imce-uploads/CPRM/2013-1_Price_Opt_for_Cons_Credit.pdf'), 'disposición a pagar y elección de la tasa', 5, ''),
   (2016, 'Chernozhukov y otros', 'Machine learning para medir', 'efectos, no solo predecir', 'Double/Debiased Machine Learning for Treatment and Causal Parameters', ax('1608.00060'), 'quita el sesgo que aparece al usar ML para estimar, por ejemplo, una elasticidad', 4, ''),
   (2025, 'Zhao y otros', 'Efecto de tasa, línea y', 'plazo a la vez', 'Multi-Treatment-DML: Causal Estimation for Multi-Dimensional Continuous Treatments', ax('2508.02183'), 'aplica esa idea a créditos personales, obliga a que más línea no baje el riesgo y lo prueba con un A/B', 4, '')]),
  ('Precios que aprenden', 'probar tasas mientras vendes', [
   (2017, 'Russo y otros', 'Tutorial del muestreo', 'de Thompson', 'A Tutorial on Thompson Sampling', ax('1707.02038'), 'explica el método del tema extra, y cuándo no conviene', 5, '★'),
   (2022, 'Khraishi y Okhrati', 'Aprender precios solo con', 'el historial, sin probar', 'Offline Deep Reinforcement Learning for Dynamic Pricing of Consumer Credit', ax('2203.03003'), 'evita experimentar con clientes; por eso mismo, depende de lo que el historial haya cubierto', 5, '')])]),
 ('Proyecto', 'proyecto', '#c084fc', [
  ('Rechazados', 'aprender de los aprobados y decidir sobre todos', [
   (2019, 'Kozodoi y otros', 'Etiquetar rechazados', 'poco a poco', 'Shallow Self-Learning for Reject Inference in Credit Scoring', ax('1909.06108'), 'propone un autoaprendizaje con cuidado y una medida para evaluarlo', 1, ''),
   (2024, 'Kozodoi y otros', 'Corregir la evaluación rinde', 'más que el modelo', 'Fighting Sampling Bias: A Framework for Training and Evaluating Credit Scoring Models', ax('2407.13009'), 'con un experimento real, ve poco margen en la inferencia de rechazados y más en evaluar bien', 1, '★'),
   (2026, 'Scarone y Baeza-Yates', 'La mejora es ilusoria:', 'aprobar al azar 2 a 5%', 'The Illusion of Improvement: Reject Inference Strategies in Credit Scoring', ax('2606.18479'), 'al reentrenar sube la exactitud mientras empeora el rechazo; aprobar a unos pocos lo detecta a bajo costo', 1, '★')]),
  ('Modelos para tablas', '¿sigue ganando LightGBM?', [
   (2017, 'Ke y otros', 'LightGBM, el modelo', 'del curso', 'LightGBM: A Highly Efficient Gradient Boosting Decision Tree', ('NeurIPS', 'https://proceedings.neurips.cc/paper_files/paper/2017/file/6449f44a102fde848669bdd9eb6b76fa-Paper.pdf'), 'árboles en secuencia, mucho más rápidos de entrenar', 4, ''),
   (2022, 'Grinsztajn y otros', 'Por qué los árboles ganan', 'a las redes en tablas', 'Why do tree-based models still outperform deep learning on tabular data?', ax('2207.08815'), 'los árboles siguen adelante en 45 bases medianas, de unas 10 000 filas', 4, ''),
   (2026, 'Baesens y otros', 'Modelos ya entrenados ganan', 'en promedio: 14 PD, 7 LGD', 'Tabular Foundation Models for Credit Risk Prediction', ax('2605.18147'), 'TabPFN-3 y TabICLv2 dan el mejor promedio sin ajustarlos, sobre todo con pocos datos o pocos defaults', 4, '★'),
   (2026, 'Datta y Prahallad', 'Un modelo de lenguaje solo', 'ordena peor que un bosque', 'When Does a Classifier Help an LLM?', ax('2608.30086'), 'en una base de tarjetas, AUC de 0.72 contra 0.79; lo alcanza cuando se le da la predicción del clasificador', 4, '')]),
  ('Explicar el modelo', '¿por qué dio esa PD?', [
   (2017, 'Lundberg y Lee', 'SHAP: cuánto aporta', 'cada variable', 'A Unified Approach to Interpreting Model Predictions', ax('1705.07874'), 'reparte la predicción entre las variables', 4, ''),
   (2018, 'Rudin', 'Postura: usa un modelo que', 'se entienda solo', 'Stop Explaining Black Box Machine Learning Models for High Stakes Decisions', ax('1811.10154'), '**postura:** en decisiones importantes, explicar una caja negra no basta', 4, 'postura'),
   (2019, 'Slack y otros', 'Un modelo sesgado puede', 'engañar a LIME y SHAP', 'Fooling LIME and SHAP: Adversarial Attacks on Post hoc Explanation Methods', ax('1911.02508'), 'construyen modelos muy sesgados con explicaciones que parecen inocentes', 5, '★')]),
  ('Contrafactuales', '¿qué tendría que cambiar?', [
   (2017, 'Wachter y otros', 'Explicar con «si hubiera', 'sido distinto»', 'Counterfactual Explanations without Opening the Black Box', ax('1711.00399'), 'propone las explicaciones contrafactuales', 5, '★'),
   (2018, 'Ustun y otros', 'Que el cliente pueda', 'cambiar la decisión', 'Actionable Recourse in Linear Classification', ax('1809.06514'), 'busca cambios posibles en modelos lineales, como la logística del curso', 3, ''),
   (2020, 'Karimi y otros', 'El cambio más corto no', 'siempre es buen consejo', 'Algorithmic Recourse: from Counterfactual Explanations to Interventions', ax('2002.06278'), 'pide pensar en causas antes de recomendar un cambio', 5, '★'),
   (2026, 'Cavus y Yardimci', 'Predecir parejo no da', 'salidas parejas', 'Does Predictive Fairness Imply Recourse Fairness?', ax('2611.39098'), 'corregir la predicción no iguala lo que cada grupo tendría que cambiar', 5, '')]),
  ('Equidad', '¿trata peor a algún grupo?', [
   (2021, 'Kozodoi y otros', 'Cuánta ganancia cuesta', 'ser más justo', 'Fairness in Credit Scoring: Assessment, Implementation and Profit Implications', ax('2103.01907'), 'compara formas de medir y de corregir, mirando la utilidad; publicado en EJOR', 3, ''),
   (2022, 'Hurlin y otros', 'Una prueba para saber qué', 'variable causa el trato', 'The Fairness of Credit Scoring Models', ax('2205.10200'), 'prueba si hay trato desigual e identifica qué variables lo causan', 3, ''),
   (2025, 'Coots y otros', 'Auditoría real de 80 000', 'préstamos en EE. UU.', 'Algorithmic Bias in Lending: Evidence from a Fintech Audit', ax('2512.20753'), 'encuentra las diferencias en una mala calibración por grupo', 5, '★')])])]
TODOS = [p for g in GRUPOS for l in g[3] for p in l[2]]
N, ESTRELLAS = len(TODOS), sum(p[8] == '★' for p in TODOS)


def t(x, y, s, c=TXT, f=13.5, b=False, a='start'):
    return f'<text x="{x:.1f}" y="{y}" fill="{c}" font-size="{f}" text-anchor="{a}"' + (' font-weight="700"' if b else '') + f'>{escape(s)}</text>'

def ficha(x, y, w, col, p):
    raya = ' stroke-dasharray="6 5"' if p[8] == 'postura' else ''
    return (f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="70" rx="10" fill="{FONDO}" stroke="{col}" stroke-width="1.6"{raya}/>'
            + t(x + 12, y + 22, f'{p[1]}, {p[0]}', col, 14, True) + (t(x + w - 12, y + 22, '★', TXT, 14, a='end') if p[8] == '★' else '') + t(x + 12, y + 42, p[2]) + t(x + 12, y + 59, p[3]))

def guarda(nombre, w, h, s):
    (RAIZ / 'assets' / nombre).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="system-ui,sans-serif">\n<title>Riesgo de crédito, en papers</title>\n<rect width="{w}" height="{h}" rx="14" fill="{FONDO}"/>\n' + '\n'.join(s) + '\n</svg>\n', encoding='utf-8')

def dibuja(movil):
    w, x0 = (440, 20) if movil else (1120, 28)
    s = [t(x0, 42, 'Riesgo de crédito, en papers', TXT, 23 if movil else 26, True)]
    nota = ['★ por dónde empezar. En punteado, una', 'postura, no un resultado.'] if movil else ['★ por dónde empezar. En punteado, una postura, no un resultado.']
    s += [t(x0, 68 + 21 * i, n, GRIS, 15) for i, n in enumerate(nota)]
    y = 92 + 21 * len(nota)
    cw = w - 2 * x0 if movil else (w - 2 * x0 - 3 * 9) / 4
    for modulo, _, col, lineas in GRUPOS:
        s.append(t(x0 - 12, y + 12, modulo, TXT, 20, True)); y += 0 if movil else 24
        if not movil: s += [t(x0 + k * (cw + 9) + cw / 2, y + 12, e[0], GRIS, 14.5, True, 'middle') for k, e in enumerate(EPOCAS)]
        y += 26
        for nombre, que, ps in lineas:
            col_ps = [ps] if movil else [[p for p in ps if a <= p[0] <= b] for _, a, b in EPOCAS]
            cab = 56 if movil else 38
            h = cab + 78 * max(map(len, col_ps)) + 4
            s += [f'<rect x="{x0-12}" y="{y}" width="{w-2*x0+24}" height="{h}" rx="14" fill="{CAJA}" stroke="{col}" stroke-opacity=".45"/>', t(x0, y + 24, nombre, col, 17, True),
                  t(x0, y + 44, que, GRIS, 14) if movil else t(w - x0, y + 24, que, GRIS, 14.5, a='end')]
            s += [ficha(x0 + k * (cw + 9), y + cab + 78 * j, cw, col, p) for k, c in enumerate(col_ps) for j, p in enumerate(c)]
            y += h + 12
        y += 20
    guarda('papers-celular.svg' if movil else 'papers.svg', w, y - 14, s)

dibuja(False); dibuja(True)
ALT = f'Línea de tiempo de {N} papers de 1996 a 2026, agrupados por módulo: Provisiones, Pricing y Proyecto'
m = [f'''# Papers

**{N} papers** sobre lo que ves en el curso, de 1996 a 2026, agrupados por módulo. Los de este año muestran qué se discute hoy. Si no sabes por dónde empezar, mira los {ESTRELLAS} con ★.

<picture>
<source media="(max-width: 600px)" srcset="assets/papers-celular.svg">
<img src="assets/papers.svg" width="100%" alt="{ALT}">
</picture>

**Cómo leerlo:** cada fila es una pregunta y avanza de izquierda a derecha; en el celular, de arriba abajo. ★ es por dónde empezar. Lo punteado es una **postura**: lo que cree quien lo escribe, no un resultado.

## Lo que cambia lo que ya estudiaste

- **Rechazados.** Un paper de 2026 llega a lo mismo que el [tema extra]({W}mas-alla/rechazados.html): conviene aprobar al azar a unos pocos. En sus experimentos bastó con 2 a 5%.
- **LGD.** El [tema extra]({W}mas-alla/lgd.html) separa «¿pierde?» de «¿cuánto?». En hipotecas reales, otro paper de 2026 encontró que **un modelo de una sola etapa fue mejor**. Hay que probar los dos en cada cartera.
- **LightGBM.** Fue el modelo a vencer durante años. En una comparación de 2026, los modelos de tablas ya entrenados dieron mejor promedio, sobre todo con pocos datos.
''']
for modulo, pag, _, lineas in GRUPOS:
    m.append(f'## {modulo}\n')
    for nombre, que, ps in lineas:
        m.append(f'### {nombre}\n\n| Año | Paper | Qué aportó | Clase |\n|---|---|---|---|')
        m += [f"| {p[0]} | {'★ ' if p[8] == '★' else ''}{p[1]}, *{p[4]}*. [{p[5][0]}]({p[5][1]}) | {p[6]} | [{p[7]}]({W}{pag}.html#c{p[7]}) |" for p in ps]
        m.append('')
m.append('''## Ten en cuenta

- Están en inglés. Los de arXiv y los que dicen «texto completo» o «versión libre» se leen gratis; en las revistas, puede que solo el resumen.
- Cada resultado viene del **resumen** que publican sus autores; no se leyó cada paper completo ni se repitieron sus cálculos. Son resultados de **sus** datos.
- Muchos de arXiv, sobre todo los de 2025 y 2026, pueden no haber pasado todavía por revisión de pares. En ellos, el año es el de su primera versión.
- La selección es de este repositorio, no del curso. Revisada el 24 de diciembre de 2026.
- Las normas, libros y guías del curso están en [Fuentes](FUENTES.md); los temas para seguir, en [Más allá del curso](MAS-ALLA.md).
''')
(RAIZ / 'PAPERS.md').write_text('\n'.join(m), encoding='utf-8')
print(N, 'papers,', ESTRELLAS, 'para empezar')
