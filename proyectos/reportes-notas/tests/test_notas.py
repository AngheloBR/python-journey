import os
import subprocess
import sysconfig
import unittest
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory

from journey_notas.lectura_csv import Nota, leer_notas


ENCABEZADO = "registro_id,estudiante,curso,nota\n"


class PruebasDeLectura(unittest.TestCase):
    def test_lee_por_nombre_de_columna_y_respeta_comillas(self):
        archivo = StringIO('nota,estudiante,curso,registro_id\n16,"Pérez, Ana",Matemática,n1\n')
        self.assertEqual(list(leer_notas(archivo)), [(2, Nota("n1", "Pérez, Ana", "Matemática", 16))])

    def test_rechaza_columnas_duplicadas(self):
        archivo = StringIO("registro_id,estudiante,curso,curso\n")
        with self.assertRaisesRegex(ValueError, "Línea 1"):
            list(leer_notas(archivo))

    def test_rechaza_notas_que_int_aceptaria_pero_no_son_digitos(self):
        for texto in ("1_6", "+16", "-0", "１６", "16.0", ""):
            with self.subTest(texto=texto):
                archivo = StringIO(ENCABEZADO + f"n1,Ana,Matemática,{texto}\n")
                with self.assertRaisesRegex(ValueError, "Línea 2"):
                    list(leer_notas(archivo))

    def test_informa_el_numero_de_linea_con_columnas_de_mas(self):
        archivo = StringIO(ENCABEZADO + "n1,Ana,Matemática,16,extra\n")
        with self.assertRaisesRegex(ValueError, "Línea 2"):
            list(leer_notas(archivo))


class PruebasDeConsola(unittest.TestCase):
    def setUp(self):
        carpeta = TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.carpeta = Path(carpeta.name)
        self.base = self.carpeta / "notas de práctica.sqlite3"
        self.csv = self.carpeta / "entrada.csv"
        nombre = "notas.exe" if os.name == "nt" else "notas"
        self.comando = Path(sysconfig.get_path("scripts")) / nombre

    def ejecutar(self, *argumentos):
        return subprocess.run(
            [str(self.comando), "--base", str(self.base), *map(str, argumentos)],
            cwd=self.carpeta, capture_output=True, encoding="utf-8", timeout=10,
            env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        )

    def escribir_csv(self, filas, *, encoding="utf-8"):
        self.csv.write_text(ENCABEZADO + filas, encoding=encoding)

    def test_ayuda_y_resumen_de_una_base_ausente(self):
        ayuda = self.ejecutar("--help")
        self.assertEqual(ayuda.returncode, 0)
        self.assertIn("importar", ayuda.stdout)
        self.assertIn("resumen", ayuda.stdout)
        resumen = self.ejecutar("resumen")
        self.assertEqual(resumen.returncode, 0)
        self.assertEqual(resumen.stdout.strip(), "Todavía no hay notas.")
        self.assertFalse(self.base.exists())

    def test_importacion_con_bom_reporte_por_curso_y_repeticion(self):
        self.escribir_csv("n1,Ana,Matemática,12\nn2,Luis,Matemática,16\nn3,Elena,Historia,0\n", encoding="utf-8-sig")
        primera = self.ejecutar("importar", self.csv)
        self.assertEqual(primera.returncode, 0, primera.stderr)
        self.assertIn("Notas nuevas: 3. Repetidas: 0.", primera.stdout)
        segunda = self.ejecutar("importar", self.csv)
        self.assertEqual(segunda.returncode, 0, segunda.stderr)
        self.assertIn("Notas nuevas: 0. Repetidas: 3.", segunda.stdout)
        resumen = self.ejecutar("resumen")
        self.assertEqual(resumen.returncode, 0, resumen.stderr)
        self.assertEqual(
            resumen.stdout.splitlines(),
            ["Curso | Notas | Promedio", "Historia | 1 | 0.00", "Matemática | 2 | 14.00"],
        )

    def test_una_nota_invalida_revierte_el_lote_y_conserva_los_datos(self):
        self.escribir_csv("n1,Ana,Matemática,12\n")
        self.assertEqual(self.ejecutar("importar", self.csv).returncode, 0)
        antes = self.ejecutar("resumen").stdout
        self.escribir_csv("n2,Luis,Matemática,16\nn3,Elena,Historia,21\n")
        error = self.ejecutar("importar", self.csv)
        self.assertEqual(error.returncode, 1)
        self.assertEqual(error.stdout, "")
        self.assertIn("Línea 3", error.stderr)
        self.assertEqual(self.ejecutar("resumen").stdout, antes)

    def test_conflicto_de_identificador_revierte_el_lote(self):
        self.escribir_csv("n1,Ana,Matemática,12\n")
        self.assertEqual(self.ejecutar("importar", self.csv).returncode, 0)
        antes = self.ejecutar("resumen").stdout
        self.escribir_csv("n2,Luis,Matemática,16\nn1,Ana,Matemática,20\n")
        error = self.ejecutar("importar", self.csv)
        self.assertEqual(error.returncode, 1)
        self.assertIn("Línea 3: el identificador 'n1' ya existe con datos distintos.", error.stderr)
        self.assertEqual(self.ejecutar("resumen").stdout, antes)

    def test_primer_lote_fallido_deja_la_base_sin_notas(self):
        self.escribir_csv("n1,Ana,Matemática,12\nn2,Luis,Matemática,hola\n")
        self.assertEqual(self.ejecutar("importar", self.csv).returncode, 1)
        resumen = self.ejecutar("resumen")
        self.assertEqual(resumen.returncode, 0, resumen.stderr)
        self.assertEqual(resumen.stdout.strip(), "Todavía no hay notas.")

    def test_carpeta_de_base_inexistente_es_un_error(self):
        self.base = self.carpeta / "no_existe" / "notas.sqlite3"
        for argumentos in (("resumen",), ("importar", self.csv)):
            with self.subTest(argumentos=argumentos):
                self.escribir_csv("n1,Ana,Matemática,12\n")
                resultado = self.ejecutar(*argumentos)
                self.assertEqual(resultado.returncode, 1)
                self.assertEqual(resultado.stdout, "")
                self.assertIn("no existe la carpeta", resultado.stderr)
        self.assertFalse(self.base.parent.exists())

    def test_csv_que_no_esta_en_utf8_da_un_mensaje_claro(self):
        self.escribir_csv("n1,José,Matemática,12\n", encoding="latin-1")
        resultado = self.ejecutar("importar", self.csv)
        self.assertEqual(resultado.returncode, 1)
        self.assertIn("no está en UTF-8", resultado.stderr)

    def test_importacion_de_un_encabezado_sin_notas(self):
        self.escribir_csv("")
        importacion = self.ejecutar("importar", self.csv)
        self.assertEqual(importacion.returncode, 0, importacion.stderr)
        self.assertIn("Notas nuevas: 0. Repetidas: 0.", importacion.stdout)
        self.assertEqual(self.ejecutar("resumen").stdout.strip(), "Todavía no hay notas.")
