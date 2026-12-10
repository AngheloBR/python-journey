# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 08: Módulos
#  Tema 01: Import, pip y entornos virtuales
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  ¿Qué es un módulo?
# ─────────────────────────────────────────
# Un módulo es un archivo .py con funciones, clases y variables
# que puedes reutilizar en otros archivos.
# Python tiene módulos integrados (stdlib) y externos (pip).


# ─────────────────────────────────────────
#  import — importar módulos
# ─────────────────────────────────────────
import math

print(math.pi)           # 3.141592653589793
print(math.sqrt(16))     # 4.0
print(math.floor(3.9))   # 3
print(math.ceil(3.1))    # 4
print(math.pow(2, 8))    # 256.0


# ─────────────────────────────────────────
#  from ... import — importar específico
# ─────────────────────────────────────────
from math import sqrt, pi

print(sqrt(25))   # 5.0  (sin math.)
print(pi)         # 3.14...


# ─────────────────────────────────────────
#  import ... as — alias
# ─────────────────────────────────────────
import math as m

print(m.sqrt(9))   # 3.0

from math import factorial as fact
print(fact(5))     # 120


# ─────────────────────────────────────────
#  Módulos útiles de la stdlib
# ─────────────────────────────────────────

# random — números aleatorios
import random

print(random.randint(1, 10))        # entero aleatorio entre 1 y 10
print(random.random())              # float desde 0.0 hasta antes de 1.0
print(random.choice(["a", "b", "c"]))  # elemento aleatorio
lista = [1, 2, 3, 4, 5]
random.shuffle(lista)
print(lista)                        # lista mezclada

# datetime — fechas y horas
from datetime import datetime, date

ahora = datetime.now()
print(ahora)                              # p. ej. 2024-01-15 14:30:00.123456
print(ahora.strftime("%d/%m/%Y %H:%M"))  # p. ej. 15/01/2024 14:30
hoy = date.today()
print(hoy)                               # p. ej. 2024-01-15

# os — sistema operativo
import os

print(os.getcwd())           # directorio actual
print(os.listdir("."))       # archivos en el directorio
print(os.path.exists("README.md"))  # True/False

# sys — información del sistema
import sys

print(sys.version)           # versión de Python
print(sys.platform)          # linux / win32 / darwin

# time — tiempo
import time

print(time.time())           # segundos desde 1970
time.sleep(1)                # pausa 1 segundo
print("Pasó 1 segundo.")


# ─────────────────────────────────────────
#  Crear tu propio módulo
# ─────────────────────────────────────────
# Simplemente crea un archivo .py con funciones.
#
# archivo: utilidades.py
# ──────────────────────
# def saludar(nombre):
#     return f"Hola, {nombre}!"
#
# def sumar(a, b):
#     return a + b
# ──────────────────────
#
# En otro archivo:
# import utilidades
#
# ⚠️ No llames a tu archivo como un módulo de Python (math.py,
#    random.py, json.py...): Python importaría el tuyo en su lugar.
# print(utilidades.saludar("Ana"))
# print(utilidades.sumar(3, 5))


# ─────────────────────────────────────────
#  pip — instalar paquetes externos
# ─────────────────────────────────────────
# pip es el gestor de paquetes de Python.
# Se ejecuta desde la terminal, no desde Python.
#
# Comandos principales:
# Usa "python -m pip" (o "py -m pip" en Windows): así instalas en el
# mismo Python que vas a ejecutar, no en otro que esté en el PATH.
#
#   python -m pip install requests        → instalar
#   python -m pip uninstall requests      → desinstalar
#   python -m pip list                    → listar instalados
#   python -m pip show requests           → info de un paquete
#   python -m pip freeze > requirements.txt → exportar dependencias
#   python -m pip install -r requirements.txt → instalar desde archivo
#
# Instala paquetes dentro de un entorno virtual (abajo), no en el
# Python del sistema.


# ─────────────────────────────────────────
#  Entornos virtuales
# ─────────────────────────────────────────
# Un entorno virtual aísla las dependencias de cada proyecto.
# Así evitas conflictos entre versiones de paquetes.
#
# Crear y activar:
#   python3 -m venv .venv            → crear entorno (macOS/Linux)
#   py -3 -m venv .venv              → crear entorno (Windows)
#   source .venv/bin/activate        → activar (macOS/Linux)
#   .venv\Scripts\Activate.ps1       → activar (Windows PowerShell)
#     Si PowerShell dice que la ejecución de scripts está deshabilitada:
#     Set-ExecutionPolicy -Scope CurrentUser RemoteSigned   (una sola vez)
#   deactivate                       → desactivar
#
# El nombre .venv es la convención más usada; ya está en .gitignore
# para que el entorno no se suba al repositorio.
#
# Una vez activado, pip instala solo en ese entorno.


# ─────────────────────────────────────────
#  __name__ == "__main__"
# ─────────────────────────────────────────
# Permite que un archivo funcione como módulo Y como script.
# El código dentro del if solo se ejecuta cuando corres
# el archivo directamente, no cuando lo importas.

def main():
    print("Ejecutando como script principal.")

if __name__ == "__main__":
    main()


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   import modulo              → importar módulo completo
#   from modulo import func    → importar específico
#   import modulo as alias     → con alias
#   math, random, datetime, os, sys, time → stdlib útiles
#   python -m pip install paquete → instalar externo
#   python -m venv .venv       → crear entorno virtual
#   if __name__ == "__main__": → solo al ejecutar directo
