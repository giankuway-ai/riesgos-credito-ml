<h1 align="center">ML Riesgo de Crédito</h1>

<p align="center"><img src="assets/banner.svg" width="100%" alt="Animación: créditos que migran entre las tres etapas de NIIF 9"></p>

<p align="center">Material teórico en tres módulos y 20 clases: cuánto provisionar, a qué tasa prestar y cómo construir el modelo que lo decide.</p>

<p align="center">
<a href="#módulos"><b>Módulos</b></a> ·
<a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1"><b>Todas las descargas</b></a> ·
<a href="guias/como-leer.md"><b>Cómo leer</b></a> ·
<a href="#más-allá-del-curso"><b>Más allá del curso</b></a> ·
<a href="PAPERS.md"><b>Papers</b></a> ·
<a href="FUENTES.md"><b>Fuentes</b></a>
</p>

## Cuánto hay para estudiar

<!-- inventario -->
<a href="MAS-ALLA.md">
<picture>
<source media="(max-width: 600px)" srcset="assets/inventario-celular.svg">
<img src="assets/inventario.svg" width="100%" alt="32 temas en 3 módulos: 20 del profesor, 6 extra para leer aquí y 6 extra con enlace a su fuente. Provisiones y NIIF 9: 10, 2 y 4; Pricing: 5, 2 y 1; Proyecto: el modelo: 5, 2 y 1. Aparte, 35 papers de 1996 a 2026">
</picture>
</a>

- **Del profesor (20):** lo que enseña el curso. Es lo primero.
- **Extra, para leer aquí (6):** con explicación o casos resueltos.
- **Extra, con enlace a su fuente (6):** aquí está la pregunta que responde y dónde estudiarla.
- **[Papers](PAPERS.md) (35):** cada uno con su enlace y qué aportó. Van aparte: no se suman a los 32 temas.

<details>
<summary><b>Qué material extra hay en cada módulo</b></summary>

| Módulo | Material extra para leer aquí |
|---|---|
| 1. Provisiones y NIIF 9 | [Supervivencia](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/supervivencia.html) · [Regresión para la LGD](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/lgd.html) |
| 2. Pricing | [Efecto causal del precio](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/precio_causal.html) · [Precios que aprenden](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/precios_que_aprenden.html) |
| 3. Proyecto: el modelo | [Inferencia de rechazados](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/rechazados.html) · [Explicaciones contrafactuales](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/contrafactuales.html) |

</details>
<!-- /inventario -->

Cada clase cuenta como un tema del profesor.

## Módulos

Cada módulo es un solo archivo HTML. Puedes leerlo en línea o descargarlo y abrirlo sin internet, en el celular o en la PC.

<table>
<tr>
<td width="50%" valign="top">
<a href="https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html"><img src="assets/provisiones-1.svg" width="100%" alt="Barras: de los clientes más riesgosos, 28.7 % cae en default en tres meses"></a>
<h3><a href="contenido/provisiones/README.md">1. Provisiones y NIIF 9</a></h3>
<p>Cuánto debe guardar el banco por los créditos que quizá no cobre: PD, LGD, EAD y el motor que las junta.</p>
<p><a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/provisiones.html"><b>⬇️ Descargar</b></a> · <a href="https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html">Leer en línea</a> · <a href="contenido/provisiones/README.md">Ver las 10 clases</a></p>
</td>
<td width="50%" valign="top">
<a href="https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html"><img src="assets/pricing-1.svg" width="100%" alt="Curvas: la utilidad esperada alcanza su máximo con una tasa de 24.5 %"></a>
<h3><a href="contenido/pricing/README.md">2. Pricing</a></h3>
<p>A qué tasa conviene prestar: lo que le cuesta al banco y lo que el cliente está dispuesto a aceptar.</p>
<p><a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/pricing.html"><b>⬇️ Descargar</b></a> · <a href="https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html">Leer en línea</a> · <a href="contenido/pricing/README.md">Ver las 5 clases</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html"><img src="assets/proyecto-1.svg" width="100%" alt="Puntos de WOE por tramo de edad y la escalera monótona que los resume"></a>
<h3><a href="contenido/proyecto/README.md">3. Proyecto: el modelo</a></h3>
<p>Un scorecard de admisión de punta a punta: del target a una PD que se pueda usar para decidir.</p>
<p><a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/proyecto.html"><b>⬇️ Descargar</b></a> · <a href="https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html">Leer en línea</a> · <a href="contenido/proyecto/README.md">Ver las 5 clases</a></p>
</td>
<td width="50%" valign="top">
<a href="https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c1"><img src="assets/ecl.svg" width="100%" alt="PD por LGD por EAD: S/ 745 a 12 meses y S/ 1 954 para toda la vida"></a>
<h3>La idea central</h3>
<p>Al pasar de stage 1 a stage 2 solo cambia el horizonte, y la provisión del mismo crédito se multiplica por 2.6.</p>
<p><a href="https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c1">Ver el ejemplo hecho a mano, en la clase 1</a></p>
</td>
</tr>
</table>

