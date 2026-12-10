# Construye una herramienta de reportes de notas

Tienes un CSV con las notas de varios cursos. Vas a construir un comando llamado `notas` que las guarde en SQLite y calcule cuántas hay en cada curso y cuál es su promedio. Si vuelves a importar el mismo archivo, las notas se cuentan una sola vez.

Si necesitas repasar el recorrido de un CSV antes de empezar, haz primero la práctica de generadores. [Lee notas fila por fila](../../docs/practicas/03-leer-notas-csv.md)

## Prueba la herramienta terminada

Abre una terminal dentro de `proyectos/reportes-notas`. Usa Python 3.11 o superior y los comandos de tu sistema. `.venv` es el entorno donde instalarás tu copia de la herramienta.

| Qué hacer | Windows (PowerShell) | macOS o Linux |
| --- | --- | --- |
| Crear el entorno | `py -3 -m venv .venv` | `python3 -m venv .venv` |
| Instalar el proyecto | `.\.venv\Scripts\python.exe -m pip install .` | `./.venv/bin/python -m pip install .` |
| Ver la ayuda | `.\.venv\Scripts\notas.exe --help` | `./.venv/bin/notas --help` |
| Importar el ejemplo | `.\.venv\Scripts\notas.exe importar .\ejemplos\notas.csv` | `./.venv/bin/notas importar ejemplos/notas.csv` |
| Ver el reporte | `.\.venv\Scripts\notas.exe resumen` | `./.venv/bin/notas resumen` |

La primera importación muestra `Notas nuevas: 3. Repetidas: 0.` y el resumen queda así.

```text
Curso | Notas | Promedio
Historia | 1 | 20.00
Matemática | 2 | 14.00
```

SQLite guarda los datos en `notas_practica.sqlite3` dentro de la carpeta desde la que ejecutas el comando. Para usar otro archivo, pon `--base "mi archivo.sqlite3"` **antes** de `importar` o `resumen`. En lo que sigue, `notas` representa el ejecutable de tu sistema de la tabla. [CSV de ejemplo](ejemplos/notas.csv)

## 1. Prepara tus archivos y lee una fila

Crea una carpeta de práctica vacía con esta estructura. Agrega cada archivo cuando llegues a su paso. Usa datos ficticios para practicar.

```text
mi_reportes_notas/
├── datos.csv
├── pyproject.toml
├── src/
│   └── journey_notas/
│       ├── __init__.py
│       ├── lectura_csv.py
│       ├── almacenamiento.py
│       └── cli.py
└── tests/
    └── test_notas.py
```

Copia estas líneas en `datos.csv`. El encabezado nombra las columnas. El identificador distingue una nota de las demás, incluso si dos notas tienen el mismo estudiante y curso.

```csv
registro_id,estudiante,curso,nota
n1,Ana,Matemática,12
n2,Luis,Matemática,16
```

Crea `src/journey_notas/__init__.py` vacío. Dentro de `src/journey_notas/lectura_csv.py`, prueba primero un lector pequeño. `csv.reader()` entrega una lista de valores por fila. El primer `next()` toma el encabezado y `yield` entrega los registros uno a uno.

```python
import csv


def leer_filas(archivo):
    lector = csv.reader(archivo)
    encabezado = next(lector, [])   # [] si el archivo está vacío, en vez de un error
    for valores in lector:
        yield dict(zip(encabezado, valores))
```

**Ejercicio.** Crea temporalmente `src/probar_csv.py` con este bloque y ejecútalo desde la carpeta de práctica con `python3 src/probar_csv.py` o `py -3 .\src\probar_csv.py`. Pide la primera fila y revisa qué tipo tiene el valor de `nota`.

```python
from journey_notas.lectura_csv import leer_filas

with open("datos.csv", encoding="utf-8-sig", newline="") as archivo:
    fila = next(leer_filas(archivo))
    print(fila["estudiante"], fila["nota"], type(fila["nota"]).__name__)
```

Debe salir `Ana 12 str`. El valor se ve como un número, pero todavía es texto. `utf-8-sig` permite leer archivos UTF-8 con o sin la marca que agregan algunos editores al inicio.

## 2. Valida antes de entregar una nota

Reemplaza el lector inicial por `leer_notas(archivo)`. Crea una `dataclass` llamada `Nota` con los cuatro campos del CSV. Usa `frozen=True` para que el registro que ya validaste no se pueda modificar por accidente.

