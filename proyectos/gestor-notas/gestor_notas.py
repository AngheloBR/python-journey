"""Gestor de notas en memoria para el nivel básico de Python Journey."""


def calcular_promedio(notas):
    if not notas:
        return None
    return sum(notas) / len(notas)


def pedir_curso():
    while True:
        curso = input("Curso: ").strip().lower()
        if curso:
            return curso
        print("Escribe el nombre del curso.")


def pedir_nota():
    while True:
        texto = input("Nota (0 a 20): ")
        try:
            nota = int(texto)
        except ValueError:
            print("Escribe un número entero.")
            continue

        if 0 <= nota <= 20:
            return nota
        print("La nota debe estar entre 0 y 20.")


def agregar_nota(cursos):
    curso = pedir_curso()
    nota = pedir_nota()

    if curso not in cursos:
        cursos[curso] = []
    cursos[curso].append(nota)
    print("Nota guardada.")


def listar_notas(notas):
    if not notas:
        print("Todavía no tienes notas para este curso.")
        return

    print(f"Notas registradas: {len(notas)}")
    for nota in notas:
        print(f"- {nota}")


def mostrar_promedio(notas):
    promedio = calcular_promedio(notas)
    if promedio is None:
        print("Todavía no tienes notas para este curso.")
    else:
        print(f"Promedio: {promedio:.2f}")


def main():
    cursos = {}
    print("Gestor de notas")

    while True:
        print("\n1. Agregar nota")
        print("2. Listar notas de un curso")
        print("3. Mostrar promedio de un curso")
        print("0. Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            break
        elif opcion == "1":
            agregar_nota(cursos)
        elif opcion in ("2", "3"):
            curso = pedir_curso()
            notas = cursos.get(curso, [])
            if opcion == "2":
                listar_notas(notas)
            else:
                mostrar_promedio(notas)
        else:
            print("Elige 0, 1, 2 o 3.")

    print("Hasta luego.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nHasta luego.")
