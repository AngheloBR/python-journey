# Primera práctica de Python

Vas a escribir un programa pequeño en tres pasos. Usa el mismo archivo para los tres ejercicios y ejecuta tu código después de cada cambio. Si todavía estás instalando Python o configurando tu editor, empieza por la guía. [Primeros pasos](../../docs/primeros-pasos.md)

## Prepara tu archivo

Crea `mi_primer_programa.py` al lado de `README.md`. En tu editor escribes y guardas el código. En la terminal, desde esa misma carpeta, ejecutas el archivo.

**Windows (PowerShell)**

```powershell
py -3 .\mi_primer_programa.py
```

**macOS y Linux**

```bash
python3 mi_primer_programa.py
```

## 1. Saluda con una variable

Crea una variable `nombre` con el valor `"Ana"`. Usa `print()` para mostrar un saludo con ese nombre. Guarda, ejecuta y compara tu salida con el ejemplo.

```text
Hola, Ana
```

Cambia `"Ana"` por tu nombre y predice qué se imprimirá antes de ejecutar. Si puedes cambiar el nombre en una sola línea y el saludo se actualiza, completaste el ejercicio. [Lección de variables](../01_temario/01_variables.py)

<details>
<summary>Ver solución del saludo</summary>

```python
nombre = "Ana"
print(f"Hola, {nombre}")
```

</details>

## 2. Calcula el total de una compra

Reemplaza el saludo por un programa que guarde una `cantidad` de 3 y un `precio_unitario` de 12.5. Multiplica ambos valores y muestra el total con dos decimales. Puedes usar `f"{total:.2f}"` para formatearlo.

```text
Total: S/ 37.50
```

Cambia la cantidad a 2. La nueva salida debe mostrar `S/ 25.00`. [Operadores](../01_temario/03_operadores.py) · [Entrada y salida](../01_temario/04_input_output.py)

<details>
<summary>Ver solución del total</summary>

```python
cantidad = 3
precio_unitario = 12.5
total = cantidad * precio_unitario
print(f"Total: S/ {total:.2f}")
```

</details>

## 3. Pide los datos por teclado

Adapta el cálculo anterior para que la persona pueda escribir la cantidad y el precio. Usa `input()` para leerlos, `int()` para la cantidad y `float()` para el precio. En este ejercicio, usa cantidades enteras y escribe el precio con punto decimal.

```text
Cantidad: 4
Precio unitario: 2.75
Total: S/ 11.00
```

Prueba también con cantidad `1` y precio `9.5`. Si obtienes `S/ 9.50` sin editar el código entre ejecuciones, ya puedes explicar la diferencia entre guardar un valor en el archivo y leerlo al ejecutar el programa. [Entrada y salida](../01_temario/04_input_output.py)

<details>
<summary>Ver solución con entrada por teclado</summary>

```python
cantidad = int(input("Cantidad: "))
precio_unitario = float(input("Precio unitario: "))
total = cantidad * precio_unitario
print(f"Total: S/ {total:.2f}")
```

</details>

Sigue con los ejercicios de variables cuando puedas resolver los tres pasos por tu cuenta. [Ejercicios de variables](01_variables.py) · [Roadmap básico](../../docs/roadmap/basico.md)
