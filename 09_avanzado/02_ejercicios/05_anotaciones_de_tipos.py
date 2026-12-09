# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 09: Avanzado
#  Ejercicios 05: Anotaciones de tipos
# ══════════════════════════════════════════════════════════════
#
#  Lee cada enunciado, escribe tu solución debajo.
#  Si no puedes, revisa el temario primero.
#  Si aún no puedes, revisa 03_soluciones/05_anotaciones_de_tipos.py
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
# Anota esta función con sus tipos (recibe una lista de
# float y devuelve un float o None si la lista está vacía).
#
#   def mayor(valores):
#       if not valores:
#           return None
#       return max(valores)

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
# Escribe "agrupar_por_curso(registros)" que reciba una lista
# de tuplas (curso, nota) y devuelva un dict[str, list[int]].
# Anota parámetros y retorno.
# Ejemplo: [("mat", 12), ("hist", 20), ("mat", 16)]
#        → {"mat": [12, 16], "hist": [20]}

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
# Crea una @dataclass "Producto" con nombre (str), precio (float)
# y stock (int, por defecto 0). Escribe una función anotada
# "valor_inventario(productos: Iterable[Producto]) -> float"
# que sume precio * stock. Pruébala con una lista y con un generador.

# TU CÓDIGO AQUÍ ↓
