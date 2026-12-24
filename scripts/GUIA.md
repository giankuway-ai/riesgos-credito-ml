# Cómo escribir un fragmento

Modelo de estilo y profundidad: `contenido/provisiones/trabajo/01.html` (léelo primero).

- Solo cuerpo HTML (sin html/head/body/header). UTF-8, español neutro.
- Un `<h2 id="...">Clase N — tema</h2>` por clase; `<h3>` por apartado; `<h4>` dentro. Ids únicos con prefijo de la clase (`c3-psi`).
- Fórmulas KaTeX: `$...$` y `$$...$$` (dentro de HTML escribe `\lt` y `\gt`, y `\%` para el signo de porcentaje). No uses `$` como moneda: usa S/ o US$ escrito `US&#36;`.
- Clases CSS: `caja`, `caja ojo`, `ejemplo`, `formula`, `ficha`, `scroll` (envuelve tablas), `details.ejemplo` con `summary`.

## Qué pide el usuario: teoría LO MÁS EXPLICATIVA posible

No es un resumen de diapositivas. Para cada concepto: qué problema resuelve → la idea en palabras simples → definición/fórmula con cada símbolo explicado → de dónde sale (deducción sin saltos cuando aplique) → ejemplo numérico chico → cómo se interpreta, cuándo falla, errores típicos. Explica los términos la primera vez. Conecta cada clase con la anterior.
Diagramas SVG inline o flujos simples cuando la forma explique algo.
Cada clase cierra con "Precisiones" (si las hay) y 4-6 preguntas con respuesta oculta.

## Rigor

- Fuentes: el material del curso. Cubre TODO lo que se vio. Los libros y normas van en `FUENTES.md`, y los temas para seguir, en `MAS-ALLA.md` y `scripts/inventario.json`; `scripts/construir.py` pone cada sección al final de su módulo.
- Todo número de un ejemplo se calcula con Python antes de escribirlo. Los números de la cartera del curso salen de las fuentes, no se inventan.
- Las fuentes pueden equivocarse: verifica y marca en "Precisiones" lo que no sea correcto. Lo que agregas tú o no puedes confirmar, dilo.
- No incluyas nombres de personas (profesor, alumnos), bancos donde trabajan, ni anécdotas personales o logística de la clase.
