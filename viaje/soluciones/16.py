muelles = {"luna": "A", "marte": "B"}
envios = []
for numero in range(1, 4):
    ruta = input()
    envios.append((numero, ruta))
for numero, ruta in envios:
    puerta = muelles.get(ruta, "Revisión")
    print(f"Caja {numero} → {puerta}")
