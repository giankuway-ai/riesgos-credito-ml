<h1 align="center">ML Riesgo de Crédito</h1>

<p align="center"><img src="assets/banner.svg" width="100%" alt="Animación: créditos que migran entre las tres etapas de NIIF 9"></p>

<p align="center">Material teórico en tres módulos y 20 clases: cuánto provisionar, a qué tasa prestar y cómo construir el modelo que lo decide.</p>

<p align="center">
<a href="#módulos"><b>Módulos</b></a> ·
<a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1"><b>Todas las descargas</b></a> ·
<a href="#la-idea-central"><b>La idea central</b></a>
</p>

## Módulos

Cada módulo es un solo archivo HTML. Se abre en el navegador del celular o de la PC y no necesita internet.

### [1. Provisiones y NIIF 9](contenido/provisiones/README.md)

Cuánto debe guardar el banco por los créditos que quizá no cobre: PD, LGD, EAD y el motor que las junta.

<p align="center"><a href="contenido/provisiones/README.md"><img src="assets/provisiones-1.svg" width="600" alt="Barras: de los clientes más riesgosos, 28.7 % cae en default en tres meses"></a></p>

<p align="center"><a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/provisiones.html"><b>⬇️ Descargar HTML</b></a> · <a href="contenido/provisiones/README.md">Ver las 10 clases</a></p>

### [2. Pricing](contenido/pricing/README.md)

A qué tasa conviene prestar: lo que le cuesta al banco y lo que el cliente está dispuesto a aceptar.

<p align="center"><a href="contenido/pricing/README.md"><img src="assets/pricing-1.svg" width="600" alt="Curvas: la utilidad esperada alcanza su máximo con una tasa de 24.5 %"></a></p>

<p align="center"><a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/pricing.html"><b>⬇️ Descargar HTML</b></a> · <a href="contenido/pricing/README.md">Ver las 5 clases</a></p>

### [3. Proyecto: el modelo](contenido/proyecto/README.md)

Un scorecard de admisión de punta a punta: del target a una PD que se pueda usar para decidir.

<p align="center"><a href="contenido/proyecto/README.md"><img src="assets/proyecto-1.svg" width="600" alt="Puntos de WOE por tramo de edad y la escalera monótona que los resume"></a></p>

<p align="center"><a href="https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/proyecto.html"><b>⬇️ Descargar HTML</b></a> · <a href="contenido/proyecto/README.md">Ver las 5 clases</a></p>

## La idea central

<p align="center"><img src="assets/ecl.svg" width="100%" alt="PD por LGD por EAD: S/ 745 a 12 meses y S/ 1 954 para toda la vida"></p>

Es el ejemplo hecho a mano de la clase 1 de Provisiones. El crédito es el mismo; al pasar de stage 1 a stage 2 solo cambia el horizonte, y la provisión se multiplica por 2.6.

En las animaciones de los módulos cada color significa lo mismo: 🟠 probabilidad · 🔵 lo prestado o ganado · 🟣 fracción que se pierde · 🟢 resultado. El celeste marca los datos observados.

## Más detalles

<details>
<summary><b>Estado y pendientes</b></summary>

- [x] Las 20 clases escritas, con preguntas de repaso
- [x] Lectura en el celular
- [ ] Las clases 5 y 6 de Provisiones se repiten en parte
- [ ] Los números no se han revisado de forma independiente (las animaciones sí recalculan o comparan los que usan)

</details>

<details>
<summary><b>Cómo se construye</b></summary>

- El texto está en [`contenido/`](contenido), con las reglas de redacción en [`GUIA.md`](GUIA.md).
- [`construir.py`](construir.py) arma los HTML y toma estilos y KaTeX de `../../estadistica-no-parametrica/html` (no incluidos aquí).
- [`assets/banner.py`](assets/banner.py) genera la cabecera y [`assets/animaciones.py`](assets/animaciones.py) las demás animaciones.

</details>
