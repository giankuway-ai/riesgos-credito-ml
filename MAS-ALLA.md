# Más allá del curso

El curso llega hasta calcular una provisión, fijar una tasa y calibrar un modelo de admisión. De ahí salen **12 temas** para seguir. Cada uno parte de una clase de este material y tiene una lectura gratuita para empezar. **Seis ya están desarrollados aquí**, dos por módulo, con código en Python y ejercicios resueltos: son los que dicen «Leer aquí».

<picture>
<source media="(max-width: 600px)" srcset="assets/mapa-celular.svg">
<img src="assets/mapa.svg" width="100%" alt="Mapa con las 20 clases del curso y 12 temas para seguir: seis salen de Provisiones, tres de Pricing y tres de Proyecto">
</picture>

**Cómo leerlo:** la placa cuadrada (1e) es una clase del curso: módulo 1, quinta clase. El círculo es un tema para seguir: relleno, si ya se puede leer aquí; vacío, si lleva a su lectura. «← 1e» dice de qué clase sale.

La selección es una propuesta de este repositorio, no del curso ni de los libros.

## Si solo vas a estudiar tres cosas

1. **Supervivencia.** Sigue directo de la clase 5 de Provisiones: ya calculas hazard y supervivencia contando; aquí dependen de cada cliente.
2. **Efecto causal del precio.** La clase 4 de Pricing avisa que la curva describe lo observado, no lo que pasa si cambias la tasa. Aquí está cómo saberlo.
3. **Inferencia de rechazados.** Un modelo de admisión aprende de créditos otorgados, pero decide sobre todos los que solicitan.

## Provisiones

| Tema | Qué responde | Sale de | Empieza por (gratis) | Para profundizar |
|---|---|---|---|---|
| **Supervivencia** | ¿Cuándo cae cada cliente, según sus características, si muchos aún no han caído? | [clase 5](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c5) | **[Leer aquí](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/supervivencia.html)** · [Introducción de lifelines](https://lifelines.readthedocs.io/en/latest/Survival%20Analysis%20intro.html) (Python) | Bellini, 3.4, p. 112 |
| **Riesgos en competencia** | ¿Y si el cliente puede caer o cancelar, y una cosa impide la otra? | [clases 5](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c5) [y 8](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c8) | [Guía de Therneau y otros](https://cran.r-project.org/web/packages/survival/vignettes/compete.pdf) (R) | Bellini, 5.4, p. 231 |
| **Regresión para la LGD** | ¿Cómo modelo una pérdida entre 0 y 1 que se amontona en los extremos? | [clase 7](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) | **[Leer aquí](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/lgd.html)** · [Regresión beta en R](https://cran.r-project.org/web/packages/betareg/vignettes/betareg.html) | Bellini, 4.4, p. 182 (Tobit, beta y mixturas) |
| **Carteras con pocos defaults** | ¿Qué PD pongo si casi nadie ha caído? | [clase 4](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c4) | [Pluto y Tasche](https://arxiv.org/abs/cond-mat/0411699) | Bellini, 2.5, p. 66 |
| **Escenarios macro** | ¿Qué cambia si las variables macro comparten una tendencia de largo plazo? | [clase 6](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c6) | [Hyndman y Athanasopoulos, VAR](https://otexts.com/fpp3/VAR.html) (R) | Bellini, 6.2, p. 259 (VAR y corrección de error) |
| **Riesgo climático** | ¿Cómo paso de un ajuste puntual por un evento a una gestión permanente? | [clase 10](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c10) | [Principios del Comité de Basilea](https://www.bis.org/bcbs/publ/d532.pdf) (2022) | Bellini no lo trata |

## Pricing

| Tema | Qué responde | Sale de | Empieza por (gratis) | Para profundizar |
|---|---|---|---|---|
| **Efecto causal del precio** | Si subo la tasa un punto, ¿cuántos dejan de aceptar por eso y no por otra cosa? | [clase 4](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c4) | **[Leer aquí](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/precio_causal.html)** · [Facure, cap. 2: experimentos](https://matheusfacure.github.io/python-causality-handbook/02-Randomised-Experiments.html) (Python) | [Facure, cap. 18: efectos distintos por cliente](https://matheusfacure.github.io/python-causality-handbook/18-Heterogeneous-Treatment-Effects-and-Personalization.html) |
| **Precios que aprenden** | ¿Cómo pruebo tasas sin perder tanto mientras aprendo? | [clases 4](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c4) [y 5](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c5) | **[Leer aquí](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/precios_que_aprenden.html)** · [Slivkins, *Introduction to Multi-Armed Bandits*](https://arxiv.org/abs/1904.07272), cap. 1 | el mismo libro, los capítulos siguientes |
| **Capital y riesgo de cartera** | ¿De dónde sale la fórmula de Basilea y qué supone de la cartera? | [clase 2](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c2) | [Nota explicativa del Comité de Basilea](https://www.bis.org/publications/explanatory-note-basel-ii-irb-risk-weight-functions.pdf) (2005) | Bellini, 1.4 y 6.4.2, p. 14 y 283 |

## Proyecto

| Tema | Qué responde | Sale de | Empieza por (gratis) | Para profundizar |
|---|---|---|---|---|
| **Inferencia de rechazados** | ¿Cómo corrijo que solo vi pagar a quienes aprobé? | [clase 1](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c1) | **[Leer aquí](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/rechazados.html)** · [Chen y Åstebro](https://cer.business-school.ed.ac.uk/wp-content/uploads/sites/55/2017/03/chen-astebro.pdf) | [*Fighting Sampling Bias*](https://arxiv.org/abs/2407.13009) (2024), entrenar y evaluar con el sesgo |
| **Equidad del modelo** | ¿Trata peor a algún grupo, aunque esa variable no entre? La zona puede delatarla. | [clase 3](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c3) | [Barocas, Hardt y Narayanan](https://fairmlbook.org/classification.html), clasificación | el resto del [libro](https://fairmlbook.org/) |
| **Explicaciones contrafactuales** | ¿Qué tendría que cambiar este cliente para que lo aprueben? | [clases 4](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c4) [y 5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5) | **[Leer aquí](https://giankuway-ai.github.io/riesgos-credito-ml/mas-alla/contrafactuales.html)** · [Molnar, cap. 15](https://christophm.github.io/interpretable-ml-book/counterfactual.html) | el resto del [libro](https://christophm.github.io/interpretable-ml-book/) |

## Ten en cuenta

- Lo que se investiga hoy sobre estos temas está en **[Papers](PAPERS.md)**.
- **Bellini** es *IFRS 9 and CECL Credit Risk Modelling and Validation* (2019), el libro base de Provisiones. Es de pago; las páginas son las impresas. La ficha está en [Fuentes](FUENTES.md).
- Las lecturas gratuitas están en inglés. Se comprobó que abren el 24 de diciembre de 2026.
- Los temas con «Leer aquí» están desarrollados en este repositorio, con datos simulados. En los demás, esta página solo dice por dónde seguir.
