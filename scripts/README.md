# Programas

Para estudiar no hace falta abrir esta carpeta. Se ejecutan desde la raíz del repositorio.

| Archivo | Qué hace | Qué escribe |
|---|---|---|
| [`construir.py`](construir.py) | une las clases de `contenido/<módulo>/trabajo/`, arma las fórmulas y agrega «Más allá del curso» y «Fuentes»; también arma los temas extra | `provisiones.html`, `pricing.html` y `proyecto.html`, en la raíz, y `mas-alla/<tema>.html` |
| [`salidas.py`](salidas.py) | ejecuta el código de un tema extra y guarda lo que imprime; las cifras del texto salen de ahí | `mas-alla/trabajo/<tema>.json` |
| [`inventario.py`](inventario.py) | cuenta los temas de [`inventario.json`](inventario.json) | los gráficos y el texto de «Cuánto hay para estudiar» |
| [`mapa.py`](mapa.py) | dibuja las 20 clases y los 12 temas que salen de ellas, desde `inventario.json` | `mapa.svg` y su versión de celular |
| [`papers.py`](papers.py) | escribe `PAPERS.md` y su línea de tiempo desde una sola lista | `papers.svg` y su versión de celular |
| [`animaciones.py`](animaciones.py) | dibuja la idea central y dos animaciones por módulo; comprueba cifras contra las clases | `ecl.svg` y los seis `<módulo>-N.svg` |
| [`banner.py`](banner.py) | dibuja la cabecera | `banner.svg` |
| [`proceso.py`](proceso.py) | dibuja [cómo se construyó](../guias/como-se-construyo.md) | `proceso.svg` y su versión de celular |

```bash
python3 scripts/construir.py                                  # los tres módulos
python3 scripts/inventario.py . scripts/inventario.json       # los KPIs de la portada
python3 scripts/mapa.py . scripts/inventario.json             # el mapa
```

- `construir.py` necesita Node y los estilos y KaTeX de `../../estadistica-no-parametrica/html`, que no están aquí.
- Los tres HTML se quedan en la raíz porque esa es su dirección pública.
- Un tema nuevo se escribe en [`MAS-ALLA.md`](../MAS-ALLA.md) y en `inventario.json`; si no coinciden, `construir.py` avisa.
- [`GUIA.md`](GUIA.md) tiene las reglas para escribir una clase.
