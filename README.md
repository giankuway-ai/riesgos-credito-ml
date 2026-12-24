<h1 align="center">ML Riesgo de Crédito</h1>

<p align="center"><img src="assets/banner.svg" width="100%" alt="Animación: créditos que migran entre las tres etapas de NIIF 9"></p>

<p align="center">Material teórico en tres módulos y 20 clases: cuánto provisionar, a qué tasa prestar y cómo construir el modelo que lo decide.</p>

<p align="center">
<a href="#módulos"><b>Módulos</b></a> ·
<a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1"><b>Todas las descargas</b></a> ·
<a href="#la-idea-central"><b>La idea central</b></a> ·
<a href="#más-allá-del-curso"><b>Más allá del curso</b></a> ·
<a href="FUENTES.md"><b>Fuentes</b></a>
</p>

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

En las animaciones de los módulos cada color significa lo mismo: 🟠 probabilidad · 🔵 lo prestado o ganado · 🟣 fracción que se pierde · 🟢 resultado. El celeste marca los datos observados.

## Más allá del curso

<a href="MAS-ALLA.md"><picture>
<source media="(max-width: 600px)" srcset="assets/mapa-celular.svg">
<img src="assets/mapa.svg" width="100%" alt="Mapa de 12 temas: seis salen de Provisiones, tres de Pricing y tres de Proyecto">
</picture></a>

12 temas que siguen al curso, la clase de la que sale cada uno y una lectura gratuita para empezar. **[Ver la lista con enlaces](MAS-ALLA.md)**; también está al final de cada módulo.

## Fuentes

El material parte de un curso y de lo que este cita: el libro de Bellini (2019), la NIIF 9, el reglamento de la SBS, el marco de Basilea y el artículo de Phillips (2013), entre otros. **[Ver la lista completa con enlaces](FUENTES.md)**; también está al final de cada módulo.

## Cómo se construyó

<picture>
<source media="(max-width: 600px)" srcset="assets/proceso-celular.svg">
<img src="assets/proceso.svg" width="100%" alt="Siete pasos: reunir, escribir, calcular, armar, ajustar a celular, publicar y animar">
</picture>

<details>
<summary><b>Cada paso y su script</b></summary>

| Paso | Qué se hizo | Con qué |
|---|---|---|
| 1. Reunir | el material del curso, ordenado por clase; no se publica aquí | en la PC |
| 2. Escribir | 20 clases a partir de ese material | Claude, con las reglas de [`GUIA.md`](GUIA.md); el texto está en [`contenido/`](contenido) |
| 3. Calcular | los números de los ejemplos, antes de escribirlos | Python, sin script publicado |
| 4. Armar | un HTML por módulo, con estilos y fórmulas dentro del archivo | [`construir.py`](construir.py); usa estilos y KaTeX de `../../estadistica-no-parametrica/html`, no incluidos aquí |
| 5. Ajustar a celular | índice plegable, tablas en tarjetas, diagramas deslizables y fórmulas ya armadas | [`construir.py`](construir.py) |
| 6. Publicar | los tres HTML para descargar | [descargas en GitHub](https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1) |
| 7. Animar | la cabecera, la idea central y dos animaciones por módulo; este diagrama va aparte | [`banner.py`](assets/banner.py), [`animaciones.py`](assets/animaciones.py), [`proceso.py`](assets/proceso.py) |

</details>
