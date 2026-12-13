class Pico:
    def __init__(self):
        self.maximo = None

    def observar(self, valor):
        if self.maximo is None or valor > self.maximo:
            self.maximo = valor


pico = Pico()
for dato in input().split():
    pico.observar(int(dato))
if pico.maximo is None:
    print("Sin datos")
else:
    print(f"Pico {pico.maximo}%")
