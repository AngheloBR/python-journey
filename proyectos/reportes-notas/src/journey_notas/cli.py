"""Comando notas para importar CSV y generar reportes por curso."""

import argparse
import sqlite3
import sys
from pathlib import Path

from .almacenamiento import importar_notas, resumir_cursos


def crear_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="notas", description="Importa notas y genera reportes por curso.")
    parser.add_argument(
        "--base", type=Path, default=Path("notas_practica.sqlite3"),
        help="ruta del archivo SQLite (por defecto, notas_practica.sqlite3 en la carpeta actual)",
    )
    subcomandos = parser.add_subparsers(dest="comando", required=True)
    importar = subcomandos.add_parser("importar", help="importa las notas de un archivo CSV")
    importar.add_argument("archivo", type=Path, help="archivo CSV en UTF-8")
    subcomandos.add_parser("resumen", help="muestra la cantidad y el promedio de notas por curso")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = crear_parser().parse_args(argv)
    carpeta = args.base.parent
    if not carpeta.is_dir():
        # Sin esta comprobación, resumen diría "Todavía no hay notas." y
        # ocultaría una ruta mal escrita; importar daría un error de SQLite poco claro.
        print(f"Error: no existe la carpeta de la base de datos: {carpeta}", file=sys.stderr)
        return 1
    try:
        if args.comando == "importar":
            with args.archivo.open(encoding="utf-8-sig", newline="") as archivo:
                nuevas, repetidas = importar_notas(args.base, archivo)
            print(f"Notas nuevas: {nuevas}. Repetidas: {repetidas}.")
        else:
            resumen = resumir_cursos(args.base)
            if not resumen:
                print("Todavía no hay notas.")
            else:
                print("Curso | Notas | Promedio")
                for curso, cantidad, promedio in resumen:
                    print(f"{curso} | {cantidad} | {promedio:.2f}")
    except UnicodeDecodeError:
        # Va antes que ValueError porque UnicodeDecodeError es una subclase.
        print(f"Error: {args.archivo} no está en UTF-8. Guárdalo como «CSV UTF-8» y vuelve a importarlo.",
              file=sys.stderr)
        return 1
    except sqlite3.Error as error:
        print(f"Error en la base {args.base}: {error}", file=sys.stderr)
        return 1
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0
