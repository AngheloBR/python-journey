"""Comprueba ejercicios de Radio Órbita. Usa únicamente código de confianza."""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryFile, TemporaryDirectory
import json

BASE = Path(__file__).resolve().parent
NOTAS = "pio_notas.txt"
VIAJE = "pio_viaje.json"
CARPETA = object()


def guardar(nombre, destino):
    return (f"{nombre}\n{destino}\n", "Viaje guardado", VIAJE, None,
            {"nombre": nombre, "destino": destino})


def leer(datos, mensaje):
    return ("", mensaje, VIAJE, datos, datos)


CASOS = {
    "17": [(f"{a}\n{b}\n", f"Hola, {a}!\nHola, {b}!")
           for a, b in [("Pío", "Sol"), ("Ada Azul", "Leo"), ("", "A"), ("A", "A"), ("007", " B ")]],
    "18": [(f"{a}\n{b}\n", f"Sale {a} → {b}\nCopia {a} → {b}")
           for a, b in [("Sol", "Marte"), ("Pío", "Mar Azul"), ("", ""), (" A ", "B"), ("B", "A")]],
    "19": [(x + "\n", y) for x, y in [(" LUNA ", "A"), ("\tMarTe", "B"), ("lu na", "Revisión"),
           ("", "Revisión"), ("luna", "A"), ("sol", "Revisión"), ("  ", "Revisión")]],
    "20": [("Ana\nLUNA\nPío\nmarte\n", "Ana → A\nPío → B"),
           ("Lía\n LUNA \nPío\nsol\n", "Lía → A\nPío → Revisión"),
           ("  Luz \n MARTE \nA\n\n", "  Luz  → B\nA → Revisión"),
           ("Sol\nlu na\nSol\nLuna\n", "Sol → Revisión\nSol → A"),
           ("\nmarte\n007\nmarte\n", " → B\n007 → B")],
    "21": [(nota + "\n", (previo or "") + nota, NOTAS, previo, (previo or "") + nota + "\n")
           for previo, nota in [(None, "Luna"), ("Luna\n", "Marte"), ("Pío\nSol\n", "  A "),
                                ("", ""), ("Hola\n", ""), ("A\n", "A")]],
    "22": [(x + "\n", y) for x, y in [("007", "Pasajes 7"), ("0", "Pasajes 0"), ("-2", "Cantidad negativa"),
           ("dos", "Escribe un entero"), ("", "Escribe un entero"), (" 3 ", "Pasajes 3"),
           ("2.5", "Escribe un entero"), ("+4", "Pasajes 4")]],
    "23": [guardar("Pío", "Luna"), guardar('Ana "Sol"', " Mar Azul "), guardar("", ""),
           guardar("007", "Ñ"), ("Sol\nMarte\n", "Ya existe", VIAJE, "anterior", "anterior"),
           ("A\nB\n", "Ya existe", VIAJE, "", "")],
    "24": [leer(None, "Sin viaje"), leer(b"\xff", "Texto ilegible"), leer("", "JSON inválido"),
           leer('{"nombre":', "JSON inválido"), leer(CARPETA, "No se pudo leer"),
           leer('{"nombre":" Pío ","destino":" Mar Azul ","id":1}', "Pío → Mar Azul"),
           leer('{"destino":"Luna","nombre":"007"}', "007 → Luna"),
           *[leer(dato, "Ficha incompleta") for dato in (
               "[]", "null", "{}", '{"nombre":"Pío"}', '{"destino":"Sol"}',
               '{"nombre":1,"destino":"A"}', '{"nombre":"A","destino":false}',
               '{"nombre":" ","destino":"A"}', '{"nombre":"A","destino":""}')]],
    "9": [(x + "\n", "\n".join([*x, "Fin"])) for x in ("", "A", "RBR", "AA", "A B", "Ñ")],
    "10": [(f"{n}\n", "\n".join([*(f"Robot {i}" for i in range(1, n + 1)), "Listo"]))
           for n in range(7)],
    "11": [(f"{n}\n", "\n".join([*map(str, range(n, 0, -1)), "Recargar"]))
           for n in range(7)],
    "12": [(x + "\n", f"Robots {r}\nBaterías {b}\nRevisión {m}") for x, r, b, m in [
        ("", 0, 0, 0), ("R", 1, 0, 0), ("BB", 0, 2, 0), ("RBR?", 2, 1, 1),
        ("r b", 0, 0, 3), (" B R ", 1, 1, 3), ("RRRBB!", 3, 2, 1), ("Ñ", 0, 0, 1)]],
    "13": [(f"{a}\n{b}\n{c}\n", f"Primero {a}\nÚltimo {c}\nTotal 3")
           for a, b, c in [("rueda", "luz", "cable azul"), ("a", "a", "a"), ("", "B", "C"),
                           ("sol", "luz", ""), (" Pío", "A", "B "), ("1", "2", "3")]],
    "14": [(f"{a}\n{b}\n", f"{b} hacia {a}") for a, b in [
        ("luna", "panel solar"), ("Mar Rojo", "Pío"), ("A", "A"), ("", "x"), ("luna", "")]],
    "15": [(x + "\n", y) for x, y in [("luna", "A"), ("marte", "B"), ("Luna", "Revisión"),
           ("", "Revisión"), ("luna ", "Revisión"), ("ruta", "Revisión")]],
    "16": [("\n".join(rutas) + "\n", f"Caja 1 → {a}\nCaja 2 → {b}\nCaja 3 → {c}")
           for rutas, a, b, c in [
               (("luna", "sol", "luna"), "A", "Revisión", "A"),
               (("marte", "marte", "marte"), "B", "B", "B"),
               (("", "", ""), "Revisión", "Revisión", "Revisión"),
               (("luna", "luna", "luna"), "A", "A", "A"),
               (("Luna", "marte", "luna"), "Revisión", "B", "A"),
               (("marte", "luna", "marte "), "B", "A", "Revisión"),
               (("luna", "", "marte"), "A", "Revisión", "B")]],
    "5": [(x + "\n", "Te escucho\nFin" if x == "pio" else "Fin")
          for x in ("pio", "Pio", "pío", "", "pio ")],
    "6": [(x + "\n", "Despegue" if x == "verde" else "Espera")
          for x in ("verde", "rojo", "", "verde ", "Verde")],
    "7": [(x + "\n", destino) for x, destino in
          [("luna", "Cráter"), ("marte", "Dunas"), ("Luna", "Base"), ("", "Base"), ("sol", "Base")]],
    "8": [(ruta + "\n" + sonido + "\n", final)
          for ruta, sonido, final in [
              ("luna", "pio", "Loro a bordo"), ("luna", "Pio", "Eco lunar"),
              ("luna", "", "Eco lunar"), ("marte", "pio", "Radio marciana"),
              ("marte", "eco", "Radio marciana"), ("sol", "pio", "Regreso a base"),
              ("", "", "Regreso a base"), ("luna ", "pio", "Regreso a base")]],
    "1": [("", "Radio Órbita\n¿Me escuchan?")],
    "2": [("", "Pío\nPío")],
    "3": [(x + "\n", x) for x in ("Sol Azul", "007", "  Río  ", "", "Ñandú")],
    "4": [(a + "\n" + b + "\n", f"{a}, rumbo a {b}!") for a, b in
          [("Sol Azul", "Marte"), ("007", "Mar de Cristal"), ("Lía", "Perú"), ("Eco", "Luna")]],
}
PISTAS = {
    "17": "Llama a la misma función dos veces con una entrada diferente cada vez.",
    "18": "¿Tu función devuelve el texto con return? Reutiliza el valor en las dos líneas.",
    "19": "Limpia los extremos y pasa el texto a minúsculas antes de consultar el plano.",
    "20": "Revisa rutas.py y el orden de las cuatro entradas. Solo se limpia el destino.",
    "21": "Añade la nota y después vuelve a abrir la libreta completa para leerla.",
    "22": "Distingue un entero negativo de un texto que int no puede convertir.",
    "23": "El modo x permite detectar si la cápsula ya existía. Revisa ambas claves.",
    "24": "Revisa por separado apertura, lectura de JSON y contenido de la ficha.",
    "9": "Recorre el texto letra por letra y deja Fin fuera del bucle.",
    "10": "El límite de range queda fuera. Para incluir n, detente en n + 1.",
    "11": "Muestra la carga antes de restar y comprueba que la resta esté dentro del while.",
    "12": "Empieza en cero una sola vez y cuenta cada carácter en una sola caja.",
    "13": "Lee tres líneas y consulta las posiciones 0 y -1 de la lista completa.",
    "14": "Primero se lee el destino, pero se imprime primero la pieza.",
    "15": "Busca el valor de la variable con get y revisa el texto Revisión.",
    "16": "Conserva las tres cajas y respeta el orden y la flecha →.",
    "5": "¿Fin empieza al margen? Revisa las minúsculas de pio.",
    "6": "Alinea else con if. Solo verde exacto permite despegar.",
    "7": "Prueba con elif en la segunda pregunta para evitar dos destinos.",
    "8": "Compara la señal solo dentro del bloque lunar. Revisa las columnas de los dos else.",
    "1": "Prueba una llamada a print por línea. Revisa la Ó y los signos.",
    "2": "Muestra voz sin comillas dos veces y deja Pío como valor inicial.",
    "3": "Usa input() sin pregunta. Conserva incluso los espacios.",
    "4": "Lee primero el apodo y luego el destino. Revisa la f y la coma.",
}
ERRORES = {"IndexError": "Revisa si esa posición existe. La primera posición es cero.",
           "KeyError": "Prueba get para las claves que podrían faltar.",
           "ValueError": "Revisa el texto que conviertes o la cantidad de valores que repartes.","NameError": "¿El nombre está escrito igual que cuando lo creaste?",
           "SyntaxError": "Revisa las parejas de comillas y paréntesis.",
           "EOFError": "Pediste más respuestas de las que tiene esta misión.",
           "IndentationError": "Revisa la sangría. Empieza al margen y añade cuatro espacios por cada bloque."}


