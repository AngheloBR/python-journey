"""Lectura y validación de notas en formato CSV."""

import csv
from dataclasses import dataclass
from typing import Iterator, TextIO


COLUMNAS = ("registro_id", "estudiante", "curso", "nota")


@dataclass(frozen=True)
class Nota:
    registro_id: str
    estudiante: str
    curso: str
    nota: int


def leer_notas(archivo: TextIO) -> Iterator[tuple[int, Nota]]:
    lector = csv.reader(archivo, strict=True)
    try:
        encabezado = next(lector, [])
        if len(encabezado) != len(COLUMNAS) or set(encabezado) != set(COLUMNAS):
            raise ValueError(f"Línea 1: se esperan estas columnas: {', '.join(COLUMNAS)}.")

        for valores in lector:
            if not valores:
                continue
            linea = lector.line_num
            if len(valores) != len(COLUMNAS):
                raise ValueError(f"Línea {linea}: se esperan {len(COLUMNAS)} valores.")

            fila = dict(zip(encabezado, valores))
            registro_id, estudiante, curso, texto_nota = (fila[campo].strip() for campo in COLUMNAS)
            if not registro_id or not estudiante or not curso:
                raise ValueError(f"Línea {linea}: el identificador, el estudiante y el curso son obligatorios.")
            # int() también acepta "1_6", "+16" o dígitos de otros alfabetos;
            # en un CSV de notas solo admitimos dígitos ASCII.
            if not (texto_nota.isascii() and texto_nota.isdigit()):
                raise ValueError(f"Línea {linea}: la nota debe ser un entero entre 0 y 20.")
            nota = int(texto_nota)
            if not 0 <= nota <= 20:
                raise ValueError(f"Línea {linea}: la nota debe ser un entero entre 0 y 20.")

            yield linea, Nota(registro_id, estudiante, curso, nota)
    except csv.Error as error:
        raise ValueError(f"Línea {lector.line_num}: CSV mal formado ({error}).") from error
