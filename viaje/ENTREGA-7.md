[Mapa](../README.md) · [Primera clase de esta parte](clases/25.md) · [Proyecto](clases/28.md)

# Sala de control

![Sala de control](arte/sala.svg)

[Descargar sala.html](https://raw.githubusercontent.com/AngheloBR/python-journey/python-journey-2027/viaje/sala.html) · [Descargar todo el curso](https://github.com/AngheloBR/python-journey/archive/refs/heads/python-journey-2027.zip)

Abre el HTML en el navegador. Si aparece el código, guarda el enlace como archivo o extrae el ZIP y abre `viaje/sala.html`. El simulador funciona sin conexión. Las órdenes de terminal se ejecutan desde la carpeta del curso que contiene `viaje`.

## El loro que quiso contar

La cinta trae `A?BBA`. Luna recibe A y Sol recibe B. Cualquier otro carácter se ignora.

<details><summary>Luna recibe dos visitas y Sol recibe tres</summary>

¿A quién le entregaste el signo de pregunta? La sala busca una clave y no la encuentra. En esa vuelta ambos marcadores se quedan donde estaban.

</details>

<details><summary>Empate a dos</summary>

¡Exacto! Cinco vueltas, cuatro visitas y un intento de Pío por hacerse pasar por servidor.

</details>

## Experimenta con la sala

1. En el simulador pulsa **Vaciar** y agrega dos A, una B y un signo de pregunta.
2. Predice la cuenta de Luna. Avanza hasta la B y retrocede un paso. Observa qué atributo cambió.
3. Pulsa Auto y compara la salida con el programa de Python. En la primera orden escribe `AAB?` y pulsa Enter.

```sh
python3 viaje/retos/28.py
python3 viaje/probar.py parte7
```

**Un cambio de diseño.** Guarda una copia de tu reto y registra un tercer servidor llamado Nube con clave C. Agrega esa clave al recorrido que imprime los resultados. Con `CCBA?` deberías ver Luna 1, Sol 1 y Nube 2.

- [ ] Distingo una clase de una instancia.
- [ ] Puedo cambiar un marcador sin modificar el otro.
- [ ] Sé por qué un evento desconocido no cuenta como visita.

[Empezar el monitor Linux →](clases/29.md)
