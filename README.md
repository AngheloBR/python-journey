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

**Edición completa · 32 clases · 8 proyectos · 8 simuladores**

[Conocer las clases de Python](viaje/clases/25.md) · [Jugar con el monitor](viaje/ENTREGA-8.md) · [Construir el proyecto final](viaje/clases/32.md)

[Crear funciones desde la clase 17](viaje/clases/17.md) · [Trabajar con archivos desde la clase 21](viaje/clases/21.md)

[Aprender bucles desde la clase 09](viaje/clases/09.md) · [Organizar datos desde la clase 13](viaje/clases/13.md)

**¿Ya encendiste la radio?** [Empieza la segunda parte](viaje/clases/05.md) · [Juega a En busca de Pío](viaje/JUGAR.md)

## Elige cómo empezar

Si recién llegas, basta con una clase. En cada una puedes hacer una predicción, abrir dos pistas y comparar tu intento con una solución explicada. Los HTML simulan los programas sin conexión. Los archivos `.py` sirven para escribir y ejecutar Python real.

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

## Parte 5 · Agencia de viajes

[![Agencia de viajes](viaje/arte/agencia.svg)](viaje/ENTREGA-5.md)

Atiende dos pasajeros y sigue una llamada de función desde el mostrador hasta el plano de rutas.

[Descargar el simulador](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/agencia.html) · [Jugar en GitHub y hacer la entrega](viaje/ENTREGA-5.md)

| Parada | Aprenderás |
|---|---|
| [17 · El botón de bienvenida](viaje/clases/17.md) | `def`, parámetros y llamadas |
| [18 · Una etiqueta para llevar](viaje/clases/18.md) | `return` y valores reutilizables |
| [19 · El traductor de destinos](viaje/clases/19.md) | Composición de funciones |
| [20 · Proyecto · Agencia de viajes](viaje/clases/20.md) | Módulos e importaciones |

Comprueba tus prácticas con `python3 viaje/probar.py parte5`.

## Parte 6 · Rescate de la bitácora

[![Rescate de la bitácora](viaje/arte/bitacora.svg)](viaje/ENTREGA-6.md)

Guarda tu viaje y aprende a distinguir un archivo ausente, un JSON roto y una ficha incompleta.

[Descargar el simulador](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/bitacora.html) · [Jugar en GitHub y hacer la entrega](viaje/ENTREGA-6.md)

| Parada | Aprenderás |
|---|---|
| [21 · La libreta que recuerda](viaje/clases/21.md) | Archivos de texto y `with` |
| [22 · El número que se disfrazó](viaje/clases/22.md) | `try`, `except` y `else` |
| [23 · Una cápsula de datos](viaje/clases/23.md) | Guardar JSON sin sobrescribir |
| [24 · Proyecto · Rescate de la bitácora](viaje/clases/24.md) | Recuperar y validar datos |

Comprueba tus prácticas con `python3 viaje/probar.py parte6`.

## Parte 7 · Sala de control

[![Sala de control](viaje/arte/sala.svg)](viaje/ENTREGA-7.md)

Dos servidores comparten una sala. Sigue cada evento hasta el objeto que lo registra.

[Descargar el simulador](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/sala.html) · [Jugar en GitHub y hacer la entrega](viaje/ENTREGA-7.md)

| Parada | Aprenderás |
|---|---|
| [25 · Dos servidores y un molde](viaje/clases/25.md) | Clases, instancias y atributos |
| [26 · El contador de visitas](viaje/clases/26.md) | Métodos y estado |
| [27 · El turno más ocupado](viaje/clases/27.md) | Máximos y datos ausentes |
| [28 · Proyecto · Sala de control](viaje/clases/28.md) | Composición de objetos |

Comprueba tus prácticas con `python3 viaje/probar.py parte7`.

## Parte 8 · Monitor Linux

[![Monitor Linux](viaje/arte/monitor.svg)](viaje/ENTREGA-8.md)

Practica con porcentajes inventados y luego consulta el disco y la RAM de tu propio Linux.

[Descargar el simulador](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/monitor.html) · [Jugar en GitHub y hacer la entrega](viaje/ENTREGA-8.md)

| Parada | Aprenderás |
|---|---|
| [29 · Una regla para medir discos](viaje/clases/29.md) | Porcentajes y uso del disco |
| [30 · La memoria que aún puedes usar](viaje/clases/30.md) | Lectura de /proc/meminfo |
| [31 · El semáforo de la guardia](viaje/clases/31.md) | Decisiones con datos incompletos |
| [32 · Proyecto final · Monitor Linux](viaje/clases/32.md) | Automatización, CLI y JSON |

Comprueba tus prácticas con `python3 viaje/probar.py parte8`.

El [curso anterior](https://github.com/AngheloBR/python-journey/tree/8417e2a03db3a7969c10c6c6b31588824caebc6c) sigue disponible. Los materiales de 2027 viven en `viaje/`.

[AngheloBR](https://github.com/AngheloBR) · [Licencia](LICENSE)
