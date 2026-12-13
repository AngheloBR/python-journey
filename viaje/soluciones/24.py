import json


def billete(ficha):
    if not isinstance(ficha, dict):
        return "Ficha incompleta"
    nombre = ficha.get("nombre")
    destino = ficha.get("destino")
    if not isinstance(nombre, str) or not isinstance(destino, str):
        return "Ficha incompleta"
    if not nombre.strip() or not destino.strip():
        return "Ficha incompleta"
    return f"{nombre.strip()} → {destino.strip()}"


try:
    with open("pio_viaje.json", "r", encoding="utf-8") as archivo:
        ficha = json.load(archivo)
except FileNotFoundError:
    print("Sin viaje")
except UnicodeDecodeError:
    print("Texto ilegible")
except json.JSONDecodeError:
    print("JSON inválido")
except OSError:
    print("No se pudo leer")
else:
    print(billete(ficha))
