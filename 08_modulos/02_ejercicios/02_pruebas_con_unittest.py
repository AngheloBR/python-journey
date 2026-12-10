# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 08: Módulos
#  Ejercicios 02: Pruebas con unittest
# ══════════════════════════════════════════════════════════════
#
#  Lee cada enunciado, escribe tu solución debajo.
#  Si no puedes, revisa el temario primero.
#  Si aún no puedes, revisa 03_soluciones/02_pruebas_con_unittest.py
# ══════════════════════════════════════════════════════════════

import unittest


# Código que debes probar (no lo cambies salvo en el ejercicio 4):
def es_aprobado(nota):
    return nota >= 13


def precio_con_descuento(precio, descuento):
    if not 0 <= descuento <= 100:
        raise ValueError("El descuento debe estar entre 0 y 100.")
    return round(precio * (1 - descuento / 100), 2)


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
# Crea una clase PruebasDeAprobado con dos pruebas:
#   - 13 aprueba (True)
#   - 12 no aprueba (False)

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
# Crea PruebasDeDescuento con:
#   - precio_con_descuento(100, 15) debe ser 85.0
#   - un descuento de 0 deja el precio igual
#   - con subTest, comprueba que -5 y 120 lanzan ValueError

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
# Al final del archivo, añade el bloque que ejecuta las pruebas
# al correr este archivo y comprueba que sale "OK".

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 4 (romper a propósito)
# ─────────────────────────────────────────
# Cambia es_aprobado para que use > en vez de >=.
# Ejecuta otra vez: ¿qué prueba falla y qué te dice el mensaje?
# Vuelve a dejarlo como estaba.
