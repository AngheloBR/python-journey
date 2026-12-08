# Intermedio · Guarda y recupera tus notas

En la práctica básica, la lista de notas vive en la memoria del programa. Ahora vas a guardarla en un archivo para que otro programa pueda leerla aunque hayas cerrado el primero. [Práctica básica](01-promedio-de-notas.md)

Crea una carpeta de práctica vacía y abre la terminal dentro de ella. Guarda allí los archivos de esta guía. Ejecuta cada script con el comando que corresponda a tu equipo.

| Sistema | Guardar | Leer |
| --- | --- | --- |
| Windows, en PowerShell | `py -3 .\guardar_notas.py` | `py -3 .\leer_notas.py` |
| macOS o Linux | `python3 guardar_notas.py` | `python3 leer_notas.py` |

## 1. Convierte la lista en texto

Crea `guardar_notas.py` y escribe este código. `import json` da acceso a las herramientas de Python para trabajar con JSON, un formato de texto que representa datos. `json.dumps()` convierte tu lista en ese formato.

```python
import json

notas = [12, 16]
texto = json.dumps(notas)
print(texto)
print(type(texto))
```

Sale `[12, 16]` y luego `<class 'str'>`. Los corchetes conservan la forma de la lista en el texto.

## 2. Guarda el texto en un archivo

Reemplaza el contenido de `guardar_notas.py` por este bloque. `Path` representa la ruta del archivo. `write_text()` guarda el texto en esa ruta y reemplaza el contenido anterior si el archivo ya existe. UTF-8 indica cómo se guardarán los caracteres.

```python
import json
from pathlib import Path

notas = [12, 16]
ruta = Path("notas_practica.json")
ruta.write_text(json.dumps(notas), encoding="utf-8")
print("Notas guardadas.")
```

Ejecuta el script y abre `notas_practica.json` en tu editor. Debe contener `[12, 16]`.

## 3. Recupera la lista en otro programa

Crea un archivo llamado `leer_notas.py`. `read_text()` lee el texto y `json.loads()` lo interpreta como datos de Python. Abre una terminal en la misma carpeta de práctica si cerraste la anterior.

```python
import json
from pathlib import Path

ruta = Path("notas_practica.json")
texto = ruta.read_text(encoding="utf-8")
notas = json.loads(texto)
print(notas)
print(type(notas))
```

Ahora sale `[12, 16]` y luego `<class 'list'>`. Ya puedes usar `len(notas)` o pasarlas a la función del nivel básico.

## 4. Da un mensaje cuando algo falle

Tu archivo podría faltar o contener texto incompleto. Reemplaza el lector por este bloque. Dentro de `try` van las operaciones que podrían fallar. Cada `except` atiende un error específico. El `else` se ejecuta si las operaciones del `try` terminan bien.

```python
import json
from pathlib import Path

ruta = Path("notas_practica.json")

try:
    texto = ruta.read_text(encoding="utf-8")
    notas = json.loads(texto)
except FileNotFoundError:
    print("Primero guarda tus notas.")
except json.JSONDecodeError:
    print("Revisa el contenido del archivo de notas.")
else:
    print(f"Notas recuperadas: {len(notas)}")
```

Con los datos de la práctica debe aparecer `Notas recuperadas: 2`. Renombra temporalmente el archivo JSON y vuelve a ejecutar el lector para ver el primer error. Devuélvele el nombre original, deja solo un corchete `[` dentro y ejecuta otra vez. Debe salir el segundo mensaje y el corchete debe seguir en el archivo. Ejecuta el programa de guardado para recuperar el ejemplo.

## Comprueba que lo entendiste

Agrega `20` a la lista en `guardar_notas.py`. Predice cuántas notas mostrará el lector antes y después de ejecutar el programa de guardado.

<details>
<summary>Ver resultados esperados</summary>

Antes de guardar otra vez, el lector muestra 2 notas porque todavía está leyendo el archivo anterior. Después de guardar, muestra 3.

</details>

Usa este patrón para guardar los registros completos de varios estudiantes y comprobar el resultado con pruebas. [Proyecto del gestor de estudiantes](../../proyectos/gestor-estudiantes/README.md) · [Roadmap intermedio](../roadmap/intermedio.md)
