"""Menú del gestor de estudiantes con JSON."""

import sys
from pathlib import Path

from almacenamiento import cargar_estudiantes, guardar_estudiantes
from estudiantes import buscar_estudiante, registrar_estudiante


def registrar_desde_menu(estudiantes, ruta):
    nombre = input("Nombre: ")
    carrera = input("Carrera: ")
    try:
        registrar_estudiante(estudiantes, nombre, carrera)
    except ValueError as error:
        print(error)
        return

    guardar_estudiantes(ruta, estudiantes)
    print("Estudiante registrado.")


def agregar_nota_desde_menu(estudiante, estudiantes, ruta):
    texto = input("Nota (0 a 20): ")
    try:
        nota = int(texto)
    except ValueError:
        print("Escribe un número entero.")
        return

    try:
        estudiante.agregar_nota(nota)
    except ValueError as error:
        print(error)
        return

    guardar_estudiantes(ruta, estudiantes)
    print("Nota guardada.")


def mostrar_estudiante(estudiante):
    print(f"Nombre: {estudiante.nombre}")
    print(f"Carrera: {estudiante.carrera}")
    print(f"Notas: {estudiante.notas}")

    promedio = estudiante.promedio()
    if promedio is None:
        print("Pendiente de evaluación.")
    else:
        print(f"Promedio: {promedio:.2f}")


def ejecutar_menu(estudiantes, ruta):
    print("Gestor de estudiantes")
    print(f"Estudiantes cargados: {len(estudiantes)}")

    while True:
        print("\n1. Registrar estudiante")
        print("2. Agregar nota")
        print("3. Consultar estudiante")
        print("0. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            break
        elif opcion == "1":
            registrar_desde_menu(estudiantes, ruta)
        elif opcion in ("2", "3"):
            estudiante = buscar_estudiante(estudiantes, input("Nombre: "))
            if estudiante is None:
                print("Estudiante no encontrado.")
            elif opcion == "2":
                agregar_nota_desde_menu(estudiante, estudiantes, ruta)
            else:
                mostrar_estudiante(estudiante)
        else:
            print("Elige 0, 1, 2 o 3.")

    print("Hasta luego.")


def main(ruta: Path = Path("estudiantes_practica.json")) -> int:
    try:
        estudiantes = cargar_estudiantes(ruta)
    except (OSError, ValueError) as error:
        print(f"No se pudo cargar {ruta}: {error}", file=sys.stderr)
        return 1

    try:
        ejecutar_menu(estudiantes, ruta)
    except OSError as error:
        print(f"No se pudo completar el cambio en {ruta}: {error}", file=sys.stderr)
        return 1
    except (EOFError, KeyboardInterrupt):
        print("\nHasta luego.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
