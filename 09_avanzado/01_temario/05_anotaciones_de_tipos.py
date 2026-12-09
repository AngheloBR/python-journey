# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 09: Avanzado
#  Tema 05: Anotaciones de tipos (type hints)
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  ¿Qué son las anotaciones de tipos?
# ─────────────────────────────────────────
# Son pistas que indican qué tipo espera y devuelve una función.
# Python NO las comprueba al ejecutar: sirven para documentar,
# para que el editor te avise de errores y para herramientas
# como mypy o pyright, que revisan el código sin ejecutarlo.

def saludar(nombre: str) -> str:
    return f"Hola, {nombre}"

print(saludar("Ana"))   # Hola, Ana

# Python no lo impide en tiempo de ejecución:
print(saludar(42))      # Hola, 42  ← funciona, pero mypy lo marcaría


# ─────────────────────────────────────────
#  Tipos básicos y colecciones
# ─────────────────────────────────────────
# Desde Python 3.9 puedes usar list, dict, tuple y set directamente.

edad: int = 20
precio: float = 9.5
activo: bool = True

notas: list[int] = [12, 16]
por_curso: dict[str, list[int]] = {"matemática": [12, 16]}
punto: tuple[int, int] = (3, 4)
etiquetas: set[str] = {"python", "básico"}

def promedio(valores: list[int]) -> float:
    return sum(valores) / len(valores)

print(promedio(notas))   # 14.0


# ─────────────────────────────────────────
#  Valores que pueden faltar — X | None
# ─────────────────────────────────────────
# Desde Python 3.10, | significa "o". X | None indica
# que la función puede devolver X o None.

def buscar(nombres: list[str], buscado: str) -> int | None:
    for indice, nombre in enumerate(nombres):
        if nombre == buscado:
            return indice
    return None

posicion = buscar(["Ana", "Luis"], "Luis")
if posicion is not None:          # el editor sabe que aquí ya es int
    print(f"Está en la posición {posicion}")   # Está en la posición 1


# ─────────────────────────────────────────
#  Funciones como parámetro — Callable
# ─────────────────────────────────────────
from collections.abc import Callable, Iterable, Iterator

def aplicar(funcion: Callable[[int], int], valores: list[int]) -> list[int]:
    return [funcion(v) for v in valores]

print(aplicar(lambda x: x * 2, [1, 2, 3]))   # [2, 4, 6]


# ─────────────────────────────────────────
#  Iterable e Iterator — aceptar "cualquier cosa recorrible"
# ─────────────────────────────────────────
# Si tu función solo recorre los datos, pide Iterable:
# así acepta listas, tuplas, sets, generadores...

def total(valores: Iterable[int]) -> int:
    return sum(valores)

print(total([1, 2, 3]))            # 6
print(total(x for x in range(4)))  # 6

def contar_hasta(n: int) -> Iterator[int]:   # un generador es un Iterator
    yield from range(1, n + 1)

print(list(contar_hasta(3)))       # [1, 2, 3]


# ─────────────────────────────────────────
#  Tipos en clases y dataclasses
# ─────────────────────────────────────────
from dataclasses import dataclass, field

@dataclass
class Estudiante:
    nombre: str
    notas: list[int] = field(default_factory=list)

    def promedio(self) -> float | None:
        if not self.notas:
            return None
        return sum(self.notas) / len(self.notas)

ana = Estudiante("Ana", [12, 16])
print(ana.promedio())   # 14.0


# ─────────────────────────────────────────
#  Consultar las anotaciones
# ─────────────────────────────────────────
print(promedio.__annotations__)
# {'valores': list[int], 'return': <class 'float'>}


# ─────────────────────────────────────────
#  Revisar los tipos con mypy (opcional)
# ─────────────────────────────────────────
# mypy es una herramienta externa. Instálala SOLO dentro de un
# entorno virtual del proyecto (módulo 08), no en el sistema:
#
#   python -m pip install mypy
#   python -m mypy mi_archivo.py
#
# Si llamas saludar(42), mypy responde algo como:
#   error: Argument 1 to "saludar" has incompatible type "int"; expected "str"


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   def f(x: int) -> str:        → parámetro y retorno anotados
#   list[int], dict[str, int]    → colecciones con su contenido
#   int | None                   → puede faltar el valor (3.10+)
#   Callable[[int], int]         → una función como parámetro
#   Iterable[int]                → cualquier cosa recorrible
#   Iterator[int]                → lo que devuelve un generador
#   Python no las valida al ejecutar; mypy/pyright sí las revisan
