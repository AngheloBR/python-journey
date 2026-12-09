# Primeros pasos con Python Journey

Vas a instalar Python, abrir el repositorio y ejecutar tu primer archivo `.py`. Puedes hacerlo desde la terminal de Windows, macOS o Linux.

## 1. Instala Python

El material actual pide Python 3.11 o superior. Python 3.10 dejó de recibir actualizaciones de seguridad el 1 de octubre de 2026. Si estás instalando Python por primera vez, elige la versión estable más reciente desde la página oficial. [Descargas de Python](https://www.python.org/downloads/)

### Windows

Instala Python desde la página oficial. En una ventana nueva de **PowerShell**, comprueba la versión instalada.

```powershell
py -3 --version
```

También puedes usar `python --version` si ese es el comando que reconoce tu instalación. En ese caso, usa `python` para ejecutar los ejemplos de la guía. [Guía de Python para Windows](https://docs.python.org/3/using/windows.html)

### macOS

Instala Python con el instalador de macOS de la página oficial. En **Terminal**, comprueba la versión instalada.

```bash
python3 --version
```

[Guía de Python para macOS](https://docs.python.org/3/using/mac.html)

### Linux

Abre la terminal y comprueba si ya tienes una versión compatible.

```bash
python3 --version
```

Si el comando falta o muestra una versión anterior a 3.11, consulta la documentación de tu distribución para instalar una versión compatible con su gestor de paquetes. En Ubuntu o Debian que ofrezcan una versión compatible, puedes instalar los paquetes `python3` y `python3-venv` con APT. [Guía de Python para Unix](https://docs.python.org/3/using/unix.html)

## 2. Descarga el curso

En GitHub, elige **Code → Download ZIP**, descomprime el archivo y abre la carpeta que contiene `README.md` y `01_fundamentos`. Si ya usas Git, también puedes clonar el repositorio y entrar a la carpeta desde la terminal.

```bash
git clone https://github.com/AngheloBR/python-journey.git
cd python-journey
```

## 3. Escoge un editor y abre la carpeta

Usa el editor que te resulte cómodo. Los comandos del curso también funcionan desde una terminal independiente.

- **VS Code** funciona en Windows, macOS y Linux. Instala la extensión **Python** de Microsoft y abre la carpeta del curso con **File → Open Folder**. En la paleta de comandos, elige **Python: Select Interpreter** y selecciona la versión que instalaste. Para escribir comandos desde el editor, abre **Terminal → New Terminal**. [Descargar VS Code](https://code.visualstudio.com/download) · [Extensión Python de Microsoft](https://marketplace.visualstudio.com/items?itemName=ms-python.python)
- **Thonny** es una opción sencilla para empezar. Abre un archivo `.py` con **File → Open** y ejecútalo con **F5**. La salida aparece en el panel **Shell**. Para seguir los comandos de esta guía, usa PowerShell o la terminal de tu sistema. [Descargar Thonny](https://thonny.org/)
- **Tu editor habitual** también sirve. Guarda los archivos con la extensión `.py` y usa PowerShell, Terminal de macOS o la terminal de tu distribución. Abre la terminal en la carpeta del curso para ejecutar los comandos.

En `python3 archivo.py`, `python3` es el intérprete que ejecuta el archivo. Escribe ese comando en la terminal. Dentro de `archivo.py` va el código Python, como `print("Hola")`.

## 4. Ejecuta la primera lección

Si descargaste el ZIP, abre una terminal en la carpeta descomprimida que contiene `README.md`. Puedes comprobarlo con `Get-ChildItem` en PowerShell o con `ls` en macOS y Linux.

**Windows (PowerShell)**

```powershell
py -3 .\01_fundamentos\01_temario\01_variables.py
```

**macOS y Linux**

```bash
python3 01_fundamentos/01_temario/01_variables.py
```

Compara el inicio de tu salida con el ejemplo.

```text
Anghelo
21
1.75
True
```

Ahora abre `01_variables.py`, cambia el valor de `nombre` por el tuyo, guarda el archivo y ejecuta otra vez el mismo comando. Comprueba qué línea cambió. [Lección de variables](../01_fundamentos/01_temario/01_variables.py)

## 5. Escribe tu primer programa

Crea un archivo propio y trabaja en tres pasos. Primero imprime un saludo, luego calcula un total y por último pide los datos por teclado. Cada ejercicio trae una salida esperada para que puedas comprobarlo antes de abrir la solución. [Primera práctica guiada](../01_fundamentos/02_ejercicios/00_primera_practica.md)

## Si algo falla

| Mensaje o síntoma | Qué revisar |
| --- | --- |
| Python no se reconoce como comando | Abre una terminal nueva y repite el comando de versión de tu sistema. Comprueba que Python esté instalado. |
| Python muestra `can't open file` | Sitúate en la carpeta que contiene `README.md` y verifica que la ruta del ejemplo coincida con la del repositorio. |
| Aparece `>>>` | Estás en el intérprete interactivo. Escribe `exit()` y vuelve a correr el comando completo en la terminal. |
| VS Code usa otra versión | Selecciona el intérprete correcto con **Python: Select Interpreter**, abre una terminal nueva y verifica otra vez la versión. |

El nivel básico usa la biblioteca estándar de Python. Cuando pases al nivel intermedio aprenderás a crear un entorno virtual para aislar las dependencias de un proyecto. [Roadmap básico](roadmap/basico.md)
