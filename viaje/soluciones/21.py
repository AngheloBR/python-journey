nota = input()
with open("pio_notas.txt", "a", encoding="utf-8") as libreta:
    libreta.write(nota + "\n")

with open("pio_notas.txt", "r", encoding="utf-8") as libreta:
    for linea in libreta:
        print(linea, end="")
