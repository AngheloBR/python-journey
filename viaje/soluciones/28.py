class Contador:
    def __init__(self, nombre):
        self.nombre = nombre
        self.total = 0

    def registrar(self):
        self.total += 1

    def resumen(self):
        return f"{self.nombre} {self.total}"


class Sala:
    def __init__(self):
        self.equipos = {"A": Contador("Luna"), "B": Contador("Sol")}

    def recibir(self, clave):
        equipo = self.equipos.get(clave)
        if equipo is not None:
            equipo.registrar()


sala = Sala()
for evento in input():
    sala.recibir(evento)
for clave in "AB":
    print(sala.equipos[clave].resumen())
