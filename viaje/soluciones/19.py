def limpiar(texto):
    return texto.strip().lower()


def muelle(texto):
    plano = {"luna": "A", "marte": "B"}
    return plano.get(limpiar(texto), "Revisión")


print(muelle(input()))
