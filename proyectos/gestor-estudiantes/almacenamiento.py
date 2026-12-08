"""Lectura y guardado de registros en un archivo JSON."""

import json
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory

from estudiantes import Estudiante, registrar_estudiante


def guardar_estudiantes(ruta: Path, estudiantes: list[Estudiante]) -> None:
    registros = [asdict(estudiante) for estudiante in estudiantes]
    texto = json.dumps(registros, ensure_ascii=False, indent=2) + "\n"

    # Escribimos el archivo completo antes de reemplazar la copia anterior.
    with TemporaryDirectory(dir=ruta.parent) as carpeta:
        temporal = Path(carpeta) / ruta.name
        temporal.write_text(texto, encoding="utf-8")
        temporal.replace(ruta)


def cargar_estudiantes(ruta: Path) -> list[Estudiante]:
    try:
        texto = ruta.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []

    registros = json.loads(texto)
    if not isinstance(registros, list):
        raise ValueError("El archivo debe contener una lista de estudiantes.")

    estudiantes = []
    for numero, registro in enumerate(registros, start=1):
        if not isinstance(registro, dict):
            raise ValueError(f"Registro {numero}: se esperaba un objeto con nombre, carrera y notas.")
        nombre = registro.get("nombre")
        carrera = registro.get("carrera")
        notas = registro.get("notas")
        if not isinstance(nombre, str) or not isinstance(carrera, str) or not isinstance(notas, list):
            raise ValueError(f"Registro {numero}: el nombre y la carrera deben ser texto, y las notas una lista.")

        try:
            estudiante = registrar_estudiante(estudiantes, nombre, carrera)
            for nota in notas:
                estudiante.agregar_nota(nota)
        except ValueError as error:
            raise ValueError(f"Registro {numero}: {error}") from error

    return estudiantes
