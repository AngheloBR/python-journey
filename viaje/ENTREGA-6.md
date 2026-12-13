[Mapa](../README.md) · [Primera clase de esta parte](clases/21.md) · [Proyecto](clases/24.md)

# Rescate de la bitácora

![Rescate de la bitácora](arte/bitacora.svg)

[Descargar bitacora.html](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/bitacora.html) · [Descargar todo el curso](https://github.com/AngheloBR/python-journey/archive/refs/heads/python-journey-2027.zip)

Abre el HTML en el navegador. Si aparece el código, guarda el enlace como archivo o extrae el ZIP y abre `viaje/bitacora.html`. El simulador funciona sin conexión. Las órdenes de terminal se ejecutan desde la carpeta del curso que contiene `viaje`.

## El caso de la maleta invisible

Pío encontró este texto en la cápsula.

```json
{"nombre": "Lía", "destino": "   "}
```

<details><summary>JSON inválido</summary>

Las llaves, las comillas y los separadores están completos. Un texto de tres espacios puede guardarse en JSON. ¿Qué queda cuando aplicas strip al destino?

</details>

<details><summary>Ficha incompleta</summary>

¡Eso es! La lectura funciona y después falla la revisión del destino. Si escribes Luna entre las comillas, obtienes el billete `Lía → Luna`.

</details>

## Laboratorio de rescate

En el simulador, elige **Falta una llave**. Prueba primero la ficha como está. Añade una sola `}` al final y vuelve a pulsar Auto. ¿Qué mensaje cambió? Después sustituye el texto por `[]`. Elige hasta qué etapa llegará antes de avanzar.

| Prueba | Pregunta para investigar |
|---|---|
| Sin archivo | ¿Puede llegar a leer el contenido? |
| Texto ilegible | ¿Se puede interpretar como UTF-8? |
| Falta una llave | ¿Qué símbolo permite terminar el objeto? |
| Ficha incompleta | ¿Hay algo que quede después de recortar espacios? |
| Es una carpeta | ¿Qué mensaje queda para otros errores del sistema? |
| Viaje válido | ¿Qué valores terminan en el billete? |

El editor trabaja con datos virtuales. **Cargar una ficha sana** restaura el ejemplo en la página. Para practicar con tus propios datos usa apodos inventados y JSON estándar de pocas líneas.

## Ensayo con archivos reales

Usa una copia de práctica que todavía no tenga `pio_viaje.json`. Si ya guardaste un viaje, conserva el archivo con otro nombre antes de empezar. Ejecuta una orden por vez.

```sh
python3 viaje/retos/24.py
python3 viaje/retos/23.py
python3 viaje/retos/24.py
python3 viaje/retos/23.py
python3 viaje/retos/24.py
```

En la primera ejecución del reto 23 escribe Pío y Luna en dos líneas. En la segunda escribe Sol y Marte. El reto 24 no pide entradas.

<details><summary>Comprobar las cinco respuestas</summary>

```text
Sin viaje
Viaje guardado
Pío → Luna
Ya existe
Pío → Luna
```

Si al final aparece Marte, revisa el modo de apertura de la clase 23. La primera cápsula debe seguir intacta.

</details>

- [ ] Conservo el primer viaje después de intentar guardar otro.
- [ ] Sé explicar la diferencia entre un archivo ausente y uno vacío.
- [ ] Reparé una ficha en el simulador sin mirar la solución.

Prueba esta parte con `python3 viaje/probar.py parte6`. Comprueba todas las clases con `python3 viaje/probar.py todos`.

[Volver al mapa](../README.md)

[Continuar con la sala de control →](clases/25.md)