En las animaciones de los módulos cada color significa lo mismo: 🟠 probabilidad · 🔵 lo prestado o ganado · 🟣 fracción que se pierde · 🟢 resultado. El celeste marca los datos observados. Siglas, colores y letras: **[Cómo leer este repositorio](guias/como-leer.md)**.

## Más allá del curso

<a href="MAS-ALLA.md"><picture>
<source media="(max-width: 600px)" srcset="assets/mapa-celular.svg">
<img src="assets/mapa.svg" width="100%" alt="Mapa con las 20 clases del curso y 12 temas para seguir: seis salen de Provisiones, tres de Pricing y tres de Proyecto">
</picture></a>

**Ya puedes leer aquí seis temas**, con código en Python y ejercicios resueltos:

| Módulo | Temas extra |
|---|---|
| Provisiones | [Supervivencia](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/supervivencia.html): cuándo cae cada cliente · [Regresión para la LGD](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/lgd.html): cuánto se pierde |
| Pricing | [Efecto causal del precio](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/precio_causal.html): qué pasa si cambio la tasa · [Precios que aprenden](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/precios_que_aprenden.html): probar tasas mientras vendes |
| Proyecto | [Inferencia de rechazados](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/rechazados.html): aprender solo de los aprobados · [Explicaciones contrafactuales](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/contrafactuales.html): qué tendría que cambiar el cliente |

Sus carteras son simuladas: sirven para aprender el método, no como referencia de mercado.

**Cómo leerlo:** la placa cuadrada (1e) es una clase del curso: módulo 1, quinta clase. El círculo es un tema para seguir: relleno, si ya se puede leer aquí; vacío, si lleva a su lectura. «← 1e» dice de qué clase sale.

Son 12 temas que siguen al curso, la clase de la que sale cada uno y una lectura gratuita para empezar. **[Ver la lista con enlaces](MAS-ALLA.md)**; también está al final de cada módulo.

## Papers

<a href="PAPERS.md">
<picture>
<source media="(max-width: 600px)" srcset="assets/papers-celular.svg">
<img src="assets/papers.svg" width="100%" alt="Línea de tiempo de 35 papers de 1996 a 2026, agrupados por módulo: Provisiones, Pricing y Proyecto">
</picture>
</a>

**35 papers por módulo, hasta 2026**, y qué aportó cada uno. Los que tienen ★ son para empezar. **[Ver la lista con enlaces](PAPERS.md)**

## Fuentes

El material parte de un curso y de lo que este cita: el libro de Bellini (2019), la NIIF 9, el reglamento de la SBS, el marco de Basilea y el artículo de Phillips (2013), entre otros. **[Ver la lista completa con enlaces](FUENTES.md)**; también está al final de cada módulo.

## Cómo se construyó

<a href="guias/como-se-construyo.md">
<picture>
<source media="(max-width: 600px)" srcset="assets/proceso-celular.svg">
<img src="assets/proceso.svg" width="100%" alt="Árbol de entradas, proceso y salidas en siete etapas: ordenar, escribir, contrastar, animar, mapear, armar y guiar. Entran diapositivas, cuadernos, hojas de cálculo, normas, un libro y lecturas. Hoy hay 8 animaciones, 3 módulos con 20 clases, 22 fuentes, 12 temas para seguir, 6 de ellos desarrollados, 35 papers y 2 guías. Al final, los próximos pasos: videos, clips cortos, un sistema de estudio y más temas">
</picture>
</a>

[Las fuentes y cada paso, en detalle](guias/como-se-construyo.md)

## Qué hay en cada carpeta

| Carpeta | Qué tiene |
|---|---|
| [`contenido/`](contenido) | una página por módulo, con sus clases: [Provisiones](contenido/provisiones/README.md), [Pricing](contenido/pricing/README.md) y [Proyecto](contenido/proyecto/README.md) |
| [`mas-alla/`](mas-alla) | los temas extra, en HTML, y su código en Python |
| [`guias/`](guias) | [cómo leer](guias/como-leer.md) este repositorio y [cómo se construyó](guias/como-se-construyo.md) |
| [`assets/`](assets) | los gráficos y las animaciones |
| [`scripts/`](scripts/README.md) | los programas que arman el material |

En la raíz están los tres módulos en HTML, [Más allá del curso](MAS-ALLA.md), [Papers](PAPERS.md) y [Fuentes](FUENTES.md).
