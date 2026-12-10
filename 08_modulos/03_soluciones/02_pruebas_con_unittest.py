# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 08: Módulos
#  Soluciones 02: Pruebas con unittest
# ══════════════════════════════════════════════════════════════
#
#  ⚠️  Intenta resolver los ejercicios por tu cuenta primero.
#  Solo revisa esto si ya lo intentaste y no pudiste.
# ══════════════════════════════════════════════════════════════

import unittest


def es_aprobado(nota):
    return nota >= 13


def precio_con_descuento(precio, descuento):
    if not 0 <= descuento <= 100:
        raise ValueError("El descuento debe estar entre 0 y 100.")
    return round(precio * (1 - descuento / 100), 2)


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
class PruebasDeAprobado(unittest.TestCase):
    def test_trece_aprueba(self):
        self.assertTrue(es_aprobado(13))

    def test_doce_no_aprueba(self):
        self.assertFalse(es_aprobado(12))


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
class PruebasDeDescuento(unittest.TestCase):
    def test_quince_por_ciento(self):
        self.assertEqual(precio_con_descuento(100, 15), 85.0)

    def test_sin_descuento(self):
        self.assertEqual(precio_con_descuento(59.9, 0), 59.9)

    def test_descuentos_fuera_de_rango(self):
        for descuento in (-5, 120):
            with self.subTest(descuento=descuento):
                with self.assertRaises(ValueError):
                    precio_con_descuento(100, descuento)


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
if __name__ == "__main__":
    unittest.main(verbosity=2)


# ─────────────────────────────────────────
#  Ejercicio 4
# ─────────────────────────────────────────
# Con "nota > 13", falla test_trece_aprueba:
#   AssertionError: False is not true
# El nombre de la prueba te dice qué caso se rompió.
