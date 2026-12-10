# Avanzado · Lee notas fila por fila

En el nivel intermedio guardaste y recuperaste una lista. Ahora imagina una tabla con miles de notas. Para calcular su promedio basta con sumar las notas y contarlas mientras pasan por el programa. Usaremos un generador para entregar una nota cada vez que el bucle la pida. [Práctica intermedia](02-guardar-notas.md)

Crea una carpeta de práctica vacía y guarda dentro un archivo de texto llamado `notas_practica.csv` con estas tres líneas. `nota` es el nombre de la columna. Los números son los valores de sus filas.

```text
nota
12
16
```

Crea también `resumen_csv.py`. En cada paso reemplaza el contenido de ese script por el bloque completo, guarda y ejecuta desde la carpeta de práctica.

| Sistema | Comando para ejecutar |
| --- | --- |
| Windows, en PowerShell | `py -3 .\resumen_csv.py` |
| macOS o Linux | `python3 resumen_csv.py` |

## 1. Lee la tabla

`csv.DictReader()` usa la primera línea como encabezado. En cada vuelta del bucle da una fila como diccionario. Puedes usar `fila["nota"]` para obtener el texto de esa columna.

```python
import csv

with open("notas_practica.csv", encoding="utf-8-sig", newline="") as archivo:
    for fila in csv.DictReader(archivo):
        print(fila["nota"])
```

Aparecen `12` y `16` en líneas separadas. El bloque `with` cierra el archivo al terminar y `newline=""` deja que el módulo `csv` interprete los saltos de línea. `utf-8-sig` lee igual un CSV UTF-8 normal y uno guardado desde Excel, que añade una marca invisible al inicio; con `utf-8` esa marca se pegaría al nombre de la primera columna.

## 2. Entrega una nota a la vez

Mueve la lectura a una función. `yield` entrega un valor y deja la función en pausa. En la siguiente vuelta del bucle, la función continúa donde quedó. Una función con `yield` crea un generador cuando la llamas.

```python
import csv


def leer_notas(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            yield int(fila["nota"])


for nota in leer_notas("notas_practica.csv"):
    print(nota)
```

La salida se ve igual. Ahora el bucle recibe números enteros porque `int()` convierte cada valor antes de entregarlo.

## 3. Suma y cuenta en la misma vuelta

Cada vez que recibas una nota, añádela al total y aumenta la cantidad en 1. `total += nota` hace la misma suma que `total = total + nota`, que usaste en el nivel básico. Con el total y la cantidad puedes calcular el promedio aunque el archivo tenga muchas filas.

```python
import csv


def leer_notas(ruta):
    with open(ruta, encoding="utf-8-sig", newline="") as archivo:
        for fila in csv.DictReader(archivo):
            yield int(fila["nota"])


total = 0
cantidad = 0

for nota in leer_notas("notas_practica.csv"):
    total += nota
    cantidad += 1

if cantidad == 0:
    print("El archivo no tiene notas.")
else:
    print(f"Promedio de {cantidad} notas: {total / cantidad:.2f}")
```

Con los datos iniciales debe aparecer `Promedio de 2 notas: 14.00`. La misma vuelta del bucle sirve para sumar y contar.

## Comprueba que lo entendiste

Predice qué saldrá si agregas una tercera nota de `20`. Luego deja solo el encabezado `nota` en el archivo y predice qué mostrará el programa.

<details>
<summary>Ver resultados esperados</summary>

- Con una nota adicional de 20 → `Promedio de 3 notas: 16.00`
- Con solo el encabezado → `El archivo no tiene notas.`

</details>

Usa el lector fila por fila para construir una herramienta instalable que guarde notas en SQLite y genere reportes. [Proyecto de reportes](../../proyectos/reportes-notas/README.md) · [Roadmap avanzado](../roadmap/avanzado.md)
