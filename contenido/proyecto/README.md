# 3. Proyecto: el modelo

Un scorecard de admisión de punta a punta: del target a una PD que se pueda usar para decidir.

**[⬇️ Descargar el módulo completo](https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/proyecto.html)** (HTML, funciona sin internet)

<p align="center"><img src="../../assets/proyecto-1.svg" width="640" alt="Puntos de WOE por tramo de edad y la escalera monótona que los resume"></p>

<p align="center"><sub>Clase 2: el WOE de la edad sube y baja por ruido; la regresión isotónica deja una regla que solo baja.</sub></p>

<p align="center"><img src="../../assets/proyecto-2.svg" width="640" alt="PD del modelo frente al default que ocurrió, en 20 grupos"></p>

<p align="center"><sub>Clase 5: LightGBM en train ordena bien, pero dice 11.3 % donde ocurrió 24.4 %.</sub></p>

## Clases

| | Clase | Pregunta que responde |
|---|---|---|
| 1 | [Problema y diseño: target, ventanas y exclusiones](01.html) | ¿Qué se predice y sobre quién? |
| 2 | [Exploración, default y transformación de variables](02.html) | ¿Qué dicen los datos? |
| 3 | [Familias de variables y regresión logística](03.html) | ¿Cuáles entran y cómo? |
| 4 | [LightGBM, hiperparámetros y SHAP](04.html) | ¿Se puede ordenar mejor y explicarlo? |
| 5 | [Comparación de modelos, LIME y calibración](05.html) | ¿Cuál se queda y qué probabilidad da? |

Los enlaces de la tabla muestran el código fuente de cada clase. Para leerla con formato y fórmulas, descarga el módulo.

[← 2. Pricing](../pricing/README.md) · [Inicio](../../README.md)
