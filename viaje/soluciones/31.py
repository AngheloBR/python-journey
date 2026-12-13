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


def convertir(texto):
    if texto == "?":
        return None
    return int(texto)


lectura = Lectura(convertir(input()), convertir(input()))
print(lectura.estado())
