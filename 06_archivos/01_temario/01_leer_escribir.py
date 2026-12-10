# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 06: Archivos
#  Tema 01: Leer y escribir archivos
# ══════════════════════════════════════════════════════════════
#  ▶ Ejecútalo desde su carpeta: este archivo crea archivos de
#    práctica en la carpeta actual de la terminal.
#    cd 06_archivos/01_temario
#    python3 01_leer_escribir.py      (Windows: py -3 01_leer_escribir.py)
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  ¿Por qué trabajar con archivos?
# ─────────────────────────────────────────
# Los datos en variables desaparecen al cerrar el programa.
# Los archivos permiten guardar y recuperar información
# de forma permanente.


# ─────────────────────────────────────────
#  open() — abrir un archivo
# ─────────────────────────────────────────
# Sintaxis: open(ruta, modo)
#
# Modos:
#   "r"  → leer (por defecto) — error si no existe
#   "w"  → escribir — crea si no existe, sobreescribe si existe
#   "a"  → agregar al final — crea si no existe
#   "x"  → crear — error si ya existe
#   "r+" → leer y escribir


# ─────────────────────────────────────────
#  Escribir un archivo
# ─────────────────────────────────────────
# Siempre cierra el archivo con close() o usa with.

archivo = open("notas.txt", "w", encoding="utf-8")
archivo.write("Primera línea\n")
archivo.write("Segunda línea\n")
archivo.write("Tercera línea\n")
archivo.close()


# ─────────────────────────────────────────
#  with — la forma recomendada
# ─────────────────────────────────────────
# Cierra el archivo automáticamente al salir del bloque.

with open("notas.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Primera línea\n")
    archivo.write("Segunda línea\n")
    archivo.write("Tercera línea\n")

# Al salir del with, el archivo ya está cerrado.


# ─────────────────────────────────────────
#  Leer un archivo
# ─────────────────────────────────────────
# read()      → lee todo el contenido como string
# readline()  → lee una sola línea
# readlines() → lee todas las líneas como lista

with open("notas.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()
    print(contenido)

# Leer línea por línea (eficiente para archivos grandes)
with open("notas.txt", "r", encoding="utf-8") as archivo:
    for linea in archivo:
        print(linea.rstrip("\n"))   # quita solo el salto de línea final

# readlines() → lista de líneas
with open("notas.txt", "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines()
    print(lineas)   # ['Primera línea\n', 'Segunda línea\n', ...]


# ─────────────────────────────────────────
#  Agregar contenido sin sobreescribir
# ─────────────────────────────────────────
with open("notas.txt", "a", encoding="utf-8") as archivo:
    archivo.write("Cuarta línea\n")


# ─────────────────────────────────────────
#  writelines() — escribir lista de líneas
# ─────────────────────────────────────────
lineas = ["manzana\n", "pera\n", "uva\n"]

with open("frutas.txt", "w", encoding="utf-8") as archivo:
    archivo.writelines(lineas)


# ─────────────────────────────────────────
#  Manejo de errores al abrir archivos
# ─────────────────────────────────────────
try:
    with open("no_existe.txt", "r", encoding="utf-8") as archivo:
        print(archivo.read())
except FileNotFoundError:
    print("El archivo no existe.")


# ─────────────────────────────────────────
#  encoding — caracteres especiales
# ─────────────────────────────────────────
# Siempre especifica encoding="utf-8" para evitar problemas
# con tildes, ñ y otros caracteres especiales. Por eso todos los
# ejemplos de este archivo lo usan: sin él, Windows puede usar otra
# codificación y las tildes se rompen al abrir el archivo en otro equipo.

with open("español.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Ñoño con tíldes y todo\n")

with open("español.txt", "r", encoding="utf-8") as archivo:
    print(archivo.read())


# ─────────────────────────────────────────
#  pathlib — rutas modernas
# ─────────────────────────────────────────
# Path representa una ruta y funciona igual en Windows, macOS y Linux.
# Para archivos pequeños, read_text() y write_text() evitan el open().

from pathlib import Path

ruta = Path("frutas.txt")
print(ruta.exists())                     # True
print(ruta.suffix)                       # .txt
texto = ruta.read_text(encoding="utf-8")
print(texto.splitlines())                # ['manzana', 'pera', 'uva']

carpeta = Path("datos_practica")
carpeta.mkdir(exist_ok=True)             # no falla si ya existe
destino = carpeta / "copia.txt"          # / une rutas
destino.write_text(texto, encoding="utf-8")
print(destino)                           # datos_practica/copia.txt (en Windows: datos_practica\copia.txt)


# ─────────────────────────────────────────
#  Rutas relativas al propio script — __file__
# ─────────────────────────────────────────
# "datos.csv" se busca en la carpeta ACTUAL de la terminal, que puede
# no ser la del script. __file__ es la ruta del archivo .py que se ejecuta;
# con .parent obtienes su carpeta, y desde ahí la ruta ya no depende
# de dónde abriste la terminal.

carpeta_del_script = Path(__file__).resolve().parent
csv_del_curso = carpeta_del_script.parent / "datos" / "estudiantes.csv"
print(csv_del_curso.exists())            # True, ejecutes desde donde ejecutes


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   open(ruta, "r")          → leer
#   open(ruta, "w")          → escribir (sobreescribe)
#   open(ruta, "a")          → agregar al final
#   with open(...) as f:     → forma recomendada
#   f.read()                 → todo el contenido
#   f.readline()             → una línea
#   f.readlines()            → lista de líneas
#   f.write(texto)           → escribir texto
#   f.writelines(lista)      → escribir lista
#   encoding="utf-8"         → siempre usarlo
#   Path("ruta")             → rutas con pathlib
#   ruta.read_text()         → leer un archivo pequeño
#   ruta.write_text(texto)   → escribir un archivo pequeño
#   Path(__file__).parent    → carpeta del script
