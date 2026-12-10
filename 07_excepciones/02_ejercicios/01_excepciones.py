# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 07: Excepciones
#  Ejercicios 01: Manejo de excepciones
# ══════════════════════════════════════════════════════════════
#
#  Lee cada enunciado, escribe tu solución debajo.
#  Si no puedes, revisa el temario primero.
#  Si aún no puedes, revisa 03_soluciones/01_excepciones.py
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
# Pide al usuario dos números con input().
# Divide el primero entre el segundo.
# Maneja: ZeroDivisionError y ValueError (si no escribe números).

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
# Crea una función "buscar_elemento(lista, indice)"
# que retorne el elemento en esa posición.
# Maneja IndexError si el índice no existe
# y TypeError si el índice no es un número entero.

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
# Crea una función "obtener_valor(diccionario, clave)"
# que retorne el valor de la clave.
# Si no existe, lanza un KeyError con un mensaje claro.
# Maneja el error al llamar la función.

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 4
# ─────────────────────────────────────────
# Crea una excepción personalizada "EdadInvalida".
# Crea una función "registrar_usuario(nombre, edad)" que:
#   - lance EdadInvalida si edad < 0 o edad > 120
#   - imprima "Usuario {nombre} registrado." si todo está bien
# Prueba con valores válidos e inválidos.

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 5
# ─────────────────────────────────────────
# Crea un programa que pida números al usuario en un bucle.
# Si escribe "fin", termina.
# Si escribe algo que no es número, muestra el error y continúa.
# Al final imprime la suma de todos los números válidos.

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 6
# ─────────────────────────────────────────
# Crea una función "leer_json_seguro(ruta)"
# que intente leer un archivo JSON.
# Maneja: FileNotFoundError y json.JSONDecodeError
# (el error que lanza json cuando el texto no es JSON válido;
#  es una subclase de ValueError).
# Usa finally para imprimir "Operación terminada." siempre.

# TU CÓDIGO AQUÍ ↓
