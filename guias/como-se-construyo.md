# Cómo se construyó este repositorio

<picture>
<source media="(max-width: 600px)" srcset="../assets/proceso-celular.svg">
<img src="../assets/proceso.svg" width="100%" alt="Árbol de entradas, proceso y salidas en siete etapas: ordenar, escribir, contrastar, animar, mapear, armar y guiar. Entran diapositivas, cuadernos, hojas de cálculo, normas, un libro y lecturas. Hoy hay 8 animaciones, 3 módulos con 20 clases, 22 fuentes, 12 temas para seguir, 6 de ellos desarrollados, 35 papers y 2 guías. Al final, los próximos pasos: videos, clips cortos, un sistema de estudio y más temas">
</picture>

**Lo que ya puedes abrir:** [los tres módulos](../README.md#módulos) · [las descargas](https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1) · [12 temas más allá del curso](../MAS-ALLA.md) · [las fuentes](../FUENTES.md)

## Las entradas y qué aportó cada una

| Fuente | Qué aportó |
|---|---|
| Diapositivas del curso (7 archivos, 146 láminas) | la teoría de Pricing y de las dos primeras clases de Provisiones |
| Cuadernos en Python (13), con sus datos | los modelos de Provisiones y de Proyecto, y las cifras de su cartera |
| Hojas de cálculo (15) | los ejemplos paso a paso y los casos de Pricing |
| [Normas y guías oficiales](../FUENTES.md): NIIF 9, SBS, Basilea y otras | el texto original de lo que las clases citan |
| [Bellini (2019)](../FUENTES.md#provisiones), libro base de Provisiones | el contraste de los ejemplos revisados y las páginas para profundizar |
| [Lecturas gratuitas](../MAS-ALLA.md) | el origen de los métodos de Proyecto y por dónde empezar cada tema para seguir |

El material del curso y los libros no se publican aquí.

## Etapa por etapa: qué entró, cómo se procesó y qué salió

| Etapa | Entra | Cómo se procesó | Con qué | Sale |
|---|---|---|---|---|
| 1. Ordenar<br>hasta el 21 dic | diapositivas, cuadernos y hojas | **Ordenar:** juntar lo de cada clase y ver qué cubre | Claude | material por clase; no se publica |
| 2. Escribir<br>21 al 23 dic | material por clase | **Escribir:** explicar cada concepto, calcular sus ejemplos antes de escribirlos y cerrar con preguntas | Claude, con las reglas de [`GUIA.md`](../scripts/GUIA.md), y Python | [20 clases](../README.md#módulos) con 105 preguntas |
| 3. Contrastar<br>23 dic | clases, normas, Bellini y lecturas | **Contrastar:** comparar lo que se cita con el texto original y corregir | Claude | [22 fuentes con enlace](../FUENTES.md) y precisiones en las clases |
| 4. Animar<br>23 dic | clases | **Animar:** dibujar ejemplos con las cifras de las clases | Python; [`banner.py`](../scripts/banner.py), [`animaciones.py`](../scripts/animaciones.py) | 8 animaciones |
| 5. Mapear<br>24 dic | clases revisadas, Bellini y lecturas | **Mapear:** buscar qué sigue a cada clase y por dónde empezar | Claude y Python; [`mapa.py`](../scripts/mapa.py) | [mapa de 12 temas](../MAS-ALLA.md) |
| 5. Mapear<br>24 dic | cifras de seis clases y lecturas | **Desarrollar un tema:** partir de números de la clase, simular una cartera con respuesta conocida y ver si el método acierta | Claude y Python; [`salidas.py`](../scripts/salidas.py) | [6 temas extra](../README.md#más-allá-del-curso), dos por módulo |
| 5. Mapear<br>24 dic | arXiv, revistas y sitios de los autores | **Buscar papers:** comprobar que cada uno existe, leer su resumen y ubicarlo en una clase | Claude y Python; [`papers.py`](../scripts/papers.py) | [35 papers](../PAPERS.md) |
| 6. Armar<br>21 al 24 dic | clases, fuentes y temas | **Armar y comprobar:** unir cada módulo con sus estilos y fórmulas, adaptarlo al celular y probarlo | Python; [`construir.py`](../scripts/construir.py) | [3 módulos en HTML](https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1) |
| 7. Guiar<br>24 dic | módulos y temas | **Guiar:** contar los temas y explicar símbolos, siglas y colores | Claude y Python; [`inventario.py`](../scripts/inventario.py) | [cómo leer](como-leer.md) y [cuánto hay para estudiar](../README.md#cuánto-hay-para-estudiar) |

La etapa 6 se repitió con cada cambio. Las fechas salen del historial de cambios.

## Próximos pasos, todavía sin hacer

- **Videos:** cada módulo, en YouTube.
- **Clips cortos:** una idea por video, para TikTok.
- **Sistema de estudio:** llevar ahí todo el material, para practicar.
- **Más temas:** desarrollar los otros seis del [mapa](../MAS-ALLA.md).

**También falta revisar:**

- **Proyecto:** sus lecturas se añadieron después y las clases no se han comparado línea por línea con ellas.
- **Nueva norma de la SBS:** está en consulta un reglamento que reemplazaría al que usan las clases. Si se aprueba, hay que revisarlas.

Este diagrama sale de [`proceso.py`](../scripts/proceso.py).

[Inicio](../README.md) · [Cómo leer](como-leer.md)
