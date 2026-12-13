import argparse
import json
import time
from sensores import local


class Lectura:
    def __init__(self, disco, ram):
        self.disco = disco
        self.ram = ram

    def estado(self):
        if self.disco is not None and self.disco >= 90:
            return "ALERTA"
        if self.ram is not None and self.ram <= 10:
            return "ALERTA"
        if self.disco is None or self.ram is None:
            return "PENDIENTE"
        if self.disco >= 80 or self.ram <= 20:
            return "AVISO"
        return "OK"


def mostrar(valor):
    return "?" if valor is None else f"{valor}%"


def informe(lectura, como_json):
    estado = lectura.estado()
    if como_json:
        return json.dumps({"estado": estado, "disco": lectura.disco, "ram": lectura.ram})
    return (f"{estado} | Disco usado {mostrar(lectura.disco)}"
            f" | RAM disponible {mostrar(lectura.ram)}")


def principal():
    parser = argparse.ArgumentParser(description="Monitor de aula de Radio Órbita")
    modos = parser.add_mutually_exclusive_group()
    modos.add_argument("--demo", action="store_true", help="usar ejemplos de clase (predeterminado)")
    modos.add_argument("--local", action="store_true", help="consultar este equipo Linux")
    modos.add_argument("--ficha", action="store_true", help="leer dos líneas como en el reto 31")
    parser.add_argument("--muestras", type=int, choices=range(1, 11), default=1,
                        help="número de lecturas, de 1 a 10")
    parser.add_argument("--json", action="store_true", help="un objeto JSON por línea")
    opciones = parser.parse_args()
    ejemplos = [(42, 55), (82, 50), (None, 50), (94, None)]
    for i in range(opciones.muestras):
        if opciones.local:
            if i > 0:
                time.sleep(2)
            disco, ram = local()
        elif opciones.ficha:
            try:
                disco = leer(input())
                ram = leer(input())
            except (ValueError, EOFError):
                parser.error("Se esperan dos líneas por muestra con enteros de 0 a 100 o ?")
        else:
            disco, ram = ejemplos[i % len(ejemplos)]
        print(informe(Lectura(disco, ram), opciones.json), flush=True)


def leer(texto):
    if texto == "?":
        return None
    if not texto.isascii() or not texto.isdecimal() or not 0 <= int(texto) <= 100:
        raise ValueError("Porcentaje inválido")
    return int(texto)


if __name__ == "__main__":
    principal()
