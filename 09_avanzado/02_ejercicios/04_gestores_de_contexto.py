# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 09: Avanzado
#  Ejercicios 04: Gestores de contexto
# ══════════════════════════════════════════════════════════════
#
#  Lee cada enunciado, escribe tu solución debajo.
#  Si no puedes, revisa el temario primero.
#  Si aún no puedes, revisa 03_soluciones/04_gestores_de_contexto.py
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  Ejercicio 1
# ─────────────────────────────────────────
# Crea una clase "Registro" que funcione con with.
# Al entrar imprime "Inicio: <nombre>" y al salir "Fin: <nombre>".
# Si dentro del bloque ocurre una excepción, al salir imprime
# además "Hubo un error: <mensaje>" y deja que la excepción siga.
# Pista: __exit__ recibe la excepción como segundo argumento.

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 2
# ─────────────────────────────────────────
# Con @contextmanager, crea "cambiar_directorio(ruta)" que
# cambie el directorio de trabajo con os.chdir() al entrar
# y vuelva SIEMPRE al directorio original al salir.
# Pruébalo dentro de una TemporaryDirectory() y comprueba
# con os.getcwd() que al final regresas a la carpeta inicial.

# TU CÓDIGO AQUÍ ↓


# ─────────────────────────────────────────
#  Ejercicio 3
# ─────────────────────────────────────────
# Dentro de una TemporaryDirectory(), escribe un archivo
# "numeros.txt" con los números del 1 al 5 (uno por línea).
# Luego, en UN solo with, abre ese archivo para leer y
# "dobles.txt" para escribir, y guarda el doble de cada número.
# Muestra el contenido final de "dobles.txt".

# TU CÓDIGO AQUÍ ↓
