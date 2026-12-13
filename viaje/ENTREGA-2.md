[Mapa](../README.md) · [Juego](JUGAR.md) · [Proyecto 08](clases/08.md)

# Un mensaje para la tripulación

Pío volvió de viaje con una pregunta. «¿Cómo sabe la radio qué hacer si nadie le cuenta cuál es la respuesta correcta?». Tu tarea es enseñarle las reglas con ejemplos.

## Laboratorio de una sola diferencia

Antes de ejecutar el programa, copia esta tabla y completa la última columna. Cada fila es un intento nuevo. Escribe primero la ruta y pulsa Enter. Después escribe la señal y vuelve a pulsar Enter.

| Ruta | Señal | Mi predicción |
|---|---|---|
| luna | pio | … |
| luna | Pio | … |
| marte | Pio | … |
| marte | pio | … |
| saturno | pio | … |

```sh
python3 viaje/retos/08.py
```

<details><summary>Comparar mi mapa de decisiones</summary>

Los mensajes en orden son `Loro a bordo`, `Eco lunar`, `Radio marciana`, `Radio marciana` y `Regreso a base`. La señal cambia entre los dos viajes a Marte, pero el programa solo la compara si antes eligió la Luna.

</details>

## Tu propio planeta

Guarda una copia del proyecto en `viaje/retos/mi_planeta.py`. Inventa un destino y el texto de su final. Prueba que ese destino funciona y que siguen apareciendo los cuatro finales originales.

<details><summary>Pista de navegación</summary>

Busca el último `else`, el que está al margen izquierdo. Justo antes puedes colocar otro `elif` a la misma altura que el de Marte.

</details>

<details><summary>Ver un ejemplo de ampliación</summary>

```python
ruta = input()
senal = input()
if ruta == "luna":
    if senal == "pio":
        print("Loro a bordo")
    else:
        print("Eco lunar")
elif ruta == "marte":
    print("Radio marciana")
elif ruta == "saturno":
    print("Patinaje en los anillos")
else:
    print("Regreso a base")
```

¿En cuál de los cinco viajes de la tabla cambia el mensaje? Solo en el último. Prueba otro destino desconocido para comprobar que la base aún responde.

</details>

## Antes de cerrar la cabina

- [ ] Sé explicar la diferencia entre `=` y `==`.
- [ ] Puedo señalar qué `else` corresponde a cada `if`.
- [ ] Encontré los cuatro finales y sé por qué cambiar la señal a veces no afecta al resultado.
- [ ] Comprobé los retos originales con `python3 viaje/probar.py parte2`.

El comprobador compara las salidas con ejemplos. Para revisar cómo llegaste a ellas, señala qué líneas se ejecutan en tu código para el viaje lunar. Tu planeta inventado se prueba aparte.

[Volver al inicio](../README.md)

[Continuar con la fábrica →](clases/09.md)
