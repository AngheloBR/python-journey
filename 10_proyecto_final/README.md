# Gestor de estudiantes histórico

`proyecto_final.py` es el primer gestor de estudiantes de Python Journey. Reúne el menú, las clases y la lectura y escritura de `estudiantes.json` en un solo archivo.

Para seguir el curso actual, elige el proyecto de tu nivel. Cada guía te lleva desde un archivo vacío hasta una solución verificable.

| Nivel | Proyecto de cierre |
| --- | --- |
| Básico | [Gestor de notas en memoria](../proyectos/gestor-notas/README.md) |
| Intermedio | [Gestor de estudiantes con JSON](../proyectos/gestor-estudiantes/README.md) |
| Avanzado | [Reportes de notas con CSV y SQLite](../proyectos/reportes-notas/README.md) |

El gestor histórico busca `estudiantes.json` en la carpeta desde la que lo ejecutas. Si el archivo no se puede cargar, el programa indica el error y se cierra antes de abrir el menú. Así puedes revisar el archivo sin perder sus datos. [Código histórico](proyecto_final.py)
