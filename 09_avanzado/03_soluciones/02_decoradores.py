# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 09: Avanzado
#  Soluciones 02: Decoradores
# ══════════════════════════════════════════════════════════════
#
#  ⚠️  Intenta resolver los ejercicios por tu cuenta primero.
#  Solo revisa esto si ya lo intentaste y no pudiste.
# ══════════════════════════════════════════════════════════════

import time
from functools import wraps


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
def logger(funcion):
    @wraps(funcion)   # conserva el nombre y el docstring de la función
    def wrapper(*args, **kwargs):
        print(f"▶ Ejecutando: {funcion.__name__}")
        resultado = funcion(*args, **kwargs)
        print(f"✓ Terminó: {funcion.__name__}")
        return resultado
    return wrapper

@logger
def saludar():
    print("¡Hola!")

@logger
def sumar(a, b):
    return a + b

saludar()
print(sumar(3, 5))


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
def validar_positivos(funcion):
    @wraps(funcion)
    def wrapper(*args, **kwargs):
        # Revisa los argumentos por posición Y por nombre:
        # calcular_area(base=-2, altura=3) también debe rechazarse.
        for arg in (*args, *kwargs.values()):
            if isinstance(arg, (int, float)) and arg <= 0:
                print(f"Error: todos los valores deben ser positivos. Recibido: {arg}")
                return None
        return funcion(*args, **kwargs)
    return wrapper

@validar_positivos
def calcular_area(base, altura):
    return base * altura

print(calcular_area(5, 3))    # 15
print(calcular_area(-2, 3))   # muestra el error y luego None
print(calcular_area(base=-2, altura=3))   # también se rechaza


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
def cronometro(funcion):
    @wraps(funcion)
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()   # reloj pensado para medir duraciones
        resultado = funcion(*args, **kwargs)
        fin = time.perf_counter()
        print(f"{funcion.__name__} tardó {fin - inicio:.6f} segundos")
        return resultado
    return wrapper

@cronometro
def suma_grande():
    return sum(range(1, 500_001))

print(suma_grande())


# ─────────────────────────────────────────
#  Ejercicio 4
# ─────────────────────────────────────────
def repetir(n):
    def decorador(funcion):
        @wraps(funcion)
        def wrapper(*args, **kwargs):
            resultado = None
            for _ in range(n):
                resultado = funcion(*args, **kwargs)
            return resultado   # no perder lo que devuelve la función
        return wrapper
    return decorador

@repetir(3)
def saludar():
    print("¡Hola!")

saludar()
# ¡Hola!
# ¡Hola!
# ¡Hola!

print(saludar.__name__)   # saludar (gracias a @wraps)
