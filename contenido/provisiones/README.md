# 1. Provisiones y NIIF 9

Cuánto debe guardar el banco por los créditos que quizá no cobre: PD, LGD, EAD y el motor que las junta.

**[📖 Leer en línea](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html)** · **[⬇️ Descargar el módulo completo](https://github.com/giankuway-ai/riesgos-credito-ml/releases/download/v1/provisiones.html)** (HTML, funciona sin internet)

<p align="center"><a href="https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c5"><img src="../../assets/provisiones-1.svg" width="640" alt="Barras: de los clientes más riesgosos, 28.7 % cae en default en tres meses"></a></p>

<p align="center"><sub>Clase 5: de los clientes del bucket más riesgoso (B12), en qué mes cae cada parte. Esa curva entra al ECL.</sub></p>

<p align="center"><a href="https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c6"><img src="../../assets/provisiones-2.svg" width="640" alt="Barras: la PD a 12 meses, a 5 años y de toda la vida"></a></p>

<p align="center"><sub>Clase 6: la PD crece con el horizonte. Por eso pasar de stage 1 a stage 2 sube la provisión.</sub></p>

## Clases

| | Clase | Pregunta que responde |
|---|---|---|
| 1 | [Fundamentos de NIIF 9 y pérdida esperada](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c1) | ¿Qué se provisiona y por qué? |
| 2 | [Staging, SICR y cálculo de la provisión](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c2) | ¿12 meses o toda la vida? |
| 3 | [Construir la base de la PD a 12 meses](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c3) | ¿Con qué datos? |
| 4 | [Scorecard: WOE, logística, calibración y validación](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c4) | ¿Quién y cuántos? |
| 5 | [PD de vida: buckets, matriz y PD marginal](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c5) | ¿En qué momento? |
| 6 | [Forward looking: θ, macro y escenarios](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c6) | ¿Y si cambia la economía? |
| 7 | [LGD: workout, cura, severidad y ELBE](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) | ¿Qué fracción pierdo? |
| 8 | [EAD: cronograma, mora, prepago y líneas](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c8) | ¿Cuánto me deberá? |
| 9 | [Staging (SICR) y cálculo del ECL](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c9) | ¿Cómo se junta todo? |
| 10 | [Backtesting, gasto y overlays](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c10) | ¿Acertamos? ¿Por qué subió el gasto? |

Cada enlace abre la clase en el navegador, con formato y fórmulas. La carpeta `trabajo/` guarda los textos de los que sale el módulo: para estudiar no hace falta abrirla.

[Inicio](../../README.md) · [Cómo leer](../../guias/como-leer.md) · [2. Pricing →](../pricing/README.md)