def comprobar(numero, archivo, entrada, esperado, nombre=None, antes=None, despues=None):
    with TemporaryDirectory(prefix="viaje-") as tmp:
        mesa = Path(tmp)
        if nombre:
            ruta = mesa / nombre
            if antes is CARPETA:
                ruta.mkdir()
            elif isinstance(antes, bytes):
                ruta.write_bytes(antes)
            elif antes is not None:
                ruta.write_text(antes, encoding="utf-8")
        if not ejecutar(numero, archivo, entrada, esperado, mesa):
            if nombre:
                print("Caso inicial", "carpeta" if antes is CARPETA else repr(antes))
            return False
        if not nombre:
            return True
        try:
            if despues is CARPETA:
                bien = ruta.is_dir() and not any(ruta.iterdir())
            elif despues is None:
                bien = not ruta.exists()
            elif isinstance(despues, dict):
                bien = json.loads(ruta.read_text(encoding="utf-8")) == despues
            elif numero == "21":
                bien = ruta.read_text(encoding="utf-8") == despues
            else:
                bien = ruta.read_bytes() == (despues if isinstance(despues, bytes) else despues.encode())
        except (ValueError, OSError):
            bien = False
        if not bien:
            print("Comprueba el contenido final de", nombre, PISTAS[numero])
        return bien


