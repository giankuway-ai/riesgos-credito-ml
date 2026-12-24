# Papers

**35 papers** sobre lo que ves en el curso, de 1996 a 2026, agrupados por módulo. Los de este año muestran qué se discute hoy. Si no sabes por dónde empezar, mira los 14 con ★.

<picture>
<source media="(max-width: 600px)" srcset="assets/papers-celular.svg">
<img src="assets/papers.svg" width="100%" alt="Línea de tiempo de 35 papers de 1996 a 2026, agrupados por módulo: Provisiones, Pricing y Proyecto">
</picture>

**Cómo leerlo:** cada fila es una pregunta y avanza de izquierda a derecha; en el celular, de arriba abajo. ★ es por dónde empezar. Lo punteado es una **postura**: lo que cree quien lo escribe, no un resultado.

## Lo que cambia lo que ya estudiaste

- **Rechazados.** Un paper de 2026 llega a lo mismo que el [tema extra](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/rechazados.html): conviene aprobar al azar a unos pocos. En sus experimentos bastó con 2 a 5%.
- **LGD.** El [tema extra](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/lgd.html) separa «¿pierde?» de «¿cuánto?». En hipotecas reales, otro paper de 2026 encontró que **un modelo de una sola etapa fue mejor**. Hay que probar los dos en cada cartera.
- **LightGBM.** Fue el modelo a vencer durante años. En una comparación de 2026, los modelos de tablas ya entrenados dieron mejor promedio, sobre todo con pocos datos.

## Provisiones