**Ejercicio.** Verifica que el encabezado tenga las cuatro columnas, una vez cada una. Usa los nombres de columna para que el orden pueda variar. Comprueba que cada fila tenga los cuatro valores, quita los espacios de los extremos y convierte `nota` a entero. Si falta un dato o la nota queda fuera de 0 a 20, lanza `ValueError` con el número de línea de `lector.line_num`. Al final, entrega `(linea, Nota(...))` con `yield`.

Adapta tu prueba para llamar a `leer_notas()`. Ahora cada elemento es una tupla `(linea, nota)`, así que cambia el `print()` por `linea, nota = next(leer_notas(archivo))` y `print(linea, nota.nota, type(nota.nota).__name__)`. Con el CSV anterior, la primera tupla debe contener la línea `2` y una nota entera de `12`. Agrega una fila con `21` y recorre todas las filas con `for` para ver el error cuando el programa llegue a ella. El generador valida cada fila al pedirla. [Solución del lector](src/journey_notas/lectura_csv.py)

## 3. Guarda un lote completo en SQLite

Primero practica SQL en una base que vive solo en memoria. Puedes poner este bloque en un archivo temporal y ejecutarlo. El signo `?` reserva el lugar que SQLite rellenará con el valor de la tupla.

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as conexion, conexion:
    conexion.execute("CREATE TABLE ejemplo (nota INTEGER)")
    conexion.execute("INSERT INTO ejemplo (nota) VALUES (?)", (12,))
    conexion.execute("INSERT INTO ejemplo (nota) VALUES (?)", (16,))
    promedio = conexion.execute("SELECT AVG(nota) FROM ejemplo").fetchone()[0]
    print(promedio)
```

Debe salir `14.0`. Ahora, en `almacenamiento.py`, crea una tabla llamada `notas`. Usa `registro_id` como clave primaria para impedir que se guarde dos veces. La restricción `CHECK` comprueba que el valor que llega a SQLite sea entero y esté dentro del rango.

**Ejercicio.** Escribe `importar_notas(base, archivo)`. Abre la conexión y usa `BEGIN IMMEDIATE` para empezar una transacción de escritura. Recorre `leer_notas(archivo)` dentro de esa transacción. Para cada registro, usa su identificador en una consulta con `?` y elige qué hacer.

| Lo que encuentras | Qué debe hacer tu programa |
| --- | --- |
| El identificador es nuevo | Inserta la nota e incrementa el contador de nuevas. |
| El identificador ya tiene esos mismos datos | Incrementa el contador de repetidas. |
| El identificador tiene otros datos | Informa la línea y lanza un error. |

Deja que el error salga del bloque `with conexion`. SQLite puede así deshacer todas las inserciones del lote. Si terminas el bloque normalmente, guarda el lote completo. `closing()` cierra la conexión al final, también si hubo un error.

Crea `src/probar_base.py` con este bloque y ejecútalo desde la carpeta de práctica, igual que hiciste con `probar_csv.py`.

```python
from pathlib import Path

from journey_notas.almacenamiento import importar_notas

with open("datos.csv", encoding="utf-8-sig", newline="") as archivo:
    print(importar_notas(Path("notas_practica.sqlite3"), archivo))
```

La primera ejecución debe mostrar `(2, 0)` y la segunda `(0, 2)`. Luego intenta importar una nota nueva seguida de una inválida. La nota nueva de ese lote tampoco debe aparecer en el reporte. [Solución de almacenamiento](src/journey_notas/almacenamiento.py)

## 4. Pídele a SQLite el reporte

Agrega `resumir_cursos(base)` en el mismo archivo. `GROUP BY curso` reúne las notas del mismo curso. `COUNT(*)` las cuenta y `AVG(nota)` calcula el promedio.

```sql
SELECT curso, COUNT(*), AVG(nota)
FROM notas
GROUP BY curso
ORDER BY curso;
```

**Ejercicio.** Ejecuta la consulta y devuelve las filas. Haz que una base que todavía no tiene notas produzca una lista vacía. Confirma que la consulta devuelve `[("Matemática", 2, 14.0)]` después de importar el CSV de dos notas. Luego agrega una nota de Historia y comprueba que el reporte separa ambos cursos. [Solución del reporte](src/journey_notas/almacenamiento.py)

## 5. Conecta los subcomandos

En `cli.py`, usa `argparse` para definir `importar` y `resumen`. El primero recibe la ruta del CSV. Los dos comparten `--base`, que señala el archivo de SQLite. Empieza con la ayuda de los subcomandos y después conéctalos a las funciones que ya probaste.

**Ejercicio.** Crea `main(argv=None)`. En `importar`, abre el CSV y muestra los contadores. En `resumen`, imprime una línea por curso con el promedio formateado a dos decimales. Si ocurre un error de archivo, validación o SQLite, imprime el mensaje en `sys.stderr` y devuelve `1`. Devuelve `0` cuando termines bien.

Antes de instalar el comando, puedes crear `src/probar_cli.py` con este bloque. Ejecútalo con `--help` y luego con cada subcomando. En macOS o Linux, por ejemplo, ejecuta `python3 src/probar_cli.py --help`. En PowerShell usa `py -3 .\src\probar_cli.py --help`.

```python
from journey_notas.cli import main

