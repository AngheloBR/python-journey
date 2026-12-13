import sys


def porcentaje(parte, total):
    if total <= 0 or parte < 0 or parte > total:
        return None
    return parte * 100 // total


def memoria(texto):
    datos = {}
    for linea in texto.splitlines():
        campos = linea.split()
        if not campos or campos[0] not in ("MemTotal:", "MemAvailable:"):
            continue
        if len(campos) != 3 or campos[2] != "kB" or campos[0] in datos:
            return None
        if not campos[1].isascii() or not campos[1].isdecimal() or len(campos[1]) > 18:
            return None
        datos[campos[0]] = int(campos[1])
    if len(datos) != 2:
        return None
    return porcentaje(datos["MemAvailable:"], datos["MemTotal:"])


lineas = []
for linea in sys.stdin:
    if not linea.strip():
        break
    lineas.append(linea)
valor = memoria("".join(lineas))
print("?" if valor is None else f"{valor}%")