def ejecutar(numero, archivo, entrada, esperado, mesa):
    # Una salida repetitiva no debe llenar la memoria del comprobador.
    with TemporaryFile() as salida, TemporaryFile() as errores:
        proceso = subprocess.Popen([sys.executable, "-B", "-X", "utf8", str(archivo)],
                                   stdin=subprocess.PIPE, stdout=salida, stderr=errores, cwd=mesa)
        try:
            proceso.communicate(entrada.encode(), timeout=3)
        except subprocess.TimeoutExpired:
            proceso.kill()
            proceso.wait()
            print("Tiempo agotado. ¿Qué cambia dentro del bucle para que pueda terminar?")
            return False
        salida.seek(0)
        errores.seek(0)
        normal = salida.read(2000).decode(errors="replace").replace("\r\n", "\n")
        error = errores.read(2000).decode(errors="replace")
    if proceso.returncode or error:
        ultimo = (error.strip().splitlines() or ["Programa interrumpido"])[-1]
        print(ultimo, ERRORES.get(ultimo.split(":")[0], PISTAS[numero]), sep="\n")
        return False
    if normal != esperado + "\n":
        print("Entrada por líneas", entrada.splitlines())
        print("Esperaba", repr(esperado + "\n"))
        print("Recibí  ", repr(normal))
        print(r"\n representa un salto de línea.", PISTAS[numero])
        return False
    return True


def main():
    modo = sys.argv[1] if len(sys.argv) == 2 else ""
    numeros = sorted(CASOS, key=int)
    grupos = {f"parte{i + 1}": numeros[i*4:i*4+4] for i in range(6)}
    grupos.update(todos=numeros, referencia=numeros)
    if modo not in (*CASOS, *grupos):
        print("Elige del 1 al 24, parte1 a parte6, todos o referencia. Ejemplo → python3 viaje/probar.py 1")
        return 2
    carpeta = "soluciones" if modo == "referencia" else "retos"
    pendientes = 0
    for n in grupos.get(modo, [modo]):
        archivo = BASE / carpeta / f"{int(n):02}.py"
        print(f"\nMisión {int(n):02} · {archivo.name}")
        if not archivo.is_file():
            print(f"Falta el archivo en viaje/{carpeta}.")
        elif all(comprobar(n, archivo, *caso) for caso in CASOS[n]):
            print(f"¡Señal recibida! Ejemplos superados → {len(CASOS[n])}")
            if n == "2":
                print("Ahora cambia solo voz. ¿Cambian ambas líneas? Esta prueba compara solo la salida.")
            continue
        print(f"Vuelve a viaje/clases/{int(n):02}.md para abrir una pista.")
        pendientes += 1
    if pendientes == 0 and modo in ("parte1", "4"):
        print("¡Al aire! Sigue con viaje/ENTREGA.md.")
    if pendientes == 0 and modo in ("parte2", "8"):
        print("¡Viaje completo! Sigue con viaje/ENTREGA-2.md.")
    if pendientes == 0 and modo in ("parte3", "12"):
        print("¡Fábrica lista! Sigue con viaje/ENTREGA-3.md.")
    if pendientes == 0 and modo in ("parte4", "16"):
        print("¡Envíos listos! Sigue con viaje/ENTREGA-4.md.")
    if pendientes == 0 and modo in ("parte5", "20"):
        print("¡Agencia abierta! Sigue con viaje/ENTREGA-5.md.")
    if pendientes == 0 and modo in ("parte6", "24", "todos"):
        print("¡Bitácora revisada! Sigue con viaje/ENTREGA-6.md.")
    return int(pendientes > 0)


if __name__ == "__main__":
    sys.exit(main())
