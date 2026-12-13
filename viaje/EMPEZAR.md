[Inicio](../README.md) · [Primera clase →](clases/01.md)

# Tu primer minuto en la cabina

1. [Descarga esta edición en ZIP](https://github.com/AngheloBR/python-journey/archive/refs/heads/main.zip) y **extráela**. Abre en VS Code la carpeta que contiene `viaje` y el README.
2. En el menú **Terminal → Nueva terminal**, abre el lugar donde darás órdenes a tu computadora. En Linux o macOS escribe `python3 --version`. En Windows prueba `py -3 --version`. Pulsa Enter.
3. Si aparece Python 3.10 o superior, ya puedes empezar. Si falta Python, sigue los pasos de instalación de abajo. En Windows sustituye `python3` por `py -3` en las órdenes del curso.

## Si te falta Python

- **Fedora**. En la terminal ejecuta `sudo dnf install python3`.
- **Debian o Ubuntu**. Ejecuta `sudo apt update` y después `sudo apt install python3`.
- **Windows o macOS**. Descarga Python 3 desde [python.org](https://www.python.org/downloads/), abre el instalador y sigue sus pasos.

Abre una terminal nueva y repite la comprobación de versión del paso 2. Si tu sistema ofrece una versión anterior a 3.10, usa un entorno con una versión compatible. Mientras tanto, puedes [jugar sin instalar Python](JUGAR.md).

## Enciende la radio

Abre `viaje/retos/01.py`. Verás una línea que empieza por `#`. Es una nota para ti y puedes dejarla allí. Debajo escribe esto y guarda con Ctrl+S o Cmd+S.

```python
print("Hola, Luna")
```

En la terminal ejecuta la siguiente orden. El archivo contiene las instrucciones en Python y la terminal sirve para decirle a Python qué archivo abrir.

```sh
python3 viaje/retos/01.py
```

Si aparece `Hola, Luna`, cambia Luna por otro nombre, guarda y ejecuta otra vez. Después [entra a la clase 01](clases/01.md) para descubrir el mensaje que pide el primer reto.

## Cuando algo se atasca

| Lo que ves | Qué probar |
|---|---|
| `>>>` | Estás dentro de Python. Escribe `exit()` y pulsa Enter para volver a la terminal. |
| `can't open file` | Abre la terminal en la carpeta que contiene `viaje`. Comprueba que el archivo termine en `.py`. |
| Aparece el mensaje anterior | Guarda el archivo que editaste y vuelve a ejecutarlo. |
| El cursor parpadea en la clase 03 o 04 | Escribe una respuesta y pulsa Enter. Tu radio está escuchando. |

## Comprueba tu trabajo

```sh
python3 viaje/probar.py 1
```

El comprobador ejecuta tu ejercicio en otro proceso con tus permisos, le envía respuestas ficticias y compara lo que imprime. Solo usa archivos de confianza. Hay tres segundos por ejemplo. Mira la primera diferencia, cambia una cosa y vuelve a intentarlo. Para probar los cuatro retos usa `python3 viaje/probar.py parte1`. Para comprobar los ejemplos incluidos usa `python3 viaje/probar.py referencia`. Tus archivos se conservan.

## Segunda parte

[Continúa desde la clase 05](clases/05.md). Para revisar solo la segunda parte usa `python3 viaje/probar.py parte2`. Para revisar las 32 prácticas juntas usa `python3 viaje/probar.py todos`. Los ejercicios comparan texto exacto. Puedes repetirlos sin perder tus archivos.

## Partes 3 y 4

[Bucles desde la clase 09](clases/09.md) · [Colecciones desde la clase 13](clases/13.md)

Los archivos del 01 al 09 llevan un cero al principio. El comprobador recibe el número sin ese cero. Prueba las órdenes de una en una.

```sh
python3 viaje/retos/09.py
python3 viaje/probar.py 9
python3 viaje/probar.py parte3
python3 viaje/probar.py parte4
```

En las clases 10 y 11 escribe un entero del 0 al 6. En las clases 13 y 16 hay que pulsar Enter tres veces, una por respuesta. Un programa que espera una línea puede no mostrar ninguna pregunta.

Si tu bucle sigue escribiendo sin parar, pulsa Ctrl+C en la terminal. Busca qué cambia en cada vuelta. El comprobador corta los casos que tardan más de tres segundos. Compara las entradas y salidas de ejemplo. Para revisar la técnica que elegiste, abre la solución al terminar cada reto.

## Partes 5 y 6

[Funciones y módulos](clases/17.md) · [Archivos y excepciones](clases/21.md)

En la clase 20 guarda `rutas.py` junto a `20.py` en `viaje/retos`. El comprobador compara las salidas. Abre también tu código para revisar si reutilizaste las funciones pedidas.

Para trabajar con archivos, abre una copia del curso en una carpeta de práctica. Desde la terminal en esa carpeta, los ejemplos crean `pio_prueba.txt`, `pio_notas.txt` y `pio_viaje.json`. La libreta agrega líneas. La cápsula se crea una sola vez y se vuelve a leer en el proyecto 24. Para conservar tus ensayos, puedes cambiar el nombre de la cápsula antes de crear otra.

```sh
python3 viaje/probar.py parte5
python3 viaje/probar.py parte6
python3 viaje/probar.py todos
```

El comprobador prepara cada ejemplo en una carpeta temporal distinta. Los retos de archivos usan nombres relativos a esa carpeta y se comprueba también el contenido que dejan allí. Si ejecutas tu programa directamente se usa la carpeta actual de la terminal. El comprobador sigue ejecutando tu código con tus permisos. Usa solo ejercicios de confianza.

## Partes 7 y 8

[Objetos en la sala de control](clases/25.md) · [Monitor Linux](clases/29.md) · [Entrega final](ENTREGA-8.md)

| Si quieres… | Usa estos archivos |
|---|---|
| Resolver los retos | Edita `viaje/retos/01.py` a `32.py` en tu copia. Los comentarios iniciales son pistas. |
| Comparar el resultado | Abre el número correspondiente en `viaje/soluciones/`. |
| Usar módulos | En el reto 20 completa `rutas.py`. Para el 32 ya tienes `sensores.py`. Déjalos junto a sus ejercicios. |
| Comprobar el progreso | Usa `viaje/probar.py` desde la terminal. |

```sh
python3 viaje/probar.py parte7
python3 viaje/probar.py parte8
python3 viaje/probar.py todos
```

El comprobador contrasta resultados de ejemplo. Algunas soluciones distintas pueden dar las mismas salidas. Para practicar el diseño, explica también qué objeto guarda el estado, qué método lo cambia y qué función obtiene los datos. Las pruebas del monitor usan entradas de práctica para que el resultado no dependa de la carga de tu máquina.
