texto = input()
try:
    cantidad = int(texto)
except ValueError:
    print("Escribe un entero")
else:
    if cantidad < 0:
        print("Cantidad negativa")
    else:
        print(f"Pasajes {cantidad}")
