from rutas import muelle


def pase(nombre, destino):
    puerta = muelle(destino)
    return f"{nombre} → {puerta}"


for turno in range(2):
    nombre = input()
    destino = input()
    print(pase(nombre, destino))
