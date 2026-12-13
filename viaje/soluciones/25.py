class Servidor:
    def __init__(self, nombre):
        self.nombre = nombre


primero = Servidor(input())
segundo = Servidor(input())
print(f"Equipo {primero.nombre}")
print(f"Equipo {segundo.nombre}")
