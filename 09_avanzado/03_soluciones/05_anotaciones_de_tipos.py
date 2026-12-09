# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 09: Avanzado
#  Soluciones 05: Anotaciones de tipos
# ══════════════════════════════════════════════════════════════
#
#  ⚠️  Intenta resolver los ejercicios por tu cuenta primero.
#  Solo revisa esto si ya lo intentaste y no pudiste.
# ══════════════════════════════════════════════════════════════

from collections.abc import Iterable
from dataclasses import dataclass


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
def mayor(valores: list[float]) -> float | None:
    if not valores:
        return None
    return max(valores)

print(mayor([3.5, 9.0, 1.2]))   # 9.0
print(mayor([]))                # None


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
def agrupar_por_curso(registros: list[tuple[str, int]]) -> dict[str, list[int]]:
    grupos: dict[str, list[int]] = {}
    for curso, nota in registros:
        grupos.setdefault(curso, []).append(nota)
    return grupos

print(agrupar_por_curso([("mat", 12), ("hist", 20), ("mat", 16)]))
# {'mat': [12, 16], 'hist': [20]}


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
@dataclass
class Producto:
    nombre: str
    precio: float
    stock: int = 0


def valor_inventario(productos: Iterable[Producto]) -> float:
    return sum(p.precio * p.stock for p in productos)


inventario = [Producto("Mouse", 45.0, 20), Producto("Teclado", 120.0, 12), Producto("Monitor", 800.0)]
print(valor_inventario(inventario))                            # 2340.0
print(valor_inventario(p for p in inventario if p.stock > 15))  # 900.0
