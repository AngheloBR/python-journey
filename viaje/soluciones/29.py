def porcentaje(parte, total):
    if total <= 0 or parte < 0 or parte > total:
        return None
    return parte * 100 // total


usado = int(input())
total = int(input())
valor = porcentaje(usado, total)
if valor is None:
    print("?")
else:
    print(f"{valor}%")
