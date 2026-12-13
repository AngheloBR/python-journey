[Inicio](../README.md) · [Clase 05](clases/05.md) · [Proyecto 08](clases/08.md)

# En busca de Pío

![Pío, el loro de Radio Órbita, entre la Luna y Marte](arte/pio.svg)

**Tu misión es encontrar al loro y descubrir los otros tres finales.** Cada intento te enseña algo, incluso cuando el loro sigue perdido.

[Descargar el juego](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/pio.html) · [Descargar la edición completa](https://github.com/AngheloBR/python-journey/archive/refs/heads/python-journey-2027.zip)

Abre `pio.html` con tu navegador. Si el enlace muestra código, guarda el archivo con la extensión `.html` o extrae el ZIP y abre `viaje/pio.html`. El juego funciona sin conexión. Es una simulación del [programa del proyecto](soluciones/08.py). Puedes ejecutar la versión real con Python desde la [clase 08](clases/08.md).

## Tu primer intento

1. Elige `luna` y `pio`. Predice qué imprimirá el programa. Si dudas, pide una pista.
2. Al acertar, pulsa **Seguir línea por línea**. El amarillo señala la instrucción actual. El verde marca las anteriores.
3. Pulsa **Probar otro viaje** y cambia solo `pio` por `Pio`. Busca la primera línea donde cambia la decisión.
4. Para conseguir los otros dos finales, cambia de destino. Abre **Probar otras palabras** si quieres inventar una ruta.

Los finales se guardan mientras la pestaña siga abierta. Puedes repetir cualquier viaje sin perder lo que ya descubriste.

## Juega aquí mismo sin descargar nada

Vas a la Luna y transmites `Pio`. El receptor busca exactamente `pio`.

<details><summary>Creo que Pío sube a la cápsula</summary>

Casi. Python distingue P de p. Cambia solo la primera letra de la señal a minúscula para que el loro te reconozca.

</details>

<details><summary>Creo que vuelve el eco</summary>

¡Acertaste! La ruta lleva a la Luna, pero el sonido no coincide. Ahora prueba a explicar qué pasaría si cambiaras la ruta a Marte.

</details>

<details><summary>Creo que vuelvo a la base</summary>

El destino luna ya fue aceptado. Dentro de esa rama solo hay dos finales posibles. Vuelve a comparar las dos señales letra por letra.

</details>

[Siguiente desafío · Un mensaje para la tripulación](ENTREGA-2.md)
