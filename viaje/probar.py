"""Comprueba ejercicios de Radio Órbita. Usa únicamente código de confianza."""
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
CASOS = {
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
    "5": "¿Fin empieza al margen? Revisa las minúsculas de pio.",
    "6": "Alinea else con if. Solo verde exacto permite despegar.",
    "7": "Prueba con elif en la segunda pregunta para evitar dos destinos.",
    "8": "Compara la señal solo dentro del bloque lunar. Revisa las columnas de los dos else.",
    "1": "Prueba una llamada a print por línea. Revisa la Ó y los signos.",
    "2": "Muestra voz sin comillas dos veces y deja Pío como valor inicial.",
    "3": "Usa input() sin pregunta. Conserva incluso los espacios.",
    "4": "Lee primero el apodo y luego el destino. Revisa la f y la coma.",
}
ERRORES = {"NameError": "¿El nombre está escrito igual que cuando lo creaste?",
           "SyntaxError": "Revisa las parejas de comillas y paréntesis.",
           "EOFError": "Pediste más respuestas de las que tiene esta misión.",
           "IndentationError": "Revisa la sangría. Empieza al margen y añade cuatro espacios por cada bloque."}


def comprobar(numero, archivo, entrada, esperado):
    try:
        prueba = subprocess.run([sys.executable, "-X", "utf8", str(archivo)],
                                input=entrada, capture_output=True, encoding="utf-8",
                                errors="replace", timeout=3, cwd=BASE)
    except subprocess.TimeoutExpired:
        print("La radio sigue ocupada. Revisa si tu programa puede terminar.")
        return False
    if prueba.returncode or prueba.stderr:
        ultimo = (prueba.stderr.strip().splitlines() or ["Programa interrumpido"])[-1]
        print(ultimo, ERRORES.get(ultimo.split(":")[0], PISTAS[numero]), sep="\n")
        return False
    if prueba.stdout != esperado + "\n":
        print("Entrada por líneas", entrada.splitlines())
        print("Esperaba", repr(esperado + "\n"))
        print("Recibí  ", repr(prueba.stdout))
        print(r"\n representa un salto de línea.", PISTAS[numero])
        return False
    return True


def main():
    modo = sys.argv[1] if len(sys.argv) == 2 else ""
    grupos = {"parte1": "1234", "parte2": "5678", "todos": "12345678", "referencia": "12345678"}
    if modo not in (*CASOS, *grupos):
        print("Elige del 1 al 8, parte1, parte2, todos o referencia. Ejemplo → python3 viaje/probar.py 1")
        return 2
    carpeta = "soluciones" if modo == "referencia" else "retos"
    pendientes = 0
    for n in grupos.get(modo, modo):
        archivo = BASE / carpeta / f"0{n}.py"
        print(f"\nMisión 0{n} · {archivo.name}")
        if not archivo.is_file():
            print(f"Falta el archivo en viaje/{carpeta}.")
        elif all(comprobar(n, archivo, *caso) for caso in CASOS[n]):
            print(f"¡Señal recibida! Ejemplos superados → {len(CASOS[n])}")
            if n == "2":
                print("Ahora cambia solo voz. ¿Cambian ambas líneas? Esta prueba compara solo la salida.")
            continue
        print(f"Vuelve a viaje/clases/0{n}.md para abrir una pista.")
        pendientes += 1
    if pendientes == 0 and modo in ("parte1", "4"):
        print("¡Al aire! Sigue con viaje/ENTREGA.md.")
    if pendientes == 0 and modo in ("parte2", "8", "todos"):
        print("¡Viaje completo! Sigue con viaje/ENTREGA-2.md.")
    return int(pendientes > 0)


if __name__ == "__main__":
    sys.exit(main())
