# Construye un gestor de estudiantes con JSON

En el nivel básico guardaste notas mientras el programa estaba abierto. Ahora vas a registrar a Ana, guardar sus notas de 12 y 16 y comprobar que sigue teniendo un promedio de 14.00 después de cerrar y volver a abrir el programa. Harás cada parte por separado para saber dónde buscar si falla algo.

Antes de empezar, conviene que puedas crear una función, recorrer una lista y ejecutar un archivo `.py`. Si quieres repasar cómo se lee y se escribe JSON, empieza por la práctica corta. [Proyecto básico](../gestor-notas/README.md) · [Práctica de JSON](../../docs/practicas/02-guardar-notas.md)

En las soluciones verás anotaciones como `nombre: str` o `-> float | None`. Indican qué tipo espera y devuelve cada función; Python no las comprueba al ejecutar, así que puedes leerlas como documentación. Para las pruebas del paso 7 te ayudará la lección de `unittest`. [Anotaciones de tipos](../../09_avanzado/01_temario/05_anotaciones_de_tipos.py) · [Pruebas con unittest](../../08_modulos/01_temario/02_pruebas_con_unittest.py)

## 1. Crea tu propio proyecto

Crea una carpeta vacía llamada `mi_gestor_estudiantes` y abre la terminal allí. Dentro vas a crear estos archivos conforme los necesites.

| Archivo | Qué hace |
| --- | --- |
| `estudiantes.py` | Guarda las reglas para registrar, buscar y evaluar estudiantes. |
| `almacenamiento.py` | Convierte los registros en JSON y los recupera desde un archivo. |
| `app.py` | Pregunta qué hacer y llama a las funciones anteriores. |
| `tests/test_gestor.py` | Comprueba que los resultados sean los esperados. |

Crea también `prueba_modelo.py` con `print("Mi gestor de estudiantes")`. Úsalo para probar las funciones antes de conectar el menú. Ejecuta los scripts desde la carpeta de práctica. Cambia el nombre del archivo en el comando según el paso.

| Sistema | Comando de ejemplo |
| --- | --- |
| Windows, en PowerShell | `py -3 .\prueba_modelo.py` |
| macOS o Linux | `python3 prueba_modelo.py` |

## 2. Representa un estudiante

Un estudiante tiene un nombre, una carrera y una lista de notas. Una clase reúne esos datos y las operaciones que puedes hacer con ellos. `@dataclass` crea por ti la parte que recibe `nombre` y `carrera` al construir un estudiante. `field(default_factory=list)` le da su propia lista vacía a cada persona.

**Ejercicio.** En `estudiantes.py`, crea la clase `Estudiante`. Añade `agregar_nota()` para aceptar enteros de 0 a 20 y `promedio()` para devolver el resultado. Devuelve `None` si todavía faltan notas. Usa `raise ValueError(...)` cuando la nota sea inválida.

<details>
<summary>Ver solución de la clase</summary>

```python
from dataclasses import dataclass, field


@dataclass
class Estudiante:
    nombre: str
    carrera: str
    notas: list[int] = field(default_factory=list)

    def agregar_nota(self, nota: int) -> None:
        if type(nota) is not int or not 0 <= nota <= 20:
            raise ValueError("La nota debe ser un número entero entre 0 y 20.")
        self.notas.append(nota)

    def promedio(self) -> float | None:
        if not self.notas:
            return None
        return sum(self.notas) / len(self.notas)
```

`self` es el estudiante sobre el que llamas al método. El chequeo de tipo también rechaza valores como `True` si llegan desde el JSON.

</details>

Pon este ejemplo en `prueba_modelo.py` y ejecútalo.

```python
from estudiantes import Estudiante

ana = Estudiante("Ana", "Sistemas")
print(ana.promedio())
ana.agregar_nota(12)
ana.agregar_nota(16)
print(ana.promedio())
```

Debe aparecer `None` y luego `14.0`. Crea a Luis en la misma prueba y confirma que su lista sigue vacía.

## 3. Registra y busca estudiantes

**Ejercicio.** Crea dos funciones debajo de la clase. La primera busca un nombre en una lista de estudiantes y devuelve el registro o `None`. La segunda quita espacios de los extremos con `.strip()`, rechaza campos vacíos y evita un segundo registro con el mismo nombre.

En este proyecto de práctica, usamos el nombre para buscar. `.casefold()` permite comparar `Ana` con `ANA` sin cambiar cómo se guarda ni cómo se muestra el nombre.

<details>
<summary>Ver solución de búsqueda y registro</summary>

```python
def buscar_estudiante(estudiantes: list[Estudiante], nombre: str) -> Estudiante | None:
    nombre_buscado = nombre.strip().casefold()
    for estudiante in estudiantes:
        if estudiante.nombre.casefold() == nombre_buscado:
            return estudiante
    return None


def registrar_estudiante(estudiantes: list[Estudiante], nombre: str, carrera: str) -> Estudiante:
    nombre = nombre.strip()
    carrera = carrera.strip()
    if not nombre or not carrera:
        raise ValueError("El nombre y la carrera son obligatorios.")
    if buscar_estudiante(estudiantes, nombre) is not None:
        raise ValueError(f"Ya existe un estudiante con el nombre «{nombre}».")

    estudiante = Estudiante(nombre, carrera)
    estudiantes.append(estudiante)
    return estudiante
```

