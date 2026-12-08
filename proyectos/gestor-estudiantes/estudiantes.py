"""Reglas del gestor de estudiantes."""

from dataclasses import dataclass, field


@dataclass
class Estudiante:
    nombre: str
    carrera: str
    notas: list[int] = field(default_factory=list)

    def agregar_nota(self, nota: int) -> None:
        if type(nota) is not int or not 0 <= nota <= 20:
            raise ValueError("La nota debe ser un número entero entre 0 y 20.")
        self.notas.append(nota)

    def promedio(self) -> float | None:
        if not self.notas:
            return None
        return sum(self.notas) / len(self.notas)


def buscar_estudiante(estudiantes: list[Estudiante], nombre: str) -> Estudiante | None:
    nombre_buscado = nombre.strip().casefold()
    for estudiante in estudiantes:
        if estudiante.nombre.casefold() == nombre_buscado:
            return estudiante
    return None


def registrar_estudiante(estudiantes: list[Estudiante], nombre: str, carrera: str) -> Estudiante:
    nombre = nombre.strip()
    carrera = carrera.strip()
    if not nombre or not carrera:
        raise ValueError("El nombre y la carrera son obligatorios.")
    if buscar_estudiante(estudiantes, nombre) is not None:
        raise ValueError(f"Ya existe un estudiante con el nombre «{nombre}».")

    estudiante = Estudiante(nombre, carrera)
    estudiantes.append(estudiante)
    return estudiante
