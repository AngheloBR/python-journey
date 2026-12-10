# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 02: Control de flujo
#  Soluciones 05: Validar entradas
# ══════════════════════════════════════════════════════════════
#
#  ⚠️  Intenta resolver los ejercicios por tu cuenta primero.
#  Solo revisa esto si ya lo intentaste y no pudiste.
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
texto = input("¿Cuántos años tienes? ").strip()
try:
    edad = int(texto)
    print(f"Tienes {edad} años.")
except ValueError:
    print("Edad no válida.")


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
def pedir_entero_positivo():
    while True:
        texto = input("Número entero positivo: ").strip()
        try:
            numero = int(texto)
        except ValueError:
            print("Eso no es un número entero.")
            continue
        if numero > 0:
            return numero
        print("Debe ser mayor que 0.")

print(f"Recibido: {pedir_entero_positivo()}")


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
while True:
    texto = input("Precio: ").strip().replace(",", ".")
    try:
        precio = float(texto)
        break
    except ValueError:
        print("Escribe un número, por ejemplo 12.5 o 12,5.")

print(f"Precio: S/ {precio:.2f}")
