# Construye un gestor de notas

Imagina que tienes dos notas en Matemática, 12 y 16. Quieres anotarlas, verlas juntas y saber que su promedio es 14.00. Vas a escribir un programa que haga esas tres cosas para cualquier curso. Las notas se guardan en memoria durante la sesión y se pierden cuando cierras el programa.

Si aún estás aprendiendo a ejecutar archivos, empieza por la guía de instalación y la práctica del promedio. [Primeros pasos](../../docs/primeros-pasos.md) · [Práctica de promedio](../../docs/practicas/01-promedio-de-notas.md)

## 1. Crea tu archivo

Crea una carpeta de práctica y un archivo llamado `mi_gestor.py`. Escribe esto, guarda el archivo y abre una terminal dentro de esa carpeta.

```python
print("Gestor de notas")
```

| Sistema | Comando |
| --- | --- |
| Windows, en PowerShell | `py -3 .\mi_gestor.py` |
| macOS o Linux | `python3 mi_gestor.py` |

Cuando veas `Gestor de notas`, ya sabes que estás ejecutando el archivo correcto. Usa el mismo comando después de cada cambio. A partir del paso 3, conserva las funciones que escribas y elimina las llamadas que agregues solo para probarlas.

## 2. Guarda las notas por curso

Reemplaza el contenido de tu archivo con el ejemplo. Las llaves `{}` crean un **diccionario**. Cada nombre de curso es una clave y, al lado, tiene su propia lista de notas.

```python
cursos = {"matemática": [12, 16]}
print(cursos["matemática"])
```

**Ejercicio.** Agrega `"historia"` con una nota de 20 y muestra las dos listas. Después usa `cursos.get("ciencia", [])` para consultar un curso que nunca agregaste. Predice qué aparecerá.

<details>
<summary>Ver solución y salida esperada</summary>

```python
cursos = {"matemática": [12, 16], "historia": [20]}
print(cursos["matemática"])
print(cursos["historia"])
print(cursos.get("ciencia", []))
```

Aparecen `[12, 16]`, `[20]` y `[]` en líneas separadas. `get()` busca el curso y devuelve el segundo argumento, la lista vacía, cuando la clave no existe.

</details>

## 3. Calcula el promedio

Reemplaza el ejemplo del diccionario por una función llamada `calcular_promedio(notas)`. Usa `sum()` para sumar la lista y `len()` para contar sus valores. Divide el total entre la cantidad. Si la lista está vacía, devuelve `None` para indicar que todavía no hay promedio.

**Ejercicio.** Llama a la función con `[12, 16]`, `[0]` y `[]`. El cero es una nota válida. Comprueba qué sucede en cada caso.

<details>
<summary>Ver solución y salida esperada</summary>

```python
def calcular_promedio(notas):
    if not notas:
        return None
    return sum(notas) / len(notas)


print(calcular_promedio([12, 16]))
print(calcular_promedio([0]))
print(calcular_promedio([]))
```

Aparecen `14.0`, `0.0` y `None`. Borra las tres líneas con `print()` y conserva la función. La usaremos en el menú.

</details>

## 4. Pide el curso y comprueba la nota

Debajo de `calcular_promedio()`, crea dos funciones pequeñas. Prueba cada una por separado antes de juntarlas.

### Pide el nombre del curso

**Ejercicio.** Escribe `pedir_curso()`. Usa `input("Curso: ")` y `.strip()` para quitar los espacios de los extremos. Si la persona solo pulsa **Enter**, pídele el nombre otra vez. Convierte el nombre a minúsculas con `.lower()` para guardar `Matemática` y `matemática` en el mismo curso.

El bucle `while True` vuelve a preguntar hasta que la función llega a `return`. En `if curso`, una cadena vacía se considera falsa.

<details>
<summary>Ver solución para pedir el curso</summary>

```python
def pedir_curso():
    while True:
        curso = input("Curso: ").strip().lower()
        if curso:
            return curso
        print("Escribe el nombre del curso.")
```

Prueba temporalmente con `print(pedir_curso())` al final del archivo. Pulsa **Enter** sin escribir y luego ingresa `  Matemática  `. El resultado debe ser `matemática`. Borra esa línea de prueba antes de continuar.

</details>

### Pide una nota

**Ejercicio.** Escribe `pedir_nota()`. `input()` entrega texto. Intenta convertirlo con `int()`. Si escriben `hola` o `12.5`, Python produce un `ValueError`. Captura ese error, muestra un mensaje y vuelve a preguntar. Si es la primera vez que usas `try`/`except`, repasa antes la receta de validación. [Validar entradas](../../02_control_de_flujo/01_temario/05_validar_entradas.py) Si se pudo convertir, acepta el número solo cuando esté entre 0 y 20.

<details>
<summary>Ver solución para pedir la nota</summary>

```python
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
```

