# 3. Proyecto: el modelo

Un scorecard de admisión de punta a punta: del target a una PD que se pueda usar para decidir.

**[📖 Leer en línea](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html)** · **[⬇️ Descargar el módulo completo](https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/proyecto.html)** (HTML, funciona sin internet)

<p align="center"><a href="https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c2"><img src="../../assets/proyecto-1.svg" width="640" alt="Puntos de WOE por tramo de edad y la escalera monótona que los resume"></a></p>

<p align="center"><sub>Clase 2: el WOE de la edad sube y baja por ruido; la regresión isotónica deja una regla que solo baja.</sub></p>

<p align="center"><a href="https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5"><img src="../../assets/proyecto-2.svg" width="640" alt="PD del modelo frente al default que ocurrió, en 20 grupos"></a></p>

<p align="center"><sub>Clase 5: LightGBM en train ordena bien, pero dice 11.3 % donde ocurrió 24.4 %.</sub></p>

## Clases

| | Clase | Pregunta que responde |
|---|---|---|
| 1 | [Problema y diseño: target, ventanas y exclusiones](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c1) | ¿Qué se predice y sobre quién? |
| 2 | [Exploración, default y transformación de variables](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c2) | ¿Qué dicen los datos? |
| 3 | [Familias de variables y regresión logística](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c3) | ¿Cuáles entran y cómo? |
| 4 | [LightGBM, hiperparámetros y SHAP](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c4) | ¿Se puede ordenar mejor y explicarlo? |
| 5 | [Comparación de modelos, LIME y calibración](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5) | ¿Cuál se queda y qué probabilidad da? |

Cada enlace abre la clase en el navegador, con formato y fórmulas. La carpeta `trabajo/` guarda los textos de los que sale el módulo: para estudiar no hace falta abrirla.

[← 2. Pricing](../pricing/README.md) · [Inicio](../../README.md) · [Cómo leer](../../guias/como-leer.md)