</details>

Reemplaza la prueba anterior por una que importe las dos funciones. Registra `" Ana "` en una lista vacía y busca `"ANA"`. Debes recuperar a Ana. Después intenta registrar a `"ana"` y comprueba que la lista sigue teniendo una sola persona.

## 4. Guarda los datos en JSON

Crea `almacenamiento.py`. El archivo que queremos guardar contiene una lista, con un objeto por estudiante. Este es un ejemplo del contenido que debes poder recuperar.

```json
[
  {
    "nombre": "Ana",
    "carrera": "Sistemas",
    "notas": [12, 16]
  }
]
```

**Ejercicio.** Escribe `guardar_estudiantes(ruta, estudiantes)`. Convierte cada estudiante a un diccionario con `asdict()` y la lista completa a texto con `json.dumps()`. Usa `ensure_ascii=False` y UTF-8 para conservar los acentos. Prueba a guardar una lista con Ana y mira el archivo en el editor.

<details>
<summary>Ver solución de guardado</summary>

```python
import json
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

from estudiantes import Estudiante, registrar_estudiante


def guardar_estudiantes(ruta: Path, estudiantes: list[Estudiante]) -> None:
    registros = [asdict(estudiante) for estudiante in estudiantes]
    texto = json.dumps(registros, ensure_ascii=False, indent=2) + "\n"

    with TemporaryDirectory(dir=ruta.parent) as carpeta:
        temporal = Path(carpeta) / ruta.name
        temporal.write_text(texto, encoding="utf-8")
        temporal.replace(ruta)
```

Piensa en el guardado como en escribir un borrador. Primero se escribe el archivo completo en una carpeta temporal y después se cambia por el definitivo. Si la escritura del borrador falla, el archivo anterior queda disponible.

</details>

## 5. Recupera los datos y distingue los errores

**Ejercicio.** Añade `cargar_estudiantes(ruta)` en el mismo archivo. Si Python informa `FileNotFoundError`, empieza con `[]`. Si ya existe un archivo, lee su texto con `read_text()` y pásalo a `json.loads()`. Comprueba que obtuviste una lista de registros y reutiliza las reglas de notas y de registro de los pasos 2 y 3.

<details>
<summary>Ver solución de lectura y validación</summary>

```python
def cargar_estudiantes(ruta: Path) -> list[Estudiante]:
    try:
        texto = ruta.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []

    registros = json.loads(texto)
    if not isinstance(registros, list):
        raise ValueError("El archivo debe contener una lista de estudiantes.")

    estudiantes = []
    for numero, registro in enumerate(registros, start=1):
        if not isinstance(registro, dict):
            raise ValueError(f"Registro {numero}: se esperaba un objeto con nombre, carrera y notas.")
        nombre = registro.get("nombre")
        carrera = registro.get("carrera")
        notas = registro.get("notas")
        if not isinstance(nombre, str) or not isinstance(carrera, str) or not isinstance(notas, list):
            raise ValueError(f"Registro {numero}: el nombre y la carrera deben ser texto, y las notas una lista.")

        try:
            estudiante = registrar_estudiante(estudiantes, nombre, carrera)
            for nota in notas:
                estudiante.agregar_nota(nota)
        except ValueError as error:
            raise ValueError(f"Registro {numero}: {error}") from error

    return estudiantes
```

</details>

Crea un archivo de prueba llamado `prueba_archivo.py` con este código. Ejecútalo en tu carpeta de práctica. Guarda únicamente cuando la lista está vacía, así podrás comprobar que la segunda ejecución recupera a Ana del archivo existente.

```python
from pathlib import Path

from almacenamiento import cargar_estudiantes, guardar_estudiantes
from estudiantes import registrar_estudiante

ruta = Path("estudiantes_practica.json")
estudiantes = cargar_estudiantes(ruta)
print(f"Estudiantes cargados: {len(estudiantes)}")

if len(estudiantes) == 0:
    ana = registrar_estudiante(estudiantes, "Ana", "Sistemas")
    ana.agregar_nota(12)
    ana.agregar_nota(16)
    guardar_estudiantes(ruta, estudiantes)

print(estudiantes[0].promedio())
```

La primera vez debes ver `Estudiantes cargados: 0` y `14.0`. La segunda vez, `Estudiantes cargados: 1` y el mismo promedio. Para probar qué pasa con un JSON dañado, haz una copia de tu archivo de práctica y deja solo un corchete `[` en el original. Ejecuta el lector otra vez y comprueba que el corchete sigue ahí después del error. Restaura la copia antes de continuar.

