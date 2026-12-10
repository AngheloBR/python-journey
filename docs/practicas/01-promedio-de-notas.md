# Básico · Calcula un promedio

Tienes dos notas, 12 y 16. Para sacar su promedio, las sumas y divides el resultado entre 2. Vamos a enseñarle a Python a hacer ese cálculo aunque la cantidad de notas cambie. Si todavía estás aprendiendo a ejecutar un archivo, empieza por la primera práctica. [Primera práctica guiada](../../01_fundamentos/02_ejercicios/00_primera_practica.md)

> Esta práctica adelanta listas, `for`, `if` y funciones. Cada paso los explica en una línea y puedes copiar los bloques. Si algo no te queda claro, sigue adelante: lo verás a fondo en los módulos 02 a 04, y luego puedes volver a hacerla sin mirar.

Crea un archivo llamado `promedio.py`. En cada paso reemplaza el contenido del archivo por el bloque completo, guarda y ejecuta. Abre la terminal en la carpeta donde lo guardaste.

| Sistema | Comando para ejecutar |
| --- | --- |
| Windows, en PowerShell | `py -3 .\promedio.py` |
| macOS o Linux | `python3 promedio.py` |

## 1. Pon las notas en una lista

Los corchetes crean una lista. Dentro van los valores separados por comas. `len()` cuenta cuántos valores tiene.

```python
notas = [12, 16]
print(len(notas))
```

Debe aparecer `2`. Agrega el número `20` a la lista y comprueba que ahora aparece `3`.

## 2. Suma las notas una a una

Un bucle `for` recorre la lista. Cada vez que pasa por el bloque, `nota` toma el valor siguiente. La línea con espacios al inicio es la que se repite.

```python
notas = [12, 16]
total = 0

for nota in notas:
    total = total + nota

print(total)
```

El total pasa de 0 a 12 y luego a 28. Debe aparecer `28`. Si pones `print(total)` dentro del bucle, podrás ver ambos pasos.

## 3. Divide solo cuando haya notas

`if` comprueba una condición. `not notas` se cumple cuando la lista está vacía. Usamos esa condición porque una lista vacía tiene cero elementos y dividir entre cero da un error.

```python
notas = [12, 16]

if not notas:
    print("Todavía no tienes notas.")
else:
    total = sum(notas)
    print(total / len(notas))
```

`sum()` hace la misma suma que construiste con el bucle. El resultado es `14.0`. Cambia la lista por `[]` y comprueba que aparece el mensaje.

## 4. Pon el cálculo en una función

`def` define una función. Esta recibe una lista y `return` devuelve su promedio. Si la lista está vacía, devuelve `None`, que aquí significa que todavía no hay un promedio.

```python
def calcular_promedio(notas):
    if not notas:
        return None
    return sum(notas) / len(notas)


resultado = calcular_promedio([12, 16])

if resultado is None:
    print("Todavía no tienes notas.")
else:
    print(f"Promedio: {resultado:.2f}")
```

Debe aparecer `Promedio: 14.00`. La función calcula el resultado y el bloque de abajo decide qué mostrar. Así puedes volver a usar el cálculo en otro programa.

## Comprueba que lo entendiste

Antes de ejecutar, predice qué mostrará el programa con `[12, 16, 20]`, `[0]` y `[]`. Explica por qué una nota de cero sí tiene promedio y una lista vacía requiere el mensaje.

<details>
<summary>Ver resultados esperados</summary>

- `[12, 16, 20]` → `Promedio: 16.00`
- `[0]` → `Promedio: 0.00`
- `[]` → `Todavía no tienes notas.`

</details>

Usa este cálculo para construir un gestor que agregue y consulte notas de varios cursos. La guía te muestra cómo hacerlo en pasos cortos. [Proyecto del gestor de notas](../../proyectos/gestor-notas/README.md) · [Roadmap básico](../roadmap/basico.md)
