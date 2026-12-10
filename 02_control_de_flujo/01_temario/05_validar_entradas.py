# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 02: Control de flujo
#  Tema 05: Validar lo que escribe el usuario (try / except)
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  El problema
# ─────────────────────────────────────────
# int(input(...)) se cae si la persona escribe "hola" o "2.5":
#
#   ValueError: invalid literal for int() with base 10: 'hola'
#
# Un programa real no debe cerrarse por un error de tecleo.
# Aquí verás la forma mínima de evitarlo. En el módulo 07
# estudiarás las excepciones a fondo.


# ─────────────────────────────────────────
#  try / except — intentar y, si falla, hacer otra cosa
# ─────────────────────────────────────────
# Python ejecuta el bloque try. Si ocurre un ValueError,
# salta al bloque except en lugar de cerrar el programa.

texto = "hola"

try:
    numero = int(texto)
    print(f"Escribiste el número {numero}.")
except ValueError:
    print(f"'{texto}' no es un número entero.")   # 'hola' no es un número entero.

texto = "42"

try:
    numero = int(texto)
    print(f"Escribiste el número {numero}.")      # Escribiste el número 42.
except ValueError:
    print(f"'{texto}' no es un número entero.")


# ─────────────────────────────────────────
#  Receta: pedir un dato hasta que sea válido
# ─────────────────────────────────────────
# Combina while True con try/except:
#   1. Pide el texto.
#   2. Intenta convertirlo. Si falla → avisa y "continue" (vuelve a preguntar).
#   3. Comprueba el rango. Si está bien → "break" (sale del bucle).

def pedir_nota():
    while True:
        texto = input("Nota (0 a 20): ").strip()
        try:
            nota = int(texto)
        except ValueError:
            print("Escribe un número entero, por ejemplo 15.")
            continue
        if 0 <= nota <= 20:
            return nota          # return también sale del bucle
        print("La nota debe estar entre 0 y 20.")

# Descomenta para probar: escribe "hola", luego "25", luego "18".
# nota = pedir_nota()
# print(f"Nota guardada: {nota}")


# ─────────────────────────────────────────
#  ¿Y los decimales?
# ─────────────────────────────────────────
# float() acepta "2.5" pero NO "2,5" (con coma).
# Si quieres aceptar la coma, reemplázala antes de convertir:

texto = "2,5"
precio = float(texto.replace(",", "."))
print(precio)   # 2.5


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   try:                 → intenta esto
#   except ValueError:   → si la conversión falla, haz esto otro
#   while True + continue/break → repetir hasta tener un dato válido
#   texto.replace(",", ".")      → aceptar decimales con coma
