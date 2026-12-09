# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 09: Avanzado
#  Tema 02: Decoradores
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  ¿Qué es un decorador?
# ─────────────────────────────────────────
# Un decorador es una función que envuelve otra función
# para agregar comportamiento extra sin modificarla.
# Se usa con el símbolo @ antes de la función.
#
# Analogía:
#   Tienes una función "hacer_cafe()".
#   Un decorador es como agregarle una cápsula —
#   la función sigue siendo la misma, pero ahora
#   también registra el tiempo, verifica permisos, etc.


# ─────────────────────────────────────────
#  Funciones como objetos — base para entender decoradores
# ─────────────────────────────────────────
# En Python las funciones son objetos — se pueden pasar como argumentos.

def saludar():
    print("¡Hola!")

def ejecutar(funcion):
    print("Antes...")
    funcion()
    print("Después...")

ejecutar(saludar)
# Antes...
# ¡Hola!
# Después...


# ─────────────────────────────────────────
#  Crear un decorador
# ─────────────────────────────────────────
def mi_decorador(funcion):
    def wrapper():
        print("━━ Inicio ━━")
        funcion()
        print("━━ Fin ━━")
    return wrapper

def saludar():
    print("¡Hola!")

saludar_decorada = mi_decorador(saludar)
saludar_decorada()
# ━━ Inicio ━━
# ¡Hola!
# ━━ Fin ━━


# ─────────────────────────────────────────
#  Sintaxis con @ — la forma pythónica
# ─────────────────────────────────────────
def mi_decorador(funcion):
    def wrapper():
        print("━━ Inicio ━━")
        funcion()
        print("━━ Fin ━━")
    return wrapper

@mi_decorador
def saludar():
    print("¡Hola!")

saludar()   # equivale a: saludar = mi_decorador(saludar)


# ─────────────────────────────────────────
#  Decorador con argumentos — *args, **kwargs
# ─────────────────────────────────────────
# Para decorar funciones que reciben parámetros.

def mi_decorador(funcion):
    def wrapper(*args, **kwargs):
        print("Ejecutando...")
        resultado = funcion(*args, **kwargs)
        print("Listo.")
        return resultado
    return wrapper

@mi_decorador
def sumar(a, b):
    return a + b

print(sumar(3, 5))
# Ejecutando...
# Listo.
# 8


# ─────────────────────────────────────────
#  functools.wraps — conservar la identidad de la función
# ─────────────────────────────────────────
# Sin wraps, la función decorada "se llama" wrapper y pierde su
# docstring. Eso confunde a los mensajes de error, a help() y a
# las herramientas de pruebas. Úsalo SIEMPRE en tus decoradores.

from functools import wraps

def sin_wraps(funcion):
    def wrapper(*args, **kwargs):
        return funcion(*args, **kwargs)
    return wrapper

def con_wraps(funcion):
    @wraps(funcion)
    def wrapper(*args, **kwargs):
        return funcion(*args, **kwargs)
    return wrapper

@sin_wraps
def restar(a, b):
    """Resta b de a."""
    return a - b

@con_wraps
def multiplicar(a, b):
    """Multiplica a por b."""
    return a * b

print(restar.__name__)        # wrapper    ← se perdió el nombre
print(multiplicar.__name__)   # multiplicar
print(multiplicar.__doc__)    # Multiplica a por b.


# ─────────────────────────────────────────
#  Decoradores útiles — ejemplos reales
# ─────────────────────────────────────────

# 1. Medir tiempo de ejecución
import time

def cronometro(funcion):
    @wraps(funcion)
    def wrapper(*args, **kwargs):
        inicio = time.perf_counter()   # reloj preciso para medir duraciones
        resultado = funcion(*args, **kwargs)
        fin = time.perf_counter()
        print(f"{funcion.__name__} tardó {fin - inicio:.4f}s")
        return resultado
    return wrapper

@cronometro
def operacion_lenta():
    total = sum(range(1_000_000))
    return total

operacion_lenta()


# 2. Verificar autenticación
def requiere_login(funcion):
    @wraps(funcion)
    def wrapper(usuario, *args, **kwargs):
        if not usuario.get("autenticado"):
            print("Acceso denegado. Inicia sesión.")
            return
        return funcion(usuario, *args, **kwargs)
    return wrapper

@requiere_login
def ver_panel(usuario):
    print(f"Bienvenido al panel, {usuario['nombre']}.")

ver_panel({"nombre": "Ana", "autenticado": True})
ver_panel({"nombre": "Luis", "autenticado": False})


# ─────────────────────────────────────────
#  Decoradores con parámetros
# ─────────────────────────────────────────
# Si quieres escribir @repetir(3), necesitas un nivel más:
# una función que recibe el parámetro y DEVUELVE el decorador.

def repetir(veces):
    def decorador(funcion):
        @wraps(funcion)
        def wrapper(*args, **kwargs):
            resultado = None
            for _ in range(veces):
                resultado = funcion(*args, **kwargs)
            return resultado
        return wrapper
    return decorador

@repetir(3)
def saludar_a(nombre):
    print(f"Hola, {nombre}")

saludar_a("Ana")
# Hola, Ana
# Hola, Ana
# Hola, Ana


# ─────────────────────────────────────────
#  Decoradores de la biblioteca estándar
# ─────────────────────────────────────────
# functools.lru_cache guarda los resultados ya calculados.
# Convierte el Fibonacci recursivo del módulo 03 en instantáneo.

from functools import lru_cache

@lru_cache(maxsize=None)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(80))   # 23416728348467685

# Otros que ya conoces: @property, @classmethod, @staticmethod,
# @dataclass y @abstractmethod también son decoradores.


# ─────────────────────────────────────────
#  Apilar decoradores
# ─────────────────────────────────────────
def negrita(funcion):
    def wrapper():
        print(f"**{funcion()}**")
    return wrapper

def mayusculas(funcion):
    def wrapper():
        return funcion().upper()
    return wrapper

@negrita
@mayusculas
def mensaje():
    return "hola mundo"

mensaje()   # **HOLA MUNDO**
# Se aplican de abajo hacia arriba: negrita(mayusculas(mensaje))


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   def decorador(func):        → define el decorador
#       @wraps(func)            → conserva nombre y docstring
#       def wrapper(*args, **kwargs): → envuelve la función
#           # código extra
#           return func(*args, **kwargs)
#       return wrapper
#
#   @decorador                  → aplica el decorador
#   def mi_funcion(): ...
#
#   @decorador(param)           → decorador con parámetros (3 niveles)
#   @lru_cache                  → caché de resultados (functools)
#
#   Casos de uso: logging, autenticación, caché, cronómetro
