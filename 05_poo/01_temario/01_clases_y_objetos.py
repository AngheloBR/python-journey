# ══════════════════════════════════════════════════════════════
#  Python Journey — by AngheloBR
#  Módulo 05: POO
#  Tema 01: Clases y objetos
# ══════════════════════════════════════════════════════════════


# ─────────────────────────────────────────
#  ¿Qué es la POO?
# ─────────────────────────────────────────
# La Programación Orientada a Objetos organiza el código
# en clases — plantillas que definen atributos y comportamientos.
# Un objeto es una instancia de una clase.
#
# Analogía:
#   Clase  → plano de una casa
#   Objeto → la casa construida con ese plano


# ─────────────────────────────────────────
#  Definir una clase
# ─────────────────────────────────────────
class Persona:
    pass   # clase vacía por ahora

# Crear objetos (instancias)
p1 = Persona()
p2 = Persona()

print(type(p1))   # <class '__main__.Persona'>


# ─────────────────────────────────────────
#  __init__ — el constructor
# ─────────────────────────────────────────
# Se ejecuta automáticamente al crear un objeto.
# Define los atributos iniciales.

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre   # atributo de instancia
        self.edad = edad

p1 = Persona("Ana", 20)
p2 = Persona("Luis", 25)

print(p1.nombre)   # Ana
print(p2.edad)     # 25


# ─────────────────────────────────────────
#  Métodos — funciones de la clase
# ─────────────────────────────────────────
# Los métodos reciben self como primer parámetro.
# self hace referencia al objeto que llama el método.

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def saludar(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años.")

    def es_mayor_de_edad(self):
        return self.edad >= 18

p = Persona("Ana", 20)
p.saludar()                      # Hola, soy Ana y tengo 20 años.
print(p.es_mayor_de_edad())      # True


# ─────────────────────────────────────────
#  Modificar atributos
# ─────────────────────────────────────────
p = Persona("Luis", 17)
print(p.edad)    # 17

p.edad = 18
print(p.edad)    # 18

p.saludar()      # Hola, soy Luis y tengo 18 años.


# ─────────────────────────────────────────
#  __str__ — representación en texto
# ─────────────────────────────────────────
# Define qué se muestra cuando haces print(objeto).

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def __str__(self):
        return f"Persona({self.nombre}, {self.edad})"

p = Persona("Ana", 20)
print(p)   # Persona(Ana, 20)


# ─────────────────────────────────────────
#  __repr__ — representación para programadores
# ─────────────────────────────────────────
# __str__ es para el usuario (print). __repr__ es para depurar:
# se usa en la consola interactiva y al imprimir listas de objetos.
# Si solo defines uno, define __repr__.

class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Punto(x={self.x}, y={self.y})"

print([Punto(1, 2), Punto(3, 4)])   # [Punto(x=1, y=2), Punto(x=3, y=4)]


# ─────────────────────────────────────────
#  Atributos de clase
# ─────────────────────────────────────────
# Compartidos por todas las instancias de la clase.

class Contador:
    total = 0   # atributo de clase

    def __init__(self, nombre):
        self.nombre = nombre
        Contador.total += 1

c1 = Contador("uno")
c2 = Contador("dos")
c3 = Contador("tres")

print(Contador.total)   # 3


# ─────────────────────────────────────────
#  @classmethod y @staticmethod
# ─────────────────────────────────────────
# @classmethod recibe la clase (cls) en vez del objeto.
#   Se usa para "constructores alternativos".
# @staticmethod no recibe ni self ni cls: es una función
#   normal que vive dentro de la clase porque está relacionada.

class Fecha:
    def __init__(self, dia, mes, anio):
        self.dia = dia
        self.mes = mes
        self.anio = anio

    @classmethod
    def desde_texto(cls, texto):          # "15/01/2025"
        dia, mes, anio = (int(parte) for parte in texto.split("/"))
        return cls(dia, mes, anio)

    @staticmethod
    def es_bisiesto(anio):
        return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)

f = Fecha.desde_texto("15/01/2025")
print(f.dia, f.mes, f.anio)        # 15 1 2025
print(Fecha.es_bisiesto(2024))     # True


# ─────────────────────────────────────────
#  @dataclass — clases de datos sin repetir código
# ─────────────────────────────────────────
# Cuando una clase sobre todo guarda datos, @dataclass escribe
# por ti __init__, __repr__ y __eq__ a partir de las anotaciones.
# field(default_factory=list) da a cada objeto su PROPIA lista.

from dataclasses import dataclass, field

@dataclass
class Alumno:
    nombre: str
    notas: list[int] = field(default_factory=list)

    def promedio(self):
        return sum(self.notas) / len(self.notas) if self.notas else None

ana = Alumno("Ana", [12, 16])
print(ana)                          # Alumno(nombre='Ana', notas=[12, 16])
print(ana.promedio())               # 14.0
print(ana == Alumno("Ana", [12, 16]))  # True


# ─────────────────────────────────────────
#  Ejemplo completo
# ─────────────────────────────────────────
class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def esta_disponible(self):
        return self.stock > 0

    def vender(self, cantidad):
        if cantidad <= self.stock:
            self.stock -= cantidad
            print(f"Vendidos {cantidad} unidades de {self.nombre}.")
        else:
            print("Stock insuficiente.")

    def __str__(self):
        return f"{self.nombre} — S/. {self.precio} | Stock: {self.stock}"


laptop = Producto("Laptop", 2500, 5)
print(laptop)                  # Laptop — S/. 2500 | Stock: 5
print(laptop.esta_disponible()) # True
laptop.vender(2)               # Vendidos 2 unidades de Laptop.
print(laptop)                  # Laptop — S/. 2500 | Stock: 3


# ─────────────────────────────────────────
#  Resumen rápido
# ─────────────────────────────────────────
#   class Nombre:           → define una clase
#   def __init__(self, ...) → constructor
#   self.atributo = valor   → atributo de instancia
#   def metodo(self):       → método
#   def __str__(self):      → representación en texto
#   def __repr__(self):     → representación para depurar
#   Clase.atributo          → atributo de clase
#   @classmethod / @staticmethod → métodos de clase / estáticos
#   @dataclass              → genera __init__, __repr__ y __eq__
#   objeto = Clase(args)    → crear instancia
