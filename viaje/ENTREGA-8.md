[Mapa](../README.md) · [Primera clase de esta parte](clases/29.md) · [Proyecto](clases/32.md)

# Monitor Linux

![Monitor Linux](arte/monitor.svg)

[Descargar monitor.html](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/monitor.html) · [Descargar todo el curso](https://github.com/AngheloBR/python-journey/archive/refs/heads/python-journey-2027.zip)

Abre el HTML en el navegador. Si aparece el código, guarda el enlace como archivo o extrae el ZIP y abre `viaje/monitor.html`. El simulador funciona sin conexión. Las órdenes de terminal se ejecutan desde la carpeta del curso que contiene `viaje`.

## Tu turno de guardia

El disco de Luna marca 89 % de uso. No llegó la lectura de memoria. El aviso de disco empieza en 80 y la alerta en 90. Una alerta confirmada tiene prioridad sobre un dato ausente. Un dato ausente tiene prioridad sobre un aviso.

<details><summary>Creo que debo anotar AVISO</summary>

El disco sí está en la zona de aviso, pero falta confirmar la RAM. Pide otra medición. Imagina ahora que el disco sube un punto. ¿Qué regla queda primera?

</details>

<details><summary>Anoto PENDIENTE</summary>

¡Correcto! Conservas el 89 y reconoces la incógnita. Cuando el disco llega a 90 ya puedes confirmar ALERTA aunque la RAM siga sin responder.

</details>

En el simulador elige **RAM desconocida**, mueve el disco de 89 a 90 y pulsa **Avanzar**. Después recupera la RAM y prueba 79 de disco con 21 de RAM. Cambia solo la RAM a 20. ¿Qué condición acaba de activarse?

## Primera ronda · Practicar en cualquier equipo

Usa Python 3.10 o posterior. Desde la carpeta que contiene `viaje`, prueba el programa de referencia. En Windows puedes sustituir `python3` por `py -3`.

```sh
python3 viaje/soluciones/32.py --demo --muestras 4
```

```text
OK | Disco usado 42% | RAM disponible 55%
AVISO | Disco usado 82% | RAM disponible 50%
PENDIENTE | Disco usado ? | RAM disponible 50%
ALERTA | Disco usado 94% | RAM disponible ?
```

Para inventar otra prueba ejecuta `python3 viaje/soluciones/32.py --ficha`. Escribe 85, pulsa Enter, escribe `?` y pulsa Enter otra vez. La primera línea siempre representa disco ocupado y la segunda RAM disponible. Usa enteros del 0 al 100 o el signo de interrogación.

## Segunda ronda · Tu laptop Linux o una VM Debian

El programa solo consulta la raíz local y `/proc/meminfo`. No abre puertos, no cambia servicios ni requiere sudo. Para medir una máquina virtual, ejecuta el programa **dentro de ella**. Para medir Fedora, ejecútalo en Fedora. No hace falta conectar ambas máquinas.

```sh
python3 viaje/soluciones/32.py --local --muestras 3
```

Se hacen tres lecturas, con dos segundos de espera entre ellas. Puedes pedir de una a diez muestras. Para terminar antes pulsa Ctrl+C. El programa se detiene al agotar las muestras. Es un monitor local de práctica y no conserva un historial por sí solo.

| Resultado | Siguiente comprobación |
|---|---|
| OK | Guarda una lectura de referencia y anota qué tareas estaban activas. |
| AVISO | Compara varias muestras y mira qué cifra se acerca al límite. |
| PENDIENTE | Localiza la interrogación y repite la consulta correspondiente. |
| ALERTA | Identifica la cifra crítica y comprueba si se mantiene. Evita borrar archivos o reiniciar servicios por una sola muestra. |

Para revisar las fuentes directamente en Linux puedes usar estas consultas.

```sh
df -h /
grep -E '^(MemTotal|MemAvailable):' /proc/meminfo
```

El cálculo del curso usa bytes ocupados sobre el total, multiplicados por cien y redondeados hacia abajo. Es posible que `df` muestre otra cifra. La memoria disponible es una estimación. Si usas un contenedor, revisa sus límites por separado. El monitor no comprueba servicios ni permite deducir por sí solo que un servidor remoto esté operativo.

## Tercera ronda · Deja un registro

En Bash, desde una carpeta de práctica, añade tres muestras JSON a un archivo local. El operador `>>` agrega líneas al final y crea el archivo si falta. Usa un nombre nuevo si ya tienes un archivo con ese nombre.

```bash
python3 viaje/soluciones/32.py --local --json --muestras 3 >> guardia-pio.jsonl
```

Cada línea contiene un objeto JSON independiente. Abre el archivo en tu editor. Una medida desconocida aparece como `null`. El estado está en el campo `estado`. El código de salida 0 indica que el informe se generó, incluso cuando contiene una alerta.

**Reto creativo.** En una copia del proyecto, añade la hora de cada lectura con `datetime`. Antes de programar decide si te interesa la hora de tu laptop o la hora UTC. Documenta la decisión junto a tu ejemplo.

## Tu entrega de fin de curso

- [ ] Ejecuté mi versión con `python3 viaje/retos/32.py --demo --muestras 4`.
- [ ] Conservo `sensores.py` al lado de `32.py` y sé explicar qué devuelve cada función.
- [ ] Reproduje una alerta de disco y otra de memoria mediante fichas ficticias.
- [ ] Puedo explicar la diferencia entre 0 y un dato desconocido.
- [ ] Guardé una muestra de ejemplo y una frase sobre qué revisaría después.
- [ ] Comprobé mis ejercicios con `python3 viaje/probar.py todos`.

Si llegaste con una radio que solo decía Pío, ya puedes entregar una herramienta de terminal con opciones, lecturas reales, clases y exportación de datos. Vuelve a tu primer programa y escribe una frase sobre lo que ahora harías diferente.

[Mapa del curso](../README.md) · [Código del monitor](soluciones/32.py) · [Sensores](soluciones/sensores.py) · [Biblioteca de Python](https://docs.python.org/es/3/library/shutil.html#shutil.disk_usage) · [Memoria en Linux](https://man7.org/linux/man-pages/man5/proc_meminfo.5.html)
