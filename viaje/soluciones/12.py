cinta = input()
robots = 0
baterias = 0
revision = 0
for pieza in cinta:
    if pieza == "R":
        robots = robots + 1
    elif pieza == "B":
        baterias = baterias + 1
    else:
        revision = revision + 1
print(f"Robots {robots}")
print(f"Baterías {baterias}")
print(f"Revisión {revision}")