## 6. Conecta las opciones del menú

Ahora trabaja en `app.py`. Empieza con esta versión que solo carga los datos. Si ocurre un error de lectura o formato, informa qué archivo necesita atención y termina la ejecución. Así el usuario puede revisar sus datos antes de seguir.

```python
import sys
from pathlib import Path

from almacenamiento import cargar_estudiantes


def main():
    ruta = Path("estudiantes_practica.json")
    try:
        estudiantes = cargar_estudiantes(ruta)
    except (OSError, ValueError) as error:
        print(f"No se pudo cargar {ruta}: {error}", file=sys.stderr)
        return 1

    print(f"Estudiantes cargados: {len(estudiantes)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

El bloque final hace que el programa arranque cuando ejecutas `app.py`. Si otro archivo importa una función del menú, puede usarla sin abrir la consola interactiva.

**Ejercicio.** Sustituye la línea que muestra la cantidad por una llamada a `ejecutar_menu(estudiantes, ruta)`. Construye el menú con `while` e incorpora una opción a la vez. Para cambiar los datos importa `guardar_estudiantes` y las funciones de `estudiantes.py` que ya escribiste.

| Opción | Qué debe hacer tu código | Cómo comprobarlo |
| --- | --- | --- |
| `0` · Salir | Rompe el bucle. | Aparece `Hasta luego.` |
| `1` · Registrar | Pide nombre y carrera. Registra y guarda si la entrada es válida. | Cierra y vuelve a abrir. Ana sigue registrada. |
| `2` · Agregar nota | Busca el estudiante. Intenta convertir el texto con `int()`, añadir la nota y guardar. | Prueba `hola`, `21` y `0`. Solo se guarda el cero. |
| `3` · Consultar | Busca el registro, muestra las notas y pide el promedio al estudiante. | Ana con 12 y 16 muestra `14.00`. Luis sin notas aparece como pendiente. |

Si falla el guardado, muestra el error y termina la sesión. Así quien vuelve a abrir el programa parte de la última copia guardada. La solución completa incluye las cuatro opciones y los mensajes de error. [Consultar el menú de referencia](app.py)

## 7. Escribe tu primera prueba automatizada

Crea `tests/test_gestor.py`. Una prueba en `unittest` prepara datos, llama a una función y comprueba el resultado. Esta verifica el promedio sin usar el menú ni tocar el archivo JSON.

```python
import unittest

from estudiantes import Estudiante


class PruebasDeEstudiante(unittest.TestCase):
    def test_promedio_de_dos_notas(self):
        ana = Estudiante("Ana", "Sistemas")
        ana.agregar_nota(12)
        ana.agregar_nota(16)
        self.assertEqual(ana.promedio(), 14.0)
```

| Sistema | Comando desde la carpeta del proyecto |
| --- | --- |
| Windows, en PowerShell | `py -3 -m unittest discover -s tests -v` |
| macOS o Linux | `python3 -m unittest discover -s tests -v` |

Primero comprueba que salga `OK`. Cambia lo esperado a `15.0`, mira el fallo y vuelve a poner `14.0`. Después escribe otras dos pruebas.

1. Guarda a Ana en una carpeta creada con `TemporaryDirectory()`, léela de nuevo y compara su lista de notas. Así la prueba usa datos propios.
2. Escribe `[` en otro archivo de prueba, usa `assertRaises()` para comprobar `json.JSONDecodeError` y verifica que el texto siga igual.

La suite de referencia incluye esos casos y una prueba que simula un fallo al reemplazar el archivo para comprobar que se conserva la última copia. [Pruebas de referencia](tests/test_gestor.py)

## Comprueba el proyecto completo

- Registra a Ana, agrega las notas 12 y 16, sal y reinicia. Busca a `ANA` y confirma que siguen apareciendo ambas notas y `14.00`.
- Registra a Luis y consúltalo antes de agregar notas. Debe aparecer como pendiente. Agrega `0` y verifica que el promedio ahora diga `0.00`.
- Intenta registrar a `ana` por segunda vez y guardar una nota inválida. Comprueba que la lista y el archivo conserven los datos que ya tenían.
- Prueba el arranque con una carpeta vacía y con un JSON mal formado. El primer caso comienza con cero estudiantes. En el segundo, el programa indica el problema y conserva el archivo.

Para ejecutar la solución publicada, abre una terminal en `proyectos/gestor-estudiantes` y ejecuta `py -3 .\app.py` en PowerShell o `python3 app.py` en macOS y Linux. Usa nombres ficticios. Tu archivo `estudiantes_practica.json` queda en la carpeta desde la que ejecutas el programa. En el repositorio, Git ignora ese archivo de práctica.

**Reto.** Agrega una opción que liste todos los estudiantes y muestre cuántas notas tiene cada uno. Comprueba el caso de una lista vacía. Luego puedes seguir con la lectura de archivos CSV fila por fila. [Práctica avanzada](../../docs/practicas/03-leer-notas-csv.md)
