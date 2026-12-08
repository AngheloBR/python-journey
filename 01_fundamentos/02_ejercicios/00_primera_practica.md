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

Escribe `nombre = "Ana"` en la primera línea. `nombre` es la etiqueta que eliges para poder usar ese texto más adelante. Las comillas le dicen a Python dónde empieza y dónde termina el texto.

En la segunda línea, usa `print()` para mostrar algo en pantalla. Dentro de los paréntesis, une el texto `"Hola, "` y la variable `nombre` con `+`. Guarda y ejecuta el archivo.

```text
Hola, Ana
```

Cambia `"Ana"` por tu nombre y predice qué se imprimirá antes de ejecutar. Si puedes cambiar el nombre en una sola línea y el saludo se actualiza, completaste el ejercicio. [Lección de variables](../01_temario/01_variables.py)

<details>
<summary>Ver solución del saludo</summary>

```python
nombre = "Ana"
print("Hola, " + nombre)
```

</details>

## 2. Calcula el total de una compra

Reemplaza el saludo por dos variables. Pon `3` en `cantidad` y `12.5` en `precio_unitario`. Escribe ambos números sin comillas para que Python pueda hacer cuentas con ellos.

En la siguiente línea, guarda `cantidad * precio_unitario` en una variable llamada `total`. El asterisco significa multiplicar. Prueba primero con `print(total)`. Aparecerá `37.5`.

Para mostrarlo como un precio, cambia la última línea a `print(f"Total: S/ {total:.2f}")`. La `f` permite colocar un valor dentro del texto y `.2f` lo muestra con dos decimales.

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

Prueba `input("Cantidad: ")`. El programa se queda esperando hasta que escribas algo y pulses **Enter**. `input()` entrega texto. Para hacer la multiplicación, envuelve esa expresión en `int()` y guarda el número entero en `cantidad`.

Haz lo mismo para el precio con `float()`, que acepta números con decimales. Usa un punto decimal e intenta calcular el total con estos datos.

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

Cuando puedas resolver estos tres pasos, sigue con una lista de notas y aprende a calcular su promedio. Si quieres practicar más con variables primero, tienes ejercicios adicionales. [Siguiente práctica](../../docs/practicas/01-promedio-de-notas.md) · [Ejercicios de variables](01_variables.py)
