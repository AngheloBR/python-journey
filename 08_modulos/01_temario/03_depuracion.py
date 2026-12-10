# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 08: Módulos
#  Tema 03: Depuración y entorno de trabajo
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  1. ¿Qué Python estoy usando?
# ─────────────────────────────────────────
# Muchos "no funciona" vienen de usar un Python distinto al que
# crees (por ejemplo, fuera del entorno virtual). Compruébalo:

import sys

print(sys.executable)   # ruta del intérprete que ejecuta este archivo
print(sys.prefix)       # carpeta del entorno (termina en .venv si está activo)
print(sys.prefix != sys.base_prefix)   # True si estás dentro de un entorno virtual

# Desde la terminal también puedes usar:
#   python3 -c "import sys; print(sys.executable)"
#   py -3 -c "import sys; print(sys.executable)"     (Windows)


# ─────────────────────────────────────────
#  2. Leer un traceback (de abajo hacia arriba)
# ─────────────────────────────────────────
# Cuando algo falla, Python muestra un "traceback":
#
#   Traceback (most recent call last):
#     File "app.py", line 12, in <module>
#       promedio = calcular(notas)
#     File "app.py", line 4, in calcular
#       return total / len(notas)
#   ZeroDivisionError: division by zero
#
# - La ÚLTIMA línea dice qué pasó (tipo de error y mensaje).
# - Justo encima está la línea exacta que falló (line 4).
# - Más arriba, quién llamó a esa función (line 12).


# ─────────────────────────────────────────
#  3. print() con f"{x=}" — depuración rápida
# ─────────────────────────────────────────
def calcular(notas):
    total = sum(notas)
    print(f"{notas=} {total=}")   # notas=[12, 16] total=28
    return total / len(notas)

calcular([12, 16])

# Funciona, pero acuérdate de borrar esos print al terminar.


# ─────────────────────────────────────────
#  4. breakpoint() — detener el programa y mirar
# ─────────────────────────────────────────
# breakpoint() pausa el programa en esa línea y abre el depurador
# pdb en la terminal. Ahí puedes escribir:
#
#   p variable   → imprimir el valor de una variable
#   n            → ejecutar la siguiente línea (next)
#   s            → entrar dentro de la función llamada (step)
#   c            → continuar hasta el siguiente breakpoint
#   l            → ver el código alrededor
#   q            → salir
#
# Descomenta la línea y ejecuta el archivo para probarlo:

def precio_final(precio, descuento):
    # breakpoint()
    return precio - precio * descuento / 100

print(precio_final(100, 15))   # 85.0


# ─────────────────────────────────────────
#  5. Depurar en VS Code
# ─────────────────────────────────────────
# 1. Haz clic a la izquierda del número de línea: aparece un punto rojo.
# 2. Pulsa F5 y elige "Python File" (o "Python Debugger").
# 3. El programa se detiene en el punto rojo. En el panel izquierdo
#    ves las variables; con F10 avanzas línea a línea y con F11
#    entras en una función.
# 4. Comprueba abajo a la derecha qué intérprete usa VS Code
#    (Python: Select Interpreter) — debe ser el de tu .venv.


# ─────────────────────────────────────────
#  6. Un método para cualquier error
# ─────────────────────────────────────────
# 1. Reprodúcelo: ¿con qué datos falla siempre?
# 2. Lee el traceback de abajo hacia arriba.
# 3. Formula una hipótesis ("len(notas) vale 0").
# 4. Compruébala con print o breakpoint().
# 5. Corrige y escribe una prueba que habría detectado el error
#    (tema 02), así no vuelve.


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   sys.executable        → qué intérprete se está usando
#   traceback             → leer de abajo hacia arriba
#   print(f"{x=}")        → ver nombre y valor rápidamente
#   breakpoint()          → pausar y abrir pdb (p, n, s, c, l, q)
#   VS Code: punto rojo + F5 → depurador visual
