<h1 align="center">ML Riesgo de Crédito</h1>

<p align="center"><img src="assets/banner.svg" width="100%" alt="Animación: créditos que migran entre las tres etapas de NIIF 9"></p>

<p align="center">Material teórico en tres módulos y 20 clases: cuánto provisionar, a qué tasa prestar y cómo construir el modelo que lo decide.</p>

<p align="center">
<a href="#módulos"><b>Módulos</b></a> ·
<a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1"><b>Todas las descargas</b></a> ·
<a href="#la-idea-central"><b>La idea central</b></a>
</p>

## Módulos

Cada módulo es un solo archivo HTML. Puedes leerlo en línea o descargarlo y abrirlo sin internet, en el celular o en la PC.

### [1. Provisiones y NIIF 9](contenido/provisiones/README.md)

Cuánto debe guardar el banco por los créditos que quizá no cobre: PD, LGD, EAD y el motor que las junta.

<p align="center"><a href="contenido/provisiones/README.md"><img src="assets/provisiones-1.svg" width="600" alt="Barras: de los clientes más riesgosos, 28.7 % cae en default en tres meses"></a></p>

<p align="center"><a href="https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html"><b>📖 Leer en línea</b></a> · <a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/provisiones.html"><b>⬇️ Descargar HTML</b></a> · <a href="contenido/provisiones/README.md">Ver las 10 clases</a></p>

### [2. Pricing](contenido/pricing/README.md)

A qué tasa conviene prestar: lo que le cuesta al banco y lo que el cliente está dispuesto a aceptar.

<p align="center"><a href="contenido/pricing/README.md"><img src="assets/pricing-1.svg" width="600" alt="Curvas: la utilidad esperada alcanza su máximo con una tasa de 24.5 %"></a></p>

<p align="center"><a href="https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html"><b>📖 Leer en línea</b></a> · <a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/pricing.html"><b>⬇️ Descargar HTML</b></a> · <a href="contenido/pricing/README.md">Ver las 5 clases</a></p>

### [3. Proyecto: el modelo](contenido/proyecto/README.md)

Un scorecard de admisión de punta a punta: del target a una PD que se pueda usar para decidir.

<p align="center"><a href="contenido/proyecto/README.md"><img src="assets/proyecto-1.svg" width="600" alt="Puntos de WOE por tramo de edad y la escalera monótona que los resume"></a></p>

<p align="center"><a href="https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html"><b>📖 Leer en línea</b></a> · <a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/proyecto.html"><b>⬇️ Descargar HTML</b></a> · <a href="contenido/proyecto/README.md">Ver las 5 clases</a></p>

## La idea central

<p align="center"><img src="assets/ecl.svg" width="100%" alt="PD por LGD por EAD: S/ 745 a 12 meses y S/ 1 954 para toda la vida"></p>

Es el ejemplo hecho a mano de la clase 1 de Provisiones. El crédito es el mismo; al pasar de stage 1 a stage 2 solo cambia el horizonte, y la provisión se multiplica por 2.6.

En las animaciones de los módulos cada color significa lo mismo: 🟠 probabilidad · 🔵 lo prestado o ganado · 🟣 fracción que se pierde · 🟢 resultado. El celeste marca los datos observados.

**Falta:** revisar los números de forma independiente y quitar lo que se repite entre las clases 5 y 6 de Provisiones.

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
