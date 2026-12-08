"""Importación por lotes y consultas de resumen en SQLite."""

import sqlite3
from contextlib import closing
from pathlib import Path
from typing import TextIO

from .lectura_csv import leer_notas


ESQUEMA = """
CREATE TABLE IF NOT EXISTS notas (
    registro_id TEXT PRIMARY KEY NOT NULL,
    estudiante TEXT NOT NULL,
    curso TEXT NOT NULL,
    nota INTEGER NOT NULL CHECK (typeof(nota) = 'integer' AND nota BETWEEN 0 AND 20)
)
"""


def importar_notas(base: Path, archivo: TextIO) -> tuple[int, int]:
    nuevas = 0
    repetidas = 0

    with closing(sqlite3.connect(base.resolve())) as conexion, conexion:
        conexion.execute("BEGIN IMMEDIATE")
        conexion.execute(ESQUEMA)

        for linea, nota in leer_notas(archivo):
            datos = (nota.estudiante, nota.curso, nota.nota)
            existente = conexion.execute(
                "SELECT estudiante, curso, nota FROM notas WHERE registro_id = ?",
                (nota.registro_id,),
            ).fetchone()
            if existente is None:
                conexion.execute(
                    "INSERT INTO notas (registro_id, estudiante, curso, nota) VALUES (?, ?, ?, ?)",
                    (nota.registro_id, *datos),
                )
                nuevas += 1
            elif existente == datos:
                repetidas += 1
            else:
                raise ValueError(f"Línea {linea}: el identificador {nota.registro_id!r} ya existe con datos distintos.")

    return nuevas, repetidas


def resumir_cursos(base: Path) -> list[tuple[str, int, float]]:
    if not base.exists():
        return []

    # La consulta abre la base en solo lectura.
    uri = base.resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as conexion:
        tabla = conexion.execute(
            "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'notas'"
        ).fetchone()
        if tabla is None:
            return []
        return conexion.execute(
            "SELECT curso, COUNT(*), AVG(nota) FROM notas GROUP BY curso ORDER BY curso"
        ).fetchall()
