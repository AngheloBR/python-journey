import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from almacenamiento import cargar_estudiantes, guardar_estudiantes
from estudiantes import Estudiante, buscar_estudiante, registrar_estudiante


class PruebasDeEstudiante(unittest.TestCase):
    def test_promedio_de_dos_notas(self):
        ana = Estudiante("Ana", "Sistemas")
        ana.agregar_nota(12)
        ana.agregar_nota(16)
        self.assertEqual(ana.promedio(), 14.0)

    def test_cero_es_una_nota_y_cada_estudiante_tiene_su_lista(self):
        ana = Estudiante("Ana", "Sistemas")
        luis = Estudiante("Luis", "Diseño")
        self.assertIsNone(ana.promedio())
        ana.agregar_nota(0)
        self.assertEqual(ana.promedio(), 0.0)
        self.assertIsNone(luis.promedio())

    def test_rechaza_notas_invalidas_sin_modificar_la_lista(self):
        ana = Estudiante("Ana", "Sistemas")
        ana.agregar_nota(20)
        for nota in (-1, 21, 12.5, "12", True):
            with self.subTest(nota=nota):
                with self.assertRaises(ValueError):
                    ana.agregar_nota(nota)
                self.assertEqual(ana.notas, [20])

    def test_busca_sin_importar_mayusculas_y_rechaza_duplicados(self):
        estudiantes = []
        ana = registrar_estudiante(estudiantes, " Ana ", " Sistemas ")
        self.assertIs(buscar_estudiante(estudiantes, " ANA "), ana)
        self.assertEqual(ana.carrera, "Sistemas")
        self.assertIsNone(buscar_estudiante(estudiantes, "Luis"))
        with self.assertRaises(ValueError):
            registrar_estudiante(estudiantes, "ana", "Diseño")
        self.assertEqual(estudiantes, [ana])

    def test_rechaza_nombre_o_carrera_en_blanco(self):
        estudiantes = []
        for nombre, carrera in ((" ", "Sistemas"), ("Ana", " ")):
            with self.subTest(nombre=nombre, carrera=carrera):
                with self.assertRaises(ValueError):
                    registrar_estudiante(estudiantes, nombre, carrera)
        self.assertEqual(estudiantes, [])


class PruebasDeAlmacenamiento(unittest.TestCase):
    def setUp(self):
        carpeta = TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.ruta = Path(carpeta.name) / "estudiantes.json"

    def test_archivo_ausente_comienza_vacio(self):
        self.assertEqual(cargar_estudiantes(self.ruta), [])
        self.assertFalse(self.ruta.exists())

    def test_guarda_y_recupera_estudiantes_con_tildes_y_sus_notas(self):
        ana = Estudiante("Ana Gómez", "Diseño")
        ana.agregar_nota(12)
        ana.agregar_nota(16)
        guardar_estudiantes(self.ruta, [ana])
        recuperados = cargar_estudiantes(self.ruta)
        self.assertEqual(recuperados, [ana])
        self.assertEqual(recuperados[0].promedio(), 14.0)

    def test_json_danado_se_informa_y_se_conserva(self):
        contenido = b"["
        self.ruta.write_bytes(contenido)
        with self.assertRaises(json.JSONDecodeError):
            cargar_estudiantes(self.ruta)
        self.assertEqual(self.ruta.read_bytes(), contenido)

    def test_json_con_estructura_o_notas_invalidas_se_rechaza(self):
        ejemplos = [
            {},
            ["Ana"],
            [{"nombre": "Ana", "carrera": "Sistemas"}],
            [{"nombre": "Ana", "carrera": "Sistemas", "notas": [True]}],
            [{"nombre": "Ana", "carrera": "", "notas": []}],
        ]
        for registros in ejemplos:
            with self.subTest(registros=registros):
                contenido = json.dumps(registros)
                self.ruta.write_text(contenido, encoding="utf-8")
                with self.assertRaises(ValueError):
                    cargar_estudiantes(self.ruta)
                self.assertEqual(self.ruta.read_text(encoding="utf-8"), contenido)

    def test_fallo_al_reemplazar_conserva_la_ultima_copia(self):
        guardar_estudiantes(self.ruta, [Estudiante("Ana", "Sistemas")])
        original = self.ruta.read_bytes()
        with patch.object(Path, "replace", side_effect=OSError("Fallo de escritura de prueba")):
            with self.assertRaises(OSError):
                guardar_estudiantes(self.ruta, [Estudiante("Luis", "Diseño")])
        self.assertEqual(self.ruta.read_bytes(), original)
        self.assertEqual(list(self.ruta.parent.iterdir()), [self.ruta])
