[Mapa](../README.md) · [Primera clase de la parte](clases/09.md) · [Proyecto](clases/12.md)

# Fábrica de robots

![Fábrica de robots](arte/fabrica.svg)

[Descargar fabrica.html](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/fabrica.html) · [Descargar el curso en ZIP](https://github.com/AngheloBR/python-journey/archive/refs/heads/python-journey-2027.zip)

Abre el archivo HTML en tu navegador. Si aparece el código, guarda el enlace como archivo o extrae el ZIP y abre `viaje/fabrica.html`. Funciona sin conexión. Es una simulación del programa de referencia. Para probar tu propio código usa Python.

## Juega con Pío desde el celular

La cinta trae `BRRr`. Solo R y B mayúsculas están etiquetadas correctamente. ¿Qué informe entregarías?

<details><summary>Tres robots y una batería</summary>

Casi. La última r está en minúscula. La máquina la envía a revisión. Tapa esa letra y vuelve a contar las otras tres.

</details>

<details><summary>Dos robots, una batería y una pieza en revisión</summary>

¡Pedido completo! Si cambias la última r por una B, ¿qué contadores se moverán? Ganarás una batería y quedará vacía la caja de revisión.

</details>

## Tres experimentos con la fábrica

1. En **Numerar** elige 3. Predice el último número y pulsa Avanzar hasta el final. ¿Por qué la pantalla muestra 3 aunque el límite sea 4?
2. En **Batería** empieza en cero. Avanza un paso. ¿Qué mensaje ves aunque no haya energía?
3. En **Clasificar** escribe `R B`, con un espacio. Responde el minirreto antes de pulsar Auto. Retrocede hasta encontrar la vuelta que procesó el espacio.

<details><summary>Revisar mi cuaderno</summary>

El límite de range queda fuera. Con cero carga aparece Recargar. En `R B` la segunda vuelta manda el espacio a revisión. Las tres cajas tienen una pieza cada una.

</details>

## El pedido sorpresa

Ejecuta tu versión y escribe `BB?RRB`. Luego compárala con el simulador.

```sh
python3 viaje/retos/12.py
python3 viaje/probar.py parte3
```

- [ ] Expliqué por qué hay seis vueltas y tres líneas de salida.
- [ ] La suma de mis tres contadores da seis.
- [ ] Puedo predecir qué pasa si la cinta llega vacía.

**Reto creativo.** En una copia llamada `mi_fabrica.py`, añade una caja para antenas con la letra A. Coloca su `elif` antes del `else`. Prueba `RA?B`. Cada caja debería recibir una pieza.

[Ir a la estación de envíos →](clases/13.md)
