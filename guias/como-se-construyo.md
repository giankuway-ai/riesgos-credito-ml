# Cómo se construyó este repositorio

<picture>
<source media="(max-width: 600px)" srcset="../assets/proceso-celular.svg">
<img src="../assets/proceso.svg" width="100%" alt="Nueve pasos: reunir, escribir, calcular, armar, ajustar a celular, publicar, animar, contrastar y ampliar">
</picture>

**Lo que ya puedes abrir:** [los tres módulos](../README.md#módulos) · [las descargas](https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1) · [12 temas más allá del curso](../MAS-ALLA.md) · [las fuentes](../FUENTES.md)

## De dónde salió

| Fuente | Qué aportó |
|---|---|
| Diapositivas, cuadernos y hojas de cálculo del curso | las 20 clases y las cifras de su cartera |
| Bellini (2019), libro base de Provisiones | contraste de los ejemplos revisados y páginas para profundizar |
| NIIF 9, reglamento de la SBS y marco de Basilea | contraste de lo que las clases dicen de cada norma |
| Lecturas gratuitas | el origen de los métodos de Proyecto y los 12 temas para seguir |

El material del curso y los libros no se publican aquí. Cada fuente, con su enlace, está en [Fuentes](../FUENTES.md).

## Paso por paso

| Paso | Entra | Qué se hizo | Con qué | Sale |
|---|---|---|---|---|
| 1. Reunir | material del curso | ordenarlo por clase | en la PC | no se publica |
| 2. Escribir | ese material | explicar cada concepto con su ejemplo y sus preguntas | Claude, con las reglas de [`GUIA.md`](../scripts/GUIA.md) | [20 clases](../README.md#módulos) |
| 3. Calcular | los ejemplos | calcular los números antes de escribirlos | Python, sin script publicado | las cifras de las clases |
| 4. Armar | las 20 clases | unir cada módulo, con estilos y fórmulas dentro del archivo | [`construir.py`](../scripts/construir.py) | un HTML por módulo |
| 5. Ajustar a celular | los tres HTML | índice plegable, tablas en tarjetas y diagramas deslizables | [`construir.py`](../scripts/construir.py) | los mismos, legibles en el celular |
| 6. Publicar | los tres HTML | subirlos para leer en línea o descargar | GitHub | [descargas](https://github.com/giankuway-ai/riesgos-credito-ml/releases/tag/v1) |
| 7. Animar | ejemplos de las clases | dibujar la cabecera, la idea central y dos animaciones por módulo | [`banner.py`](../scripts/banner.py), [`animaciones.py`](../scripts/animaciones.py) | 8 animaciones |
| 8. Contrastar | clases, normas y libro | comparar lo que se cita con el texto original y corregir | Claude, sobre los textos oficiales | [fuentes con enlaces](../FUENTES.md) y precisiones |
| 9. Ampliar | clases y lecturas | buscar qué sigue a cada clase y por dónde empezar | Claude; [`mapa.py`](../scripts/mapa.py), [`inventario.py`](../scripts/inventario.py) | [12 temas](../MAS-ALLA.md) |

Las clases se publicaron el 21 de diciembre de 2026; la versión para celular, el 22; las animaciones y las fuentes, el 23, y los temas para seguir, el 24. En Proyecto, las lecturas se añadieron después y sus clases no se contrastaron línea por línea con ellas.

[Inicio](../README.md) · [Cómo leer](como-leer.md)
