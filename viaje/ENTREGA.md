[Mapa](../README.md) · [Volver al proyecto](clases/04.md)

# El estreno de Radio Órbita

**Reto sin mirar la solución.** Pídele a alguien un apodo y un destino inventados. También puedes escribirlos en dos papelitos y sacarlos al azar. Evita usar datos personales.

1. Predice el mensaje completo en papel, incluidos la coma y los espacios.
2. Ejecuta `python3 viaje/retos/04.py`. Escribe un dato por línea y pulsa Enter después de cada uno.
3. Repite la prueba con `Luna Azul` y `Mar de Cristal`. ¿Se conserva cada nombre completo?
4. Ejecuta `python3 viaje/probar.py parte1` para comprobar las cuatro prácticas.

<details><summary>Escuchar la transmisión de ejemplo</summary>

```text
Luna Azul, rumbo a Mar de Cristal!
```

Cada llamada a `input()` lee una línea entera. Los espacios entre palabras se conservan.

</details>

## Una versión para otra persona

Guarda una **copia** de tu reto como `viaje/retos/mi_radio.py`. Ahora puedes añadir preguntas visibles dentro de cada `input()` sin cambiar el ejercicio que comprueban las pruebas. Inventa un tercer dato, como el nombre de una mascota, e inclúyelo en el mensaje. ¿Puedes cambiar de mascota sin editar el programa?

<details><summary>Si necesitas una idea</summary>

```python
apodo = input("¿Quién viaja? ")
destino = input("¿Adónde vamos? ")
mascota = input("¿Cómo se llama tu mascota? ")
print(f"{apodo} y {mascota} viajan a {destino}.")
```

Prueba a pulsar Enter sin escribir el destino. Python recibe texto vacío. ¿Qué te gustaría que hiciera tu radio en ese caso? Esa pregunta abre la siguiente parte.

</details>

Ya puedes explicar qué parte del mensaje eligió quien programó la radio y qué parte llegó del teclado. Si aún se mezclan, vuelve a [la clase de las comillas](clases/02.md).

[Continuar con la segunda parte →](clases/05.md) · [Jugar a En busca de Pío](JUGAR.md)
