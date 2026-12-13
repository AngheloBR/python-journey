import json

nombre = input()
destino = input()
ficha = {"nombre": nombre, "destino": destino}
try:
    with open("pio_viaje.json", "x", encoding="utf-8") as archivo:
        json.dump(ficha, archivo, ensure_ascii=False)
except FileExistsError:
    print("Ya existe")
else:
    print("Viaje guardado")
