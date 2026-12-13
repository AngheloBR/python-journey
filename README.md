# Python Journey 2027

![Radio Órbita. Primera parte de Python Journey 2027](viaje/arte/radio.svg)

**Acaba de llegar una señal de la Luna.** La radio funciona, pero solo sabe decir «Pío». Hoy tú decides qué va a decir.

```python
voz = "Pío"
print("voz")
print(voz)
```

¿Qué aparecerá primero? Elige mentalmente una respuesta y ábrela.

<details><summary>Creo que dirá Pío dos veces</summary>

Casi. En `print("voz")` las comillas le piden a Python que copie las tres letras. Prueba a quitar esas comillas para que sí diga Pío dos veces.

</details>

<details><summary>Primero voz y después Pío</summary>

¡Señal recibida! Cuando ve `voz` sin comillas, Python busca el valor asociado a ese nombre. Acabas de leer tu primera variable.

</details>

**16 de 32 clases previstas · 50 %**  
[Aprender bucles desde la clase 09](viaje/clases/09.md) · [Organizar datos desde la clase 13](viaje/clases/13.md)

**¿Ya encendiste la radio?** [Empieza la segunda parte](viaje/clases/05.md) · [Juega a En busca de Pío](viaje/JUGAR.md)

## Elige cómo empezar

- **Estoy en el celular.** [Abre la primera clase](viaje/clases/01.md). Puedes resolver las preguntas aquí mismo, sin instalar nada.
- **Quiero jugar.** [Descarga la radio interactiva](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/radio.html) y abre `radio.html` en tu navegador. Si ves el código, usa «Guardar enlace como…» o descarga el ZIP. Es un simulador con cuatro misiones y funciona sin conexión.
- **Quiero escribir código.** [Prepara tu primera práctica](viaje/EMPEZAR.md). Solo necesitas Python 3.10 o posterior y un editor de texto.

## Parte 1 · Radio Órbita

| Parada | Tu misión | Idea nueva |
|---|---|---|
| [01 · ¿Me escuchan?](viaje/clases/01.md) | Encender la radio | `print()` |
| [02 · Un loro en cabina](viaje/clases/02.md) | Cambiar la voz | Variables |
| [03 · Alguien responde](viaje/clases/03.md) | Escuchar al público | `input()` |
| [04 · Salimos al aire](viaje/clases/04.md) | Crear tu transmisión | Cadenas con `f` |

[Prueba final en pareja o a tu ritmo](viaje/ENTREGA.md) · [Guía de instalación](docs/primeros-pasos.md)

## Parte 2 · En busca de Pío

[![Pío viaja entre dos mundos. Abre el juego.](viaje/arte/pio.svg)](viaje/JUGAR.md)

El loro de Radio Órbita salió de paseo. Una ruta y un sonido deciden cómo termina la historia. ¿Puedes encontrar los cuatro finales?

**[Jugar con pistas](viaje/JUGAR.md)** · [Proyecto final](viaje/clases/08.md) · [Inventar un quinto final](viaje/ENTREGA-2.md)

| Parada | Tu misión | Idea nueva |
|---|---|---|
| [05 · El mensaje secreto](viaje/clases/05.md) | Contestar a una señal | `==`, `if` y sangría |
| [06 · La luz del hangar](viaje/clases/06.md) | Elegir si despegar | `else` |
| [07 · Dos planetas y una escala](viaje/clases/07.md) | Seleccionar un destino | `elif` |
| [08 · En busca de Pío](viaje/clases/08.md) | Crear una aventura con cuatro finales | Condiciones anidadas |

Para comprobar solo esta parte, ejecuta `python3 viaje/probar.py parte2`. [Cómo preparar el curso](viaje/EMPEZAR.md).

## Parte 3 · Fábrica de robots

[![Fábrica de robots](viaje/arte/fabrica.svg)](viaje/ENTREGA-3.md)

Numera los robots, observa cómo se agota su batería y clasifica las piezas que llegan por la cinta.

[Descargar el simulador](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/fabrica.html) · [Jugar desde GitHub y hacer la entrega](viaje/ENTREGA-3.md)

| Parada | Aprenderás |
|---|---|
| [09 · La cinta transportadora](viaje/clases/09.md) | `for` y texto |
| [10 · ¿Dónde está el robot cero?](viaje/clases/10.md) | `range` e `int` |
| [11 · La batería de Pío](viaje/clases/11.md) | `while` y condiciones de salida |
| [12 · Proyecto · La fábrica de robots](viaje/clases/12.md) | Contadores y decisiones |

Comprueba tus cuatro programas con `python3 viaje/probar.py parte3`.

## Parte 4 · Estación de envíos

[![Estación de envíos](viaje/arte/estacion.svg)](viaje/ENTREGA-4.md)

Guarda tres pedidos y reparte las cajas. ¿Qué pasará si dos van al mismo lugar?

[Descargar el simulador](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/estacion.html) · [Jugar desde GitHub y hacer la entrega](viaje/ENTREGA-4.md)

| Parada | Aprenderás |
|---|---|
| [13 · Una mochila con memoria](viaje/clases/13.md) | Listas e índices |
| [14 · Dos datos, un billete](viaje/clases/14.md) | Tuplas y desempaquetado |
| [15 · El plano de los muelles](viaje/clases/15.md) | Diccionarios y `get` |
| [16 · Proyecto · Estación de envíos](viaje/clases/16.md) | Colecciones y bucles |

Comprueba tus cuatro programas con `python3 viaje/probar.py parte4`.

El [curso anterior](https://github.com/AngheloBR/python-journey/tree/8417e2a03db3a7969c10c6c6b31588824caebc6c) sigue disponible. Los materiales de 2027 viven en `viaje/`.

[AngheloBR](https://github.com/AngheloBR) · [Licencia](LICENSE)