`continue` vuelve al principio del bucle. `return` entrega la nota válida y termina la función.

Prueba temporalmente con `print(pedir_nota())`. Escribe `hola`, `12.5`, `21` y finalmente `0`. Solo el último valor debe salir de la función. Borra la línea de prueba después.

</details>

## 5. Agrega, lista y muestra el promedio

**Ejercicio A.** Escribe `agregar_nota(cursos)`. Llama a las funciones que piden el curso y la nota. Si el curso es nuevo, empieza con una lista vacía. Agrega la nota al final de su lista con `.append()`.

<details>
<summary>Ver solución para agregar una nota</summary>

```python
def agregar_nota(cursos):
    curso = pedir_curso()
    nota = pedir_nota()

    if curso not in cursos:
        cursos[curso] = []
    cursos[curso].append(nota)
    print("Nota guardada.")
```

Prueba al final del archivo con un diccionario vacío, dos llamadas a `agregar_nota()` y un `print(cursos)`. Guarda 12 y 16 en el mismo curso. Debes ver una sola lista con las dos notas. Borra esas líneas de prueba y conserva la función.

</details>

**Ejercicio B.** Crea `listar_notas(notas)` y `mostrar_promedio(notas)`. La primera cuenta y muestra las notas con un `for`. La segunda llama a `calcular_promedio()` y muestra el resultado con dos decimales. Las dos deben dar un mensaje si el curso está vacío.

<details>
<summary>Ver solución para consultar notas y promedio</summary>

```python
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
```

Prueba con `listar_notas([12, 16])`, `mostrar_promedio([0])` y `mostrar_promedio([])`. Verás una lista de dos notas, `Promedio: 0.00` y un mensaje para el curso vacío. Quita las llamadas de prueba antes de crear el menú.

</details>

## 6. Conecta las funciones con un menú

**Ejercicio.** Escribe una función `main()` y llámala al final del archivo. Crea el diccionario `cursos = {}` **antes** del bucle para que las notas sigan ahí cada vez que aparece el menú. Dentro del bucle, muestra las opciones y lee una con `input()`.

Empieza por `0` y usa `break` para salir. Agrega la opción `1` para guardar una nota. En las opciones `2` y `3`, pide el curso, busca sus notas con `get()` y pásalas a la función correspondiente. Prueba una opción antes de añadir la siguiente.

<details>
<summary>Ver solución del menú</summary>

```python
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


main()
```

</details>

**Opcional · cierre limpio.** Si pulsas **Ctrl+C** (o **Ctrl+D** en macOS y Linux) mientras el programa espera una respuesta, Python muestra un error largo (`KeyboardInterrupt` o `EOFError`). El código de referencia cambia la última línea por este bloque para despedirse sin error:

```python
if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nHasta luego.")
```

`if __name__ == "__main__":` hace que `main()` solo arranque cuando ejecutas este archivo, no cuando otro archivo lo importa. Lo verás en detalle en el módulo 08.

## 7. Prueba tu programa completo

| Qué haces | Qué debería ocurrir |
| --- | --- |
| Agregas 12 y 16 a Matemática | La opción `2` muestra dos notas. La opción `3` muestra `Promedio: 14.00`. |
| Agregas 20 a Historia | Historia tiene una nota y Matemática sigue teniendo dos. |
| Consultas un curso vacío o nuevo | Aparece un mensaje y puedes elegir otra opción. |
| Intentas guardar `hola`, `12.5`, `-1` o `21` | El programa vuelve a pedir la nota. Después acepta `0` y `20`. |
| Pulsas **Enter** al pedir el curso o escribes `9` en el menú | El programa da una indicación y te vuelve a preguntar. |
| Eliges `0` y ejecutas el programa otra vez | Sale con un mensaje. Al abrirlo de nuevo, la lista de notas está vacía. |

**Dos retos para practicar.** Agrega una opción que muestre la nota más alta de un curso con `max()` y prueba un curso vacío. Luego agrega una opción para quitar la última nota de un curso con `.pop()`. Comprueba que al quitar 16 de `[12, 16]`, el promedio queda en 12.00.

## Solución de referencia

Desde la carpeta que contiene el `README.md` principal del repositorio, puedes ejecutar la versión completa con uno de estos comandos. Incluye el mismo menú de la guía y un cierre limpio si interrumpes el programa desde la terminal. [Código de referencia](gestor_notas.py)

| Sistema | Comando |
| --- | --- |
| Windows, en PowerShell | `py -3 .\proyectos\gestor-notas\gestor_notas.py` |
| macOS o Linux | `python3 proyectos/gestor-notas/gestor_notas.py` |

Cuando puedas explicar por qué el diccionario se crea antes del bucle y cómo separaste el cálculo del menú, pasa a guardar las notas en un archivo. [Primera práctica intermedia](../../docs/practicas/02-guardar-notas.md)
