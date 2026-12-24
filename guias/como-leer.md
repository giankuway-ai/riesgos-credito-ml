# Cómo leer este repositorio

Qué significa cada nombre, color, sigla y letra.

[Tipos de material](#tipos-de-material) · [Temas](#temas) · [Colores](#colores) · [En las clases](#en-las-clases) · [Siglas](#siglas) · [Letras que se repiten](#letras-que-se-repiten)

## Tipos de material

| Nombre | Qué es | Del curso |
|---|---|---|
| **Módulo** | un archivo HTML con todas sus clases; se lee en línea o se descarga | sí |
| **Clase** | la explicación completa de una clase, con ejemplos y preguntas | se basa en su material |
| **Precisiones** | lo que se corrigió o se aclaró al revisar cada clase | no |
| [**Más allá del curso**](../MAS-ALLA.md) | temas para seguir, con una lectura para empezar | no |
| **Tema extra** | uno de esos temas, desarrollado aquí con código y ejercicios | no |
| [**Papers**](../PAPERS.md) | lo que se investiga sobre cada módulo, resumido; ★ es por dónde empezar y lo punteado, una postura | no |
| [**Fuentes**](../FUENTES.md) | los libros, normas y guías, con su enlace | las que cita y otras añadidas |

## Temas

En [Cuánto hay para estudiar](../README.md#cuánto-hay-para-estudiar), cada clase cuenta como un tema del profesor.

| En el gráfico | Qué significa |
|---|---|
| verde | lo enseña el profesor |
| azul | extra, para leer aquí |
| punteado | extra, con enlace a su lectura |

En el [mapa](../MAS-ALLA.md):

| Marca | Qué significa |
|---|---|
| placa **1e** | una clase del curso: módulo 1, quinta clase |
| círculo relleno | un tema para seguir que ya se puede leer aquí |
| círculo vacío | un tema para seguir, con enlace a su lectura |
| **← 1e** | la clase de la que sale ese grupo de temas |

## Colores

En las animaciones de los módulos y en la idea central, cada color significa siempre lo mismo:

| Color | Qué es |
|---|---|
| 🟠 naranja | probabilidad (PD, aceptación) |
| 🔵 azul | dinero prestado o ganado |
| 🟣 morado | fracción que se pierde (LGD) |
| 🟢 verde | resultado |
| celeste | datos observados |

Hay dos excepciones. En la cabecera, verde, amarillo y rojo son los stages 1, 2 y 3. En el mapa, los KPIs y «Cómo se construyó», los colores solo separan grupos.

## En las clases

| Recuadro | Para qué es |
|---|---|
| verde | la idea que hay que llevarse |
| amarillo | cuidado: un error frecuente, un límite o algo por verificar |
| beige | un ejemplo con números |
| pregunta plegada | intenta responderla antes de abrirla |

**Decimales:** todo el material usa punto (0.5).

## Siglas

| Sigla | Qué es | Dónde se explica |
|---|---|---|
| **PD** | probabilidad de default (incumplimiento) | [Provisiones, clase 1](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c1) |
| **LGD** | fracción de la deuda que se pierde si hay default | [Provisiones, clase 7](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) |
| **EAD** | cuánto debe el cliente al caer en default | [Provisiones, clase 8](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c8) |
| **ECL** | pérdida esperada: junta PD, LGD y EAD | [Provisiones, clase 9](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c9) |
| **Stage** o etapa | 1, sin deterioro importante; 2, subió el riesgo; 3, deteriorado | [Provisiones, clase 2](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c2) |
| **SICR** | aumento significativo del riesgo: lo que lleva de stage 1 a 2 | [Provisiones, clase 2](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c2) |
| **PIT** y **TTC** | PD del momento actual y PD promedio del ciclo | [Provisiones, clase 1](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c1) |
| **ELBE** | mejor estimación de la pérdida de lo que ya está en default | [Provisiones, clase 7](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c7) |
| **WOE** | riesgo de un tramo; **alto es mejor cliente**, en los dos módulos que lo usan | [Provisiones, clase 4](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c4) |
| **PSI** | cuánto cambió la población entre dos muestras | [Provisiones, clase 4](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c4) |
| **OOT** | muestra de un periodo posterior, para probar el modelo | [Proyecto, clase 1](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c1) |
| **PLV** | lo que gana un crédito en toda su vida | [Pricing, clase 2](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c2) |
| **WTP** | disposición a pagar: la tasa que el cliente acepta | [Pricing, clase 4](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c4) |
| **TT** o FTP | precio interno del dinero que cobra Tesorería | [Pricing, clase 1](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c1) |
| **RAROC** | rentabilidad ajustada al riesgo, sobre el capital | [Pricing, clase 2](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c2) |

## Letras que se repiten

Son notaciones habituales de temas distintos, así que se conservan. Guíate por la clase:

| Letra | Significados |
|---|---|
| **β** | coeficiente de una regresión · forma de la curva Weibull ([Pricing, clase 2](https://giankuway-ai.github.io/riesgos-credito-ml/pricing.html#c2)) · inercia al optimizar ([Proyecto, clase 5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5)) · peso del recall en F<sub>β</sub> ([Provisiones, clase 9](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c9)) |
| **θ** | desplazamiento del mes por la economía ([Provisiones, clase 6](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c6)) · parámetros que se optimizan ([Proyecto, clase 5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5)) |
| **ρ** | correlación de activos de Basilea ([Provisiones, clase 1](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c1)) · varianza de los θ ([clase 6](https://giankuway-ai.github.io/riesgos-credito-ml/provisiones.html#c6)) · correlación entre variables ([Proyecto, clase 3](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c3)) · memoria del gradiente ([Proyecto, clase 5](https://giankuway-ai.github.io/riesgos-credito-ml/proyecto.html#c5)) |
| **B y G** | total de malos (*bad*) y de buenos (*good*) |

[Inicio](../README.md) · [Cómo se construyó](como-se-construyo.md)
