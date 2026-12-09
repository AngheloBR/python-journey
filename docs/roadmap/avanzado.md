# Python avanzado

**Objetivo.** Construir, empaquetar y verificar una herramienta de línea de comandos que procese archivos, guarde resultados y se pueda instalar en un entorno limpio.

**Punto de partida.** Debes saber dividir un programa en módulos, validar datos de entrada, manejar excepciones y escribir pruebas automatizadas. [Roadmap intermedio](intermedio.md)

Para empezar, usa las mismas notas en un archivo CSV. Leerás una fila a la vez y harás el cálculo sin guardar toda la tabla en una lista. [Primera práctica avanzada](../practicas/03-leer-notas-csv.md)

Esta ruta amplía las lecciones de generadores, decoradores, gestores de contexto y anotaciones de tipos con empaquetado, persistencia y pruebas de integración.

| Módulo | Qué se practica | Cómo comprobarlo |
| --- | --- | --- |
| 1. Iteración y recursos | Iterables, iteradores, generadores, iteración perezosa y gestores de contexto. | Lee un CSV fila por fila y genera un resumen sin cargar el archivo completo en una lista. [Generadores](../../09_avanzado/01_temario/03_generadores.py) · [Gestores de contexto](../../09_avanzado/01_temario/04_gestores_de_contexto.py) |
| 2. Diseño de interfaces | Anotaciones de tipos, contratos de funciones, composición y decoradores con `functools.wraps`. | Separa el procesamiento de la entrada y la salida. Compara cuándo una función directa y cuándo un decorador facilitan la lectura. [Decoradores](../../09_avanzado/01_temario/02_decoradores.py) · [Anotaciones de tipos](../../09_avanzado/01_temario/05_anotaciones_de_tipos.py) |
| 3. Persistencia y consistencia | SQLite con `sqlite3`, consultas parametrizadas, restricciones y transacciones. | Importa un archivo con una fila inválida y comprueba que la base de datos conserva su estado anterior. |
| 4. CLI y empaquetado | `argparse`, códigos de salida, `pyproject.toml` y punto de entrada. | Instala el paquete en un entorno limpio y ejecuta su ayuda y un subcomando desde fuera del repositorio. |
| 5. Verificación y entrega | Pruebas unitarias y de integración, archivos de ejemplo y documentación de instalación. | Prueba los flujos de éxito y error con datos temporales, y repite las instrucciones de instalación en un entorno limpio. |

## Proyecto de cierre · CLI de reportes de notas

Construye un comando `notas` que importe un CSV con las columnas `registro_id`, `estudiante`, `curso` y `nota`, guarde las notas en SQLite y genere un resumen por curso. Incluye los subcomandos `importar` y `resumen`. La salida normal se escribe en stdout y los errores en stderr. Usa datos ficticios para los ejemplos.

La guía recorre el lector, las transacciones, el reporte, la instalación y las pruebas. Puedes ejecutar la herramienta publicada y construir tu propia versión con los ejercicios. [Proyecto paso a paso](../../proyectos/reportes-notas/README.md)

| Caso de prueba | Resultado esperado |
| --- | --- |
| Instalar el paquete y ejecutar `notas --help` | La ayuda está disponible fuera de la carpeta del código. |
| Importar dos notas válidas de 12 y 16 para un curso | El resumen muestra dos registros y un promedio de 14.00. |
| Volver a importar el mismo CSV | Los identificadores idénticos no duplican registros. |
| Importar un identificador existente con datos distintos | Se indica el conflicto y la importación se revierte. |
| Importar una fila con una nota inválida | El comando termina con un código distinto de cero, indica la fila y conserva el estado previo. |
| Ejecutar las pruebas de integración | Cada prueba usa su propia base temporal. |

**Nivel completado cuando** otra persona puede instalar la herramienta desde una copia limpia, reproducir el ejemplo del README y entender el comportamiento ante un error sin abrir el código fuente.
