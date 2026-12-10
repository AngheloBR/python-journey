# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 08: Módulos
#  Ejercicios 03: Depuración
# ══════════════════════════════════════════════════════════════
#
#  Lee cada enunciado, escribe tu solución debajo.
#  Si no puedes, revisa el temario primero.
#  Si aún no puedes, revisa 03_soluciones/03_depuracion.py
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
# Imprime la ruta del intérprete que ejecuta este archivo y si
# estás dentro de un entorno virtual. Luego activa tu .venv
# (módulo 08, tema 01) y compara la salida.

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 2 — encuentra el error
# ─────────────────────────────────────────
# Esta función debería devolver el promedio de las notas aprobadas
# (13 o más). Con [12, 16, 18] devuelve 11.33 en vez de 17.0.
# Usa print(f"{variable=}") o breakpoint() para encontrar el
# error, corrígelo y explica en un comentario qué pasaba.

def promedio_aprobados(notas):
    aprobadas = [n for n in notas if n >= 13]
    return sum(aprobadas) / len(notas)

print(promedio_aprobados([12, 16, 18]))   # esperado: 17.0


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
# ¿Qué pasa con promedio_aprobados([10, 11])? Lee el traceback,
# di qué línea falla y por qué, y haz que devuelva None en ese caso.

# TU CÓDIGO AQUÍ ↓