### PD a lo largo de la vida del crédito

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 2004 | Pluto y Tasche, *Estimating Probabilities of Default for Low Default Portfolios*. [arXiv cond-mat/0411699](https://arxiv.org/abs/cond-mat/0411699) | usa el límite superior de un intervalo de confianza y respeta el orden de los ratings | [4](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c4) |
| 2011 | Tasche, *Bayesian estimation of probabilities of default for low default portfolios*. [arXiv 1112.5550](https://arxiv.org/abs/1112.5550) | muestra que esos límites se pueden leer como cuantiles de una posterior; publicado en 2013 | [4](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c4) |
| 2017 | ★ Dirick y otros, *Time to default in credit scoring using survival analysis: a benchmark study*. [JORS](https://doi.org/10.1057/s41274-016-0128-9) | los modelos con *splines* y el de cura con un solo evento salen bien parados | [5](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c5) |
| 2025 | ★ Botha y Verster, *Approaches for modelling the term-structure of default risk under IFRS 9*. [arXiv 2507.15441](https://arxiv.org/abs/2507.15441) | explica paso a paso la PD de por vida y cómo diagnosticarla | [5](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c5) |
| 2025 | Botha y otros, *Modelling the term-structure of default risk under IFRS 9 within a multistate regression framework*. [arXiv 2502.14479](https://arxiv.org/abs/2502.14479) | compara cadena de Markov, regresión beta y multinomial en hipotecas: cada una supera a la anterior | [4](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c4) |

### LGD: cuánto se pierde

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 1996 | ★ Papke y Wooldridge, *Econometric methods for fractional response variables*. [versión libre en NBER](https://www.nber.org/papers/t0147) | la logística fraccional del tema extra: no hace falta retocar los extremos | [7](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) |
| 2012 | Loterman y otros, *Benchmarking regression algorithms for loss given default modeling*. [IJF](https://doi.org/10.1016/j.ijforecast.2011.01.006) | buena parte de la variación de la LGD queda sin explicar, con cualquier método | [7](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) |
| 2026 | ★ Botha y otros, *Deriving the term-structure of loan write-off risk under IFRS 9 by using survival analysis*. [arXiv 2603.11897](https://arxiv.org/abs/2603.11897) | modela el castigo con supervivencia; aun así, el modelo de una sola etapa fue el mejor en sus datos | [7](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) |
| 2026 | Qiang y Sigrist, *A Censored Transformed Model for Proportional Outcomes with Boundary Mass*. [arXiv 2606.21515](https://arxiv.org/abs/2606.21515) | con árboles y un efecto de lugar y fecha, es el que mejor predice en hipotecas de EE. UU. | [7](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) |
| 2026 | Botha y otros, *Comparing two approaches for modelling the loss given default of credit cards*. [arXiv 2610.05926](https://arxiv.org/abs/2610.05926) | los triángulos de recuperación se apartan de la pérdida real; la regresión en dos etapas la sigue mejor | [7](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) |

## Pricing

### Qué pasa si cambio la tasa

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 2008 | ★ Karlan y Zinman, *Credit Elasticities in Less-Developed Economies: Implications for Microfinance*. [versión libre en CGD](https://cgdev.org/sites/default/files/12328_file_DemandCredit.KarlanZinman.pdf) | la demanda baja con la tasa, sobre todo por encima de la habitual; el monto responde más al plazo que a la tasa | [4](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c4) |
| 2011 | ★ Phillips y Raffard, *Price-Driven Adverse Selection in Consumer Lending*. [texto completo](https://business.columbia.edu/sites/default/files-efs/imce-uploads/CPRM/2011-3-Price-Driven-Adverse-Selection.pdf) | si los buenos clientes son más sensibles al precio, puede haber segmentos sin ninguna tasa rentable | [4](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c4) |
| 2012 | Einav y otros, *Contract Pricing in Consumer Credit Markets*. [Econometrica](https://web.stanford.edu/~leinav/pubs/ECMA2012.pdf) | modela a la vez quién acepta y quién paga, con datos de cada operación | [4](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c4) |
| 2013 | Phillips, *Optimizing Prices for Consumer Credit*. [texto completo](https://business.columbia.edu/sites/default/files-efs/imce-uploads/CPRM/2013-1_Price_Opt_for_Cons_Credit.pdf) | disposición a pagar y elección de la tasa | [5](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c5) |
| 2016 | Chernozhukov y otros, *Double/Debiased Machine Learning for Treatment and Causal Parameters*. [arXiv 1608.00060](https://arxiv.org/abs/1608.00060) | quita el sesgo que aparece al usar ML para estimar, por ejemplo, una elasticidad | [4](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c4) |
| 2025 | Zhao y otros, *Multi-Treatment-DML: Causal Estimation for Multi-Dimensional Continuous Treatments*. [arXiv 2508.02183](https://arxiv.org/abs/2508.02183) | aplica esa idea a créditos personales, obliga a que más línea no baje el riesgo y lo prueba con un A/B | [4](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c4) |

### Precios que aprenden

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 2017 | ★ Russo y otros, *A Tutorial on Thompson Sampling*. [arXiv 1707.02038](https://arxiv.org/abs/1707.02038) | explica el método del tema extra, y cuándo no conviene | [5](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c5) |
| 2022 | Khraishi y Okhrati, *Offline Deep Reinforcement Learning for Dynamic Pricing of Consumer Credit*. [arXiv 2203.03003](https://arxiv.org/abs/2203.03003) | evita experimentar con clientes; por eso mismo, depende de lo que el historial haya cubierto | [5](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c5) |

## Proyecto

### Rechazados

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 2019 | Kozodoi y otros, *Shallow Self-Learning for Reject Inference in Credit Scoring*. [arXiv 1909.06108](https://arxiv.org/abs/1909.06108) | propone un autoaprendizaje con cuidado y una medida para evaluarlo | [1](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c1) |
| 2024 | ★ Kozodoi y otros, *Fighting Sampling Bias: A Framework for Training and Evaluating Credit Scoring Models*. [arXiv 2407.13009](https://arxiv.org/abs/2407.13009) | con un experimento real, ve poco margen en la inferencia de rechazados y más en evaluar bien | [1](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c1) |
| 2026 | ★ Scarone y Baeza-Yates, *The Illusion of Improvement: Reject Inference Strategies in Credit Scoring*. [arXiv 2606.18479](https://arxiv.org/abs/2606.18479) | al reentrenar sube la exactitud mientras empeora el rechazo; aprobar a unos pocos lo detecta a bajo costo | [1](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c1) |

### Modelos para tablas

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 2017 | Ke y otros, *LightGBM: A Highly Efficient Gradient Boosting Decision Tree*. [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2017/file/6449f44a102fde848669bdd9eb6b76fa-Paper.pdf) | árboles en secuencia, mucho más rápidos de entrenar | [4](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c4) |
| 2022 | Grinsztajn y otros, *Why do tree-based models still outperform deep learning on tabular data?*. [arXiv 2207.08815](https://arxiv.org/abs/2207.08815) | los árboles siguen adelante en 45 bases medianas, de unas 10 000 filas | [4](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c4) |
| 2026 | ★ Baesens y otros, *Tabular Foundation Models for Credit Risk Prediction*. [arXiv 2605.18147](https://arxiv.org/abs/2605.18147) | TabPFN-3 y TabICLv2 dan el mejor promedio sin ajustarlos, sobre todo con pocos datos o pocos defaults | [4](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c4) |
| 2026 | Datta y Prahallad, *When Does a Classifier Help an LLM?*. [arXiv 2608.30086](https://arxiv.org/abs/2608.30086) | en una base de tarjetas, AUC de 0.72 contra 0.79; lo alcanza cuando se le da la predicción del clasificador | [4](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c4) |

### Explicar el modelo

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 2017 | Lundberg y Lee, *A Unified Approach to Interpreting Model Predictions*. [arXiv 1705.07874](https://arxiv.org/abs/1705.07874) | reparte la predicción entre las variables | [4](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c4) |
| 2018 | Rudin, *Stop Explaining Black Box Machine Learning Models for High Stakes Decisions*. [arXiv 1811.10154](https://arxiv.org/abs/1811.10154) | **postura:** en decisiones importantes, explicar una caja negra no basta | [4](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c4) |
| 2019 | ★ Slack y otros, *Fooling LIME and SHAP: Adversarial Attacks on Post hoc Explanation Methods*. [arXiv 1911.02508](https://arxiv.org/abs/1911.02508) | construyen modelos muy sesgados con explicaciones que parecen inocentes | [5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5) |

### Contrafactuales

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 2017 | ★ Wachter y otros, *Counterfactual Explanations without Opening the Black Box*. [arXiv 1711.00399](https://arxiv.org/abs/1711.00399) | propone las explicaciones contrafactuales | [5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5) |
| 2018 | Ustun y otros, *Actionable Recourse in Linear Classification*. [arXiv 1809.06514](https://arxiv.org/abs/1809.06514) | busca cambios posibles en modelos lineales, como la logística del curso | [3](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c3) |
| 2020 | ★ Karimi y otros, *Algorithmic Recourse: from Counterfactual Explanations to Interventions*. [arXiv 2002.06278](https://arxiv.org/abs/2002.06278) | pide pensar en causas antes de recomendar un cambio | [5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5) |
| 2026 | Cavus y Yardimci, *Does Predictive Fairness Imply Recourse Fairness?*. [arXiv 2611.39098](https://arxiv.org/abs/2611.39098) | corregir la predicción no iguala lo que cada grupo tendría que cambiar | [5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5) |

### Equidad

| Año | Paper | Qué aportó | Clase |
|---|---|---|---|
| 2021 | Kozodoi y otros, *Fairness in Credit Scoring: Assessment, Implementation and Profit Implications*. [arXiv 2103.01907](https://arxiv.org/abs/2103.01907) | compara formas de medir y de corregir, mirando la utilidad; publicado en EJOR | [3](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c3) |
| 2022 | Hurlin y otros, *The Fairness of Credit Scoring Models*. [arXiv 2205.10200](https://arxiv.org/abs/2205.10200) | prueba si hay trato desigual e identifica qué variables lo causan | [3](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c3) |
| 2025 | ★ Coots y otros, *Algorithmic Bias in Lending: Evidence from a Fintech Audit*. [arXiv 2512.20753](https://arxiv.org/abs/2512.20753) | encuentra las diferencias en una mala calibración por grupo | [5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5) |

## Ten en cuenta

- Están en inglés. Los de arXiv y los que dicen «texto completo» o «versión libre» se leen gratis; en las revistas, puede que solo el resumen.
- Cada resultado viene del **resumen** que publican sus autores; no se leyó cada paper completo ni se repitieron sus cálculos. Son resultados de **sus** datos.
- Muchos de arXiv, sobre todo los de 2025 y 2026, pueden no haber pasado todavía por revisión de pares. En ellos, el año es el de su primera versión.
- La selección es de este repositorio, no del curso. Revisada el 24 de diciembre de 2026.
- Las normas, libros y guías del curso están en [Fuentes](FUENTES.md); los temas para seguir, en [Más allá del curso](MAS-ALLA.md).
