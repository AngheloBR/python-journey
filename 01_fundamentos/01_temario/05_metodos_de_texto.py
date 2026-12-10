# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 01: Fundamentos
#  Tema 05: Trabajar con texto (índices y métodos de str)
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  Cada letra tiene una posición
# ─────────────────────────────────────────
# Un texto (str) es una secuencia de caracteres.
# Las posiciones (índices) empiezan en 0.
# Los índices negativos cuentan desde el final.
#
#    P   y   t   h   o   n
#    0   1   2   3   4   5
#   -6  -5  -4  -3  -2  -1

palabra = "Python"

print(palabra[0])    # P   → primera letra
print(palabra[1])    # y
print(palabra[-1])   # n   → última letra
print(len(palabra))  # 6

# palabra[10]   # ❌ IndexError: el índice no existe


# ─────────────────────────────────────────
#  Rebanadas (slicing) — un trozo del texto
# ─────────────────────────────────────────
# texto[inicio:fin] → desde inicio hasta ANTES de fin

print(palabra[0:3])   # Pyt
print(palabra[:2])    # Py    → desde el principio
print(palabra[2:])    # thon  → hasta el final
print(palabra[1:-1])  # ytho  → sin la primera ni la última
print(palabra[::-1])  # nohtyP → al revés

# Los textos NO se pueden modificar letra por letra:
# palabra[0] = "J"    # ❌ TypeError
# Se crea uno nuevo:
nueva = "J" + palabra[1:]
print(nueva)          # Jython


# ─────────────────────────────────────────
#  Métodos de texto
# ─────────────────────────────────────────
# Un método es una función que se llama con un punto: texto.metodo()
# Ninguno cambia el texto original: devuelven uno nuevo.

nombre = "  Ana María  "

print(nombre.strip())          # Ana María   → quita espacios de los extremos
print(nombre.strip().upper())  # ANA MARÍA   → todo en mayúsculas
print(nombre.strip().lower())  # ana maría   → todo en minúsculas
print(nombre.strip().title())  # Ana María   → cada palabra con mayúscula
print(repr(nombre))            # '  Ana María  ' → el original no cambió
# (repr() muestra el texto entre comillas para que veas los espacios)

# Comparar sin importar mayúsculas: pasa ambos a minúsculas
print("PYTHON".lower() == "python")   # True

frase = "me gusta python"
print(frase.replace("python", "programar"))   # me gusta programar
print(frase.split())          # ['me', 'gusta', 'python'] → lista de palabras
print("-".join(["a", "b"]))   # a-b → une una lista con un separador
print(frase.startswith("me")) # True
print(frase.count("e"))       # 1
print(frase.find("gusta"))    # 3  → posición donde empieza (-1 si no está)


# ─────────────────────────────────────────
#  Preguntar qué contiene un texto
# ─────────────────────────────────────────
print("ghe" in "Anghelo")     # True
print("2025".isdigit())       # True  → solo dígitos
print("20.5".isdigit())       # False → el punto no es dígito
print("".isdigit())           # False → texto vacío


# ─────────────────────────────────────────
#  Uso típico con input()
# ─────────────────────────────────────────
# Lo que escribe la persona suele traer espacios o mayúsculas.
# Limpiarlo antes de compararlo evita errores.

# respuesta = input("¿Continuar? (si/no) ").strip().lower()
# if respuesta == "si":
#     print("Seguimos.")


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   texto[0], texto[-1]      → primera y última letra
#   texto[a:b]               → trozo desde a hasta antes de b
#   texto[::-1]              → texto al revés
#   .strip()                 → quitar espacios de los extremos
#   .lower() / .upper()      → minúsculas / mayúsculas
#   .replace(a, b)           → reemplazar
#   .split() / "-".join(...) → separar en lista / unir una lista
#   "x" in texto             → ¿contiene?
#   .isdigit()               → ¿solo dígitos?
