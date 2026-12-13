class Contador:
    def __init__(self):
        self.total = 0

    def registrar(self):
        self.total = self.total + 1


visitas = Contador()
for evento in input():
    if evento == "R":
        visitas.registrar()
print(f"Visitas {visitas.total}")
