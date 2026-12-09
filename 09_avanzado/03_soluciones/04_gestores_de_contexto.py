# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 09: Avanzado
#  Soluciones 04: Gestores de contexto
# ══════════════════════════════════════════════════════════════
#
#  ⚠️  Intenta resolver los ejercicios por tu cuenta primero.
#  Solo revisa esto si ya lo intentaste y no pudiste.
# ══════════════════════════════════════════════════════════════

import os
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
class Registro:
    def __init__(self, nombre):
        self.nombre = nombre

    def __enter__(self):
        print(f"Inicio: {self.nombre}")
        return self

    def __exit__(self, tipo_error, error, traza):
        if error is not None:
            print(f"Hubo un error: {error}")
        print(f"Fin: {self.nombre}")
        return False   # la excepción continúa


with Registro("tarea simple"):
    print("Trabajando...")
# Inicio: tarea simple
# Trabajando...
# Fin: tarea simple

try:
    with Registro("tarea con fallo"):
        raise RuntimeError("se cortó la conexión")
except RuntimeError:
    print("El programa sigue.")
# Inicio: tarea con fallo
# Hubo un error: se cortó la conexión
# Fin: tarea con fallo
# El programa sigue.


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
@contextmanager
def cambiar_directorio(ruta):
    original = os.getcwd()
    os.chdir(ruta)
    try:
        yield
    finally:
        os.chdir(original)


inicial = os.getcwd()
with TemporaryDirectory() as carpeta:
    with cambiar_directorio(carpeta):
        Path("aqui.txt").write_text("dentro de la carpeta temporal", encoding="utf-8")
        print(Path("aqui.txt").exists())   # True
print(os.getcwd() == inicial)              # True


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
with TemporaryDirectory() as carpeta:
    numeros = Path(carpeta) / "numeros.txt"
    dobles = Path(carpeta) / "dobles.txt"
    numeros.write_text("".join(f"{n}\n" for n in range(1, 6)), encoding="utf-8")

    with (
        open(numeros, encoding="utf-8") as entrada,
        open(dobles, "w", encoding="utf-8") as salida,
    ):
        for linea in entrada:
            salida.write(f"{int(linea) * 2}\n")

    print(dobles.read_text(encoding="utf-8").split())   # ['2', '4', '6', '8', '10']
