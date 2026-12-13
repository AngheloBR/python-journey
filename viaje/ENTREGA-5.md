[Mapa](../README.md) · [Primera clase de esta parte](clases/17.md) · [Proyecto](clases/20.md)

# Agencia de viajes

![Agencia de viajes](arte/agencia.svg)

[Descargar agencia.html](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/agencia.html) · [Descargar todo el curso](https://github.com/AngheloBR/python-journey/archive/refs/heads/python-journey-2027.zip)

Abre el HTML en el navegador. Si aparece el código, guarda el enlace como archivo o extrae el ZIP y abre `viaje/agencia.html`. El simulador funciona sin conexión. Las órdenes de terminal se ejecutan desde la carpeta del curso que contiene `viaje`.

## Dos pasajeros con prisa

Una pasajera escribe ` MARTE ` y otro pasajero escribe `Mar te`. El plano tiene luna en A y marte en B. La agencia recorta los espacios de los extremos y convierte las letras a minúsculas.

<details><summary>Creo que ambos irán a B</summary>

Fíjate en el segundo nombre. El espacio está en el medio. `strip()` deja ese espacio donde estaba, así que la segunda clave sigue teniendo seis caracteres.

</details>

<details><summary>La primera va a B y el segundo a Revisión</summary>

¡Exacto! Ahora cambia solo la segunda etiqueta a `mArTe`. Esta vez ambos pasajeros tienen la misma puerta.

</details>

## El viaje de una llamada

1. Introduce esos dos destinos en el simulador y responde el minirreto.
2. Pulsa **Avanzar** hasta que el código cambie de `20.py` a `rutas.py`. Anota el texto que entra en limpiar y el que devuelve.
3. Sigue hasta que aparezca un billete preparado. ¿En qué paso llega a la salida del programa?
4. Intercambia los destinos. Los nombres siguen en sus lugares. Predice las dos líneas y compruébalas con **Auto**.

<details><summary>¿Por qué hay un billete que aún no se ve en la salida?</summary>

`return` entrega el billete a quien llamó a pase. Cuando esa llamada termina, `print` recibe el texto y lo muestra. Son dos pasos separados.

</details>

## Tu entrega

Ejecuta estas órdenes de una en una. En la primera escribe cuatro líneas, por ejemplo Ana, LUNA, Pío y sol. En la segunda el comprobador responde por ti.

```sh
python3 viaje/retos/20.py
python3 viaje/probar.py parte5
```

- [ ] Puedo distinguir qué función calcula la puerta y cuál prepara el mensaje.
- [ ] En `rutas.py` solo tengo las definiciones de limpiar y muelle.
- [ ] Conseguí dos billetes sin repetir el plano.

**Reto extra.** Copia los dos archivos en una nueva carpeta de práctica. Agrega `"saturno": "C"` al plano de la copia y reinicia el programa. ¿Puedes aceptar ` SATURNO ` sin tocar el mostrador?

[Continuar con la bitácora →](clases/21.md)
