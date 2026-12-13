"""Comprueba ejercicios de Radio Órbita. Usa únicamente código de confianza."""
from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent
CASOS = {
    "1": [("", "Radio Órbita\n¿Me escuchan?")],
    "2": [("", "Pío\nPío")],
    "3": [(x + "\n", x) for x in ("Sol Azul", "007", "  Río  ", "", "Ñandú")],
    "4": [(a + "\n" + b + "\n", f"{a}, rumbo a {b}!") for a, b in
          [("Sol Azul", "Marte"), ("007", "Mar de Cristal"), ("Lía", "Perú"), ("Eco", "Luna")]],
}
PISTAS = {
    "1": "Prueba una llamada a print por línea. Revisa la Ó y los signos.",
    "2": "Muestra voz sin comillas dos veces y deja Pío como valor inicial.",
    "3": "Usa input() sin pregunta. Conserva incluso los espacios.",
    "4": "Lee primero el apodo y luego el destino. Revisa la f y la coma.",
}
ERRORES = {"NameError": "¿El nombre está escrito igual que cuando lo creaste?",
           "SyntaxError": "Revisa las parejas de comillas y paréntesis.",
           "EOFError": "Pediste más respuestas de las que tiene esta misión.",
           "IndentationError": "En esta parte empieza cada línea al margen izquierdo."}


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
    if modo not in (*CASOS, "todos", "referencia"):
        print("Elige 1, 2, 3, 4, todos o referencia. Ejemplo → python3 viaje/probar.py 1")
        return 2
    carpeta = "soluciones" if modo == "referencia" else "retos"
    pendientes = 0
    for n in ([modo] if modo in CASOS else CASOS):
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
    if pendientes == 0 and modo in ("todos", "4"):
        print("¡Al aire! Sigue con viaje/ENTREGA.md.")
    return int(pendientes > 0)


if __name__ == "__main__":
    sys.exit(main())
