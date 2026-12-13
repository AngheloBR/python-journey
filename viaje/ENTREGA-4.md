[Mapa](../README.md) · [Primera clase de la parte](clases/13.md) · [Proyecto](clases/16.md)

# Estación de envíos

![Estación de envíos](arte/estacion.svg)

[Descargar estacion.html](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/estacion.html) · [Descargar el curso en ZIP](https://github.com/AngheloBR/python-journey/archive/refs/heads/python-journey-2027.zip)

Abre el archivo HTML en tu navegador. Si aparece el código, guarda el enlace como archivo o extrae el ZIP y abre `viaje/estacion.html`. Funciona sin conexión. Es una simulación del programa de referencia. Para probar tu propio código usa Python.

## Juega desde el celular

Pío tiene tres billetes, en orden. Los destinos son `luna`, `marte` y `luna`. El plano asigna A a luna y B a marte. ¿Qué llega al muelle A?

<details><summary>Solo la caja 3 porque la última luna reemplaza a la primera</summary>

Eso podría pasar si guardaras los números usando el destino como clave de un diccionario. Aquí cada pedido ocupa una posición independiente en la lista. Mira otra vez los números de caja.

</details>

<details><summary>Las cajas 1 y 3</summary>

¡Correcto! Hay una sola entrada para luna en el plano y dos billetes que la consultan. El plano se puede usar tantas veces como haga falta.

</details>

## La etiqueta borrada

1. En el simulador escribe `luna`, `marte` y `luna`. Avanza tres veces. Revisa la lista antes de enviar nada.
2. Continúa hasta el último paso. Anota los números que van a cada muelle.
3. Borra el contenido de la segunda casilla. La simulación vuelve al inicio. Predice el nuevo resultado y pulsa Auto.

<details><summary>¿Se perdió alguna caja?</summary>

Ninguna. Las cajas 1 y 3 llegan a A. La 2 conserva su número y va a Revisión porque su etiqueta vacía no está en el plano.

</details>

## Una entrega en dos versiones

Ejecuta tu programa y pulsa Enter después de cada destino. Para repetir la prueba de la etiqueta borrada, pulsa Enter sin escribir nada en la segunda línea.

```sh
python3 viaje/retos/16.py
python3 viaje/probar.py parte4
```

- [ ] Puedo mostrar dónde se forma la lista y dónde se abre cada tupla.
- [ ] Expliqué qué clave se busca en el diccionario.
- [ ] Conservé el número de las tres cajas con una etiqueta vacía.

**Reto creativo.** Guarda una copia como `mi_estacion.py` y agrega `"saturno": "C"` al diccionario. Prueba saturno, luna y saturno. Si necesitas cambiar el bucle, revisa primero si todavía tienes los tres billetes.

Has llegado a la mitad del plan. Para revisar todas las clases publicadas ejecuta `python3 viaje/probar.py todos`. Guarda un ejemplo que te sorprendió y explica qué aprendiste de él.

[Volver al mapa](../README.md)

[Continuar con la agencia de viajes →](clases/17.md)