raise SystemExit(main())
```

`SystemExit` entrega a la terminal el código que devuelve `main()`. Comprueba que falta un argumento si ejecutas solo `importar` y que un CSV incorrecto muestra el error sin imprimir un mensaje de éxito. [Solución del menú de consola](src/journey_notas/cli.py)

## 6. Empaqueta e instala tu comando

Crea `pyproject.toml`. La sección `[project.scripts]` indica qué función ejecutará Python cuando escribas `notas`.

```toml
[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"

[project]
name = "python-journey-notas"
version = "0.1.0"
description = "Importa notas desde CSV y genera reportes por curso con SQLite."
requires-python = ">=3.11"

[project.scripts]
notas = "journey_notas.cli:main"

[tool.setuptools.packages.find]
where = ["src"]
```

**Ejercicio.** Crea el entorno virtual, instala tu proyecto con los primeros dos comandos de la tabla de inicio y ejecuta la ayuda. Copia la ruta absoluta de `notas` dentro de `.venv`, cambia a otra carpeta y usa esa ruta para volver a ejecutar `--help`. Comprueba también `resumen` desde allí. Ahora el comando funciona fuera de la carpeta de código.

> **Mientras desarrollas.** `pip install .` copia tu código al entorno: si después editas `src/`, el comando `notas` sigue usando la copia vieja hasta que vuelvas a instalar. Para no repetirlo en cada cambio, instala en modo editable con `python -m pip install -e .` (en Windows, `.\.venv\Scripts\python.exe -m pip install -e .`). Así `notas` usa directamente los archivos de `src/`.

## 7. Verifica tus resultados

Crea `tests/test_notas.py` y escribe una primera prueba del lector. `io.StringIO` se comporta como un archivo de texto en memoria. `assertEqual()` compara lo que devolvió el lector con lo que esperabas.

```python
import unittest
from io import StringIO

from journey_notas.lectura_csv import Nota, leer_notas


class PruebasDeLectura(unittest.TestCase):
    def test_primera_nota(self):
        archivo = StringIO("registro_id,estudiante,curso,nota\nn1,Ana,Matemática,12\n")
        self.assertEqual(next(leer_notas(archivo)), (2, Nota("n1", "Ana", "Matemática", 12)))
```

**Ejercicio.** Escribe una prueba donde se rechace una nota de `21`. Después prueba el comando completo con una carpeta temporal distinta para cada prueba y pasa su base con `--base`.

| Qué pruebas | Qué debes comprobar |
| --- | --- |
| Importas `datos.csv` dos veces | La primera vez se agregan dos notas. La segunda aparecen dos repetidas y cero nuevas. |
| Intentas cambiar el valor de `n1` | El error identifica el registro y no cambia el reporte anterior. |
| Importas una fila válida seguida de una nota de `21` | El error indica la línea de la nota inválida y el lote completo se revierte. |
| Pides el reporte de una base nueva | Aparece `Todavía no hay notas.` |
| Usas `--base` con una carpeta que no existe | El comando termina con código 1 e indica qué carpeta falta. |
| Importas un CSV guardado en otra codificación | El comando pide guardarlo como «CSV UTF-8». |

Para ejecutar la suite de referencia, instala primero el proyecto y corre el comando desde la carpeta de este proyecto. Con las pruebas de referencia deben pasar todos los casos y el resumen final debe decir `OK`. [Pruebas unitarias y de integración](tests/test_notas.py)

| Sistema | Comando |
| --- | --- |
| Windows (PowerShell) | `.\.venv\Scripts\python.exe -m unittest discover -s tests -v` |
| macOS o Linux | `./.venv/bin/python -m unittest discover -s tests -v` |

**Reto.** Agrega al reporte la nota mínima y máxima de cada curso con `MIN(nota)` y `MAX(nota)`. Antes de cambiar el código, escribe una prueba donde Matemática tenga 12 y 16 y comprueba que falla hasta que el reporte muestre ambos extremos.
