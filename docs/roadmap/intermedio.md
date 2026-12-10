# Python intermedio

**Objetivo.** Organizar un programa en módulos, conservar los datos entre ejecuciones y comprobar su comportamiento con pruebas automatizadas.

**Punto de partida.** Debes poder escribir funciones con parámetros y retorno, usar listas y diccionarios y completar el gestor de notas en memoria. [Roadmap básico](basico.md)

Para empezar, guarda la lista de notas de la práctica básica en un archivo JSON y recupérala en otro programa. [Primera práctica intermedia](../practicas/02-guardar-notas.md)

Esta ruta combina lecciones existentes con trabajo nuevo sobre organización del código y pruebas.

| Módulo | Qué se practica | Cómo comprobarlo |
| --- | --- | --- |
| 1. Módulos y entorno de trabajo | Imports, `if __name__ == "__main__"`, `venv`, `python -m pip` y el depurador. | Separa la lógica del menú e importa una función sin abrir el menú. Comprueba qué intérprete está activo. [Módulos y venv](../../08_modulos/01_temario/01_modulos.py) · [Depuración](../../08_modulos/01_temario/03_depuracion.py) |
| 2. Archivos y datos | `pathlib`, archivos UTF-8, `with`, JSON y CSV. | Carga un CSV de ejemplo, calcula un resumen y escribe el resultado en JSON. [Lecciones](../../06_archivos/01_temario/) · [pathlib](../../06_archivos/01_temario/01_leer_escribir.py) · [CSV de ejemplo](../../06_archivos/datos/estudiantes.csv) |
| 3. Excepciones y validación | Errores de usuario, archivos ausentes, formatos inválidos y manejo de excepciones específicas. | Distingue entre un primer arranque sin archivo y un archivo JSON dañado. Comprueba que el archivo dañado se conserva. [Lecciones](../../07_excepciones/01_temario/) |
| 4. Modelado | Clases, composición, `dataclass`, anotaciones básicas y comprensiones sencillas. | Separa el registro del estudiante de la presentación en consola y comprueba que puedes probar los cálculos de notas sin usar `input()`. [Lecciones de POO](../../05_poo/01_temario/) · [`dataclass`](../../05_poo/01_temario/01_clases_y_objetos.py) · [Comprensiones](../../09_avanzado/01_temario/01_comprehensions.py) · [Anotaciones de tipos](../../09_avanzado/01_temario/05_anotaciones_de_tipos.py) |
| 5. Pruebas automatizadas | `unittest`, tablas de casos, directorios temporales y regresiones. | Escribe una prueba de cálculo, una de persistencia en un directorio temporal y una de error. Ejecuta todas desde un solo comando: `python3 -m unittest discover -s tests -v` (Windows: `py -3 -m unittest discover -s tests -v`). [Pruebas con unittest](../../08_modulos/01_temario/02_pruebas_con_unittest.py) |

## Proyecto de cierre · Gestor de estudiantes con JSON

Empieza por registrar a un estudiante y consultar su registro. Luego agrega notas enteras de 0 a 20, conserva los datos en JSON y comprueba el resultado con pruebas automáticas. La guía incluye ejercicios y soluciones para construir los módulos desde una carpeta vacía. [Construye el gestor paso a paso](../../proyectos/gestor-estudiantes/README.md)

| Caso de prueba | Resultado esperado |
| --- | --- |
| Registrar a Ana con notas 12 y 16 y reiniciar | El programa recupera el registro y calcula 14.00. |
| Agregar texto o una nota fuera del rango | La entrada se rechaza y el archivo anterior se conserva. |
| Consultar a un estudiante sin notas | Se muestra como pendiente de evaluación. |
| Iniciar sin archivo de datos | El programa comienza con una colección vacía. |
| Iniciar con JSON mal formado | Se informa qué archivo necesita atención y se conserva su contenido. |
| Ejecutar las pruebas desde una copia limpia | Las pruebas crean sus propios datos y terminan con éxito. |

**Listo para avanzar cuando** puedas explicar por qué el menú, las reglas y los archivos se prueban por separado, y puedas corregir un fallo añadiendo una prueba que lo detecte. [Roadmap avanzado](avanzado.md)
