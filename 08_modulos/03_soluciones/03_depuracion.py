# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 08: Módulos
#  Soluciones 03: Depuración
# ══════════════════════════════════════════════════════════════
#
#  ⚠️  Intenta resolver los ejercicios por tu cuenta primero.
#  Solo revisa esto si ya lo intentaste y no pudiste.
# ══════════════════════════════════════════════════════════════

import sys


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
print(sys.executable)
print("¿Entorno virtual?", sys.prefix != sys.base_prefix)


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
# Con print(f"{aprobadas=} {len(notas)=}") se ve:
#   aprobadas=[16, 18] len(notas)=3
# Se dividía entre TODAS las notas (3) y no entre las aprobadas (2).

def promedio_aprobados(notas):
    aprobadas = [n for n in notas if n >= 13]
    return sum(aprobadas) / len(aprobadas)

print(promedio_aprobados([12, 16, 18]))   # 17.0


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
# Con [10, 11] no hay aprobadas: len(aprobadas) es 0 y la línea
# del return lanza ZeroDivisionError: division by zero.

def promedio_aprobados_seguro(notas):
    aprobadas = [n for n in notas if n >= 13]
    if not aprobadas:
        return None
    return sum(aprobadas) / len(aprobadas)

print(promedio_aprobados_seguro([10, 11]))       # None
print(promedio_aprobados_seguro([12, 16, 18]))   # 17.0
