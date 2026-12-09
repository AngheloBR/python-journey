# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 09: Avanzado
#  Tema 04: Gestores de contexto (with)
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  ¿Qué es un gestor de contexto?
# ─────────────────────────────────────────
# Ya usaste uno: with open(...) as f.
# Un gestor de contexto prepara algo al ENTRAR al bloque with
# y lo limpia al SALIR, incluso si ocurre una excepción.
#
# Analogía:
#   Entras a un laboratorio → te dan la bata (preparar).
#   Sales, pase lo que pase → devuelves la bata (limpiar).
#
# Es la forma segura de manejar recursos: archivos, conexiones
# a bases de datos, bloqueos, cambios temporales de configuración.


# ─────────────────────────────────────────
#  Lo que with hace por ti
# ─────────────────────────────────────────
# Este bloque:
#
#   with open("datos.txt", encoding="utf-8") as f:
#       texto = f.read()
#
# equivale aproximadamente a:
#
#   f = open("datos.txt", encoding="utf-8")
#   try:
#       texto = f.read()
#   finally:
#       f.close()


# ─────────────────────────────────────────
#  Crear tu propio gestor con una clase
# ─────────────────────────────────────────
# Necesitas dos métodos:
#   __enter__  → se ejecuta al entrar; lo que devuelve va al "as"
#   __exit__   → se ejecuta al salir; recibe la excepción (si hubo)

import time


class Cronometro:
    def __enter__(self):
        self.inicio = time.perf_counter()
        return self

    def __exit__(self, tipo_error, error, traza):
        self.duracion = time.perf_counter() - self.inicio
        print(f"Duración: {self.duracion:.4f}s")
        return False   # False → si hubo una excepción, se propaga


with Cronometro() as c:
    total = sum(range(1_000_000))

print(total)                  # 499999500000
print(c.duracion > 0)         # True


# ─────────────────────────────────────────
#  La forma corta — @contextmanager
# ─────────────────────────────────────────
# contextlib.contextmanager convierte un generador en gestor:
#   - el código antes de yield es el __enter__
#   - lo que entregas con yield va al "as"
#   - el código después de yield (en finally) es el __exit__

from contextlib import contextmanager


@contextmanager
def seccion(titulo):
    print(f"── {titulo} ──")
    try:
        yield
    finally:
        print(f"── fin de {titulo} ──")


with seccion("Reporte"):
    print("Contenido del reporte")
# ── Reporte ──
# Contenido del reporte
# ── fin de Reporte ──


# El finally garantiza la limpieza aunque haya un error:
try:
    with seccion("Con error"):
        raise ValueError("algo falló")
except ValueError as e:
    print(f"Capturado: {e}")
# ── Con error ──
# ── fin de Con error ──
# Capturado: algo falló


# ─────────────────────────────────────────
#  Gestores útiles de la biblioteca estándar
# ─────────────────────────────────────────

# contextlib.suppress — ignorar a propósito UNA excepción concreta
from contextlib import suppress
from pathlib import Path

with suppress(FileNotFoundError):
    Path("archivo_que_no_existe.tmp").unlink()   # borrar si existe
print("Sigue el programa.")

# tempfile.TemporaryDirectory — carpeta temporal que se borra sola
# (la usan las pruebas de los proyectos del curso)
from tempfile import TemporaryDirectory

with TemporaryDirectory() as carpeta:
    ruta = Path(carpeta) / "prueba.txt"
    ruta.write_text("hola", encoding="utf-8")
    print(ruta.read_text(encoding="utf-8"))   # hola
print(ruta.exists())                          # False → ya se borró

# Varios gestores en un mismo with
with TemporaryDirectory() as carpeta:
    origen = Path(carpeta) / "origen.txt"
    origen.write_text("línea 1\nlínea 2\n", encoding="utf-8")
    destino = Path(carpeta) / "destino.txt"
    with (
        open(origen, encoding="utf-8") as entrada,
        open(destino, "w", encoding="utf-8") as salida,
    ):
        for linea in entrada:
            salida.write(linea.upper())
    print(destino.read_text(encoding="utf-8").splitlines())   # ['LÍNEA 1', 'LÍNEA 2']


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   with gestor as x:            → preparar y limpiar siempre
#   __enter__ / __exit__         → gestor con una clase
#   @contextmanager + yield      → gestor con un generador
#   try/finally alrededor de yield → limpieza garantizada
#   suppress(Error)              → ignorar una excepción concreta
#   TemporaryDirectory()         → carpeta temporal autolimpiable
