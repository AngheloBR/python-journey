# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 08: Módulos
#  Tema 02: Pruebas automatizadas con unittest
# ══════════════════════════════════════════════════════════════
#
#  ▶ Ejecútalo como cualquier archivo:
#    python3 02_pruebas_con_unittest.py   (Windows: py -3 ...)
#    Al final verás "OK" si todas las pruebas pasan.
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  ¿Para qué sirve una prueba?
# ─────────────────────────────────────────
# Una prueba es código que comprueba otro código.
# En vez de ejecutar el programa y mirar la salida a mano,
# escribes una vez qué esperas y Python lo verifica siempre.
#
# Si mañana cambias algo y rompes un cálculo, la prueba falla
# y te dice exactamente dónde. unittest viene con Python.

import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory


# ─────────────────────────────────────────
#  El código que vamos a probar
# ─────────────────────────────────────────
# En un proyecto real estaría en otro archivo (por ejemplo notas.py)
# y la prueba haría: from notas import calcular_promedio

def calcular_promedio(notas):
    if not notas:
        return None
    return sum(notas) / len(notas)


def validar_nota(nota):
    if type(nota) is not int or not 0 <= nota <= 20:
        raise ValueError("La nota debe ser un entero entre 0 y 20.")
    return nota


def guardar_notas(ruta, notas):
    ruta.write_text(json.dumps(notas), encoding="utf-8")


def cargar_notas(ruta):
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return []


# ─────────────────────────────────────────
#  Una clase de pruebas
# ─────────────────────────────────────────
# - Hereda de unittest.TestCase.
# - Cada método que empieza con test_ es una prueba.
# - Cada prueba sigue tres pasos: preparar, ejecutar, comprobar.

class PruebasDePromedio(unittest.TestCase):

    def test_promedio_de_dos_notas(self):
        resultado = calcular_promedio([12, 16])   # ejecutar
        self.assertEqual(resultado, 14.0)         # comprobar

    def test_lista_vacia_devuelve_none(self):
        self.assertIsNone(calcular_promedio([]))

    def test_cero_es_una_nota_valida(self):
        self.assertEqual(calcular_promedio([0]), 0.0)


# ─────────────────────────────────────────
#  Comprobar que algo FALLA — assertRaises
# ─────────────────────────────────────────
# Probar los errores es tan importante como probar los aciertos.
# subTest repite la misma comprobación con varios datos y, si uno
# falla, te dice cuál.

class PruebasDeValidacion(unittest.TestCase):

    def test_acepta_los_extremos(self):
        self.assertEqual(validar_nota(0), 0)
        self.assertEqual(validar_nota(20), 20)

    def test_rechaza_valores_invalidos(self):
        for nota in (-1, 21, 12.5, "12", True):
            with self.subTest(nota=nota):
                with self.assertRaises(ValueError):
                    validar_nota(nota)


# ─────────────────────────────────────────
#  Probar archivos sin ensuciar tu carpeta
# ─────────────────────────────────────────
# setUp() se ejecuta antes de CADA prueba.
# TemporaryDirectory crea una carpeta que se borra al terminar,
# así cada prueba trabaja con sus propios archivos.

class PruebasDeArchivo(unittest.TestCase):

    def setUp(self):
        carpeta = TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)   # borrarla al final de la prueba
        self.ruta = Path(carpeta.name) / "notas.json"

    def test_archivo_ausente_empieza_vacio(self):
        self.assertEqual(cargar_notas(self.ruta), [])

    def test_guardar_y_cargar(self):
        guardar_notas(self.ruta, [12, 16])
        self.assertEqual(cargar_notas(self.ruta), [12, 16])

    def test_json_danado_lanza_error(self):
        self.ruta.write_text("[", encoding="utf-8")
        with self.assertRaises(json.JSONDecodeError):
            cargar_notas(self.ruta)


# ─────────────────────────────────────────
#  Ejecutar las pruebas
# ─────────────────────────────────────────
# Opción 1: este bloque, al ejecutar el archivo.
# Opción 2 (proyectos): pon las pruebas en tests/test_algo.py y corre
#   python3 -m unittest discover -s tests -v
#   (Windows: py -3 -m unittest discover -s tests -v)
#
# Si ves "Ran 0 tests", revisa que el archivo empiece con test_
# y que ejecutes el comando desde la carpeta del proyecto.

if __name__ == "__main__":
    unittest.main(verbosity=2)


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   class Pruebas(unittest.TestCase):   → agrupa pruebas
#   def test_algo(self):                → una prueba
#   self.assertEqual(a, b)              → a debe ser igual a b
#   self.assertIsNone(x) / assertTrue(x)→ otras comprobaciones
#   with self.assertRaises(Error):      → debe lanzar ese error
#   with self.subTest(dato=d):          → misma prueba, varios datos
#   setUp() + TemporaryDirectory()      → datos propios por prueba
#   python3 -m unittest discover -s tests -v → correr todas
