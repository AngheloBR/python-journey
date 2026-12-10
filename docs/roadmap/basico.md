# Python básico

**Objetivo.** Escribir y ejecutar un programa de consola que lea datos, tome decisiones y use funciones para producir un resultado verificable.

**Punto de partida.** Puedes empezar sin experiencia previa. Primero ejecuta la lección de variables en tu equipo. [Primeros pasos](../primeros-pasos.md)

Primero escribe un programa corto para comprobar que puedes crear un archivo, ejecutarlo y cambiar el resultado con tus propios datos. Luego calcula el promedio de una lista de notas en pasos pequeños. [Primera práctica](../../01_fundamentos/02_ejercicios/00_primera_practica.md) · [Práctica de promedio](../practicas/01-promedio-de-notas.md)

Esta ruta define el contenido de la primera entrega. Los enlaces llevan al material que ya existe.

| Módulo | Qué se practica | Cómo comprobarlo |
| --- | --- | --- |
| 1. Fundamentos | Variables, `str`, `int`, `float`, `bool`, operadores, `print()`, `input()`, conversiones, índices y métodos de texto (`strip`, `lower`). | Pide dos precios, calcula el total y muéstralo con dos decimales. Predice la salida antes de ejecutarlo. [Lecciones](../../01_fundamentos/01_temario/) · [Texto](../../01_fundamentos/01_temario/05_metodos_de_texto.py) |
| 2. Control de flujo | Comparaciones, `if`, `for`, `while`, `break` y validación de entrada. Introduce `ValueError` al convertir números. | Pide una nota hasta que el usuario ingrese un número entero entre 0 y 20. Comprueba que rechaza texto y valores fuera del rango. [Lecciones](../../02_control_de_flujo/01_temario/) · [Validar entradas](../../02_control_de_flujo/01_temario/05_validar_entradas.py) |
| 3. Funciones | Parámetros, valores de retorno, alcance local y diferencia entre `return` y `print()`. | Crea una función que calcule un promedio y comprueba su resultado desde otra función. [Lecciones](../../03_funciones/01_temario/) |
| 4. Colecciones | Listas, diccionarios, tuplas y conjuntos. Elegir una estructura según la operación que necesitas. | Guarda notas por curso y usa un bucle para mostrar cuántas notas tiene cada uno. Explica por qué un diccionario ayuda a buscarlas. [Lecciones](../../04_estructuras_de_datos/01_temario/) |

Para estudiar cada módulo, ejecuta un ejemplo, modifica un dato y explica el resultado. Escribe tu solución al ejercicio antes de abrir la referencia. Cuando algo falle, anota qué esperabas, qué ocurrió y cómo lo comprobaste después de corregirlo.

## Proyecto de cierre · Gestor de notas en memoria

Construye un programa de consola que permita agregar notas enteras de **0 a 20** a un curso, listarlas, mostrar su promedio y salir con una opción del menú. Los datos viven en memoria durante la sesión. Separa los cálculos de las funciones que piden datos e imprimen el menú.

La guía del proyecto te lleva desde un archivo vacío hasta el menú completo, con ejercicios para intentar antes de abrir cada solución. [Construye el gestor paso a paso](../../proyectos/gestor-notas/README.md)

| Caso de prueba | Resultado esperado |
| --- | --- |
| Agregar 12 y 16 al mismo curso | Puedes listar las dos notas y consultar un promedio de 14.00. |
| Agregar notas a dos cursos | Cada curso conserva su propia lista. |
| Consultar un curso sin notas | Se muestra un mensaje claro y el menú sigue disponible. |
| Ingresar 0, 20, 21 o texto | Se aceptan 0 y 20. Se rechazan 21 y el texto. |
| Elegir salir | El programa termina limpiamente. |

**Listo para avanzar cuando** puedas implementar el menú desde un archivo vacío, explicar el papel de cada función y pasar los cinco casos. [Roadmap intermedio](intermedio.md)
