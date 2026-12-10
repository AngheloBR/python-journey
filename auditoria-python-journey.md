# Auditoría de Python Journey

**Fecha:** 10 de diciembre de 2026
**Rama:** `claude/trusting-noether-mvj89k` (6 commits sobre `8417e2a`, todavía sin subir a GitHub)
**Alcance:** temarios 01–09, ejercicios y soluciones, documentación (README, roadmaps, prácticas) y los tres proyectos de cierre.

---

## 1. Resumen

| | Antes | Después |
|---|---|---|
| Valoración general | 7/10 | 8,5/10 |
| Errores comprobados en código y salidas | 18 | 0 conocidos |
| Lecciones que los roadmaps prometían y no existían | 6 | 0 |
| Pruebas automatizadas de los proyectos | 19 | 22 (todas pasan) |
| Versión mínima de Python | 3.10 (sin soporte desde el 01-10-2026) | 3.11 |

**Conclusión:** los tres proyectos de cierre ya eran técnicamente sólidos. El problema principal era la escalera de aprendizaje: los proyectos usaban conceptos que ninguna lección enseñaba antes, y varios temarios antiguos tenían salidas o explicaciones incorrectas.

---

## 2. Cómo se hizo

1. **Revisión de código, solo lectura.** Leí los 9 temarios, los 3 proyectos y la documentación.
2. **Verificación automática.** Ejecuté todos los `.py`, comparé cada `print()` con su comentario `# salida`, comprobé todos los enlaces Markdown, pasé `ruff` y `mypy`, y corrí las suites de pruebas.
3. **Consulta de fuentes oficiales.** Confirmé el estado de las versiones de Python en devguide.python.org.
4. **Tres testers simulados** (Sonnet 5.5, esfuerzo medio): novato, intermedio y avanzado. Cada uno siguió su nivel en el orden del curso, escribió sus soluciones antes de mirar las de referencia y construyó su proyecto desde cero en una carpeta temporal. Verifiqué sus hallazgos antes de aplicar nada.
5. **Correcciones** en commits pequeños, probados después de cada cambio.

---

## 3. Errores encontrados y corregidos

### Código y salidas incorrectas

| Archivo | Problema | Corrección |
|---|---|---|
| `proyectos/reportes-notas/.../lectura_csv.py` | `int()` aceptaba `1_6` como 16, además de `+16` y `１６` | Solo acepta dígitos ASCII; prueba de regresión añadida |
| `proyectos/reportes-notas/.../cli.py` | `--base carpeta_inexistente/x.db resumen` decía «Todavía no hay notas.» con código 0 | Informa qué carpeta falta y termina con código 1 |
| `proyectos/reportes-notas/.../cli.py` | Un CSV en latin-1 daba `'utf-8' codec can't decode…` | Mensaje claro: «guárdalo como CSV UTF-8»; 2 pruebas nuevas |
| `09_avanzado/03_soluciones/02_decoradores.py` | Sin `@wraps`, aunque el temario dice «úsalo siempre» | `@wraps` en los 4 decoradores |
| ídem | `calcular_area(base=-2, altura=3)` devolvía `-6`: no validaba los argumentos por nombre | Valida `args` y `kwargs` |
| ídem | `@repetir` perdía el valor devuelto | Devuelve el último resultado |
| `09_avanzado/03_soluciones/03_generadores.py` | `tomar()` lanzaba `RuntimeError` si el generador tenía menos de `n` valores | Reescrita con `for`/`break` |
| `09_avanzado/01_temario/01_comprehensions.py` | Decía «sin espacios», pero el set incluía `' '` | Filtra el espacio |
| `05_poo/01_temario/03_polimorfismo.py` | `Vector == 5` lanzaba `AttributeError` | `__eq__` devuelve `NotImplemented` |
| `07_excepciones/01_temario/01_excepciones.py` | El ejemplo de `finally` nunca cerraba el archivo | Cierra el archivo en `finally` |
| `06_archivos/01_temario/01_leer_escribir.py` | Decía «usa siempre UTF-8», pero los ejemplos no lo usaban | `encoding="utf-8"` en todos los ejemplos |
| `04_estructuras_de_datos/01_temario/03_diccionarios.py` | Decía que los dict no tienen orden garantizado | Mantienen el orden de inserción desde Python 3.7 |
| `04_estructuras_de_datos/01_temario/04_sets.py` | Presentaba `list(set(x))` como si conservara el orden | Aviso y alternativa con `dict.fromkeys()` |
| `07_excepciones/03_soluciones/01_excepciones.py` | `KeyError` mostraba comillas dobles; el caso feliz dependía de otro módulo | `e.args[0]`; crea sus propios archivos de prueba |
| 28 enunciados | Remitían a `soluciones/…`, una carpeta que no existe | `03_soluciones/…` |

### Enunciados confusos

| Problema | Corrección |
|---|---|
| Año 2025 fijo para calcular la edad | Se pide también el año actual |
| «fiebre normal» para el rango 36–37,5 | «temperatura normal»; con 38 debe salir `False` |
| `saludar("Luis", "Buenos días")` → «Buenos días, Luis!» sin «¡» | Corregido |
| La suma de precios imprimía `62.699999999999996` sin aviso | Se pide mostrarla con 2 decimales y se explica por qué |
| El CSV de ventas, con espacios tras las comas, daba `KeyError: 'ventas'` | CSV sin espacios; se menciona `skipinitialspace` |
| Escala de notas 0–100 en el módulo 02 y 0–20 en el resto | Todo el curso usa 0–20, con aprobado desde 13 |
| Moneda escrita como `S/.` y como `S/` | Símbolo oficial `S/` en todo el curso |
| La solución de POO devolvía `0` sin notas; el proyecto usa `None` | Usa `None` en ambos |
| La práctica 03 leía con `utf-8`, así que un CSV de Excel con BOM fallaba | Usa `utf-8-sig` y explica el motivo |
| La guía avanzada decía «nueve casos» y son 12 pruebas | Ya no da una cifra fija |

### Entorno y versiones

- Python 3.10 llegó a fin de soporte el 1 de octubre de 2026. El mínimo sube a 3.11 en el README, en la guía de primeros pasos y en `pyproject.toml`.
- El módulo 08 enseña `python -m pip`, el entorno `.venv`, el comando `Activate.ps1` de PowerShell (con la solución al error de `ExecutionPolicy`) y advierte de no llamar a un archivo propio `math.py`, `json.py`, etc.
- Los temarios de archivos indican desde qué carpeta ejecutarse, y `.gitignore` ignora los archivos de práctica que generan.

---

## 4. Lecciones nuevas

| Nivel | Lección | Por qué hacía falta |
|---|---|---|
| Básico | `01_fundamentos/01_temario/05_metodos_de_texto.py` | Los ejercicios de recursividad usan `s[-1]` y `s[1:-1]`, y el proyecto usa `.strip()` y `.lower()`, sin que se hubieran enseñado |
| Básico | `02_control_de_flujo/01_temario/05_validar_entradas.py` | El roadmap y el gestor de notas exigen `try/except ValueError`, que solo aparecía en el módulo 07 |
| Intermedio | `08_modulos/01_temario/02_pruebas_con_unittest.py` | El proyecto exige `unittest`, `assertRaises`, `subTest` y `TemporaryDirectory`; el alumno solo los conocía copiando código |
| Intermedio | `08_modulos/01_temario/03_depuracion.py` | El roadmap prometía depurador y comprobar qué intérprete está activo, y no existía la lección |
| Avanzado | `09_avanzado/01_temario/04_gestores_de_contexto.py` | Prometido en el roadmap avanzado |
| Avanzado | `09_avanzado/01_temario/05_anotaciones_de_tipos.py` | Los proyectos usan `list[int]` y `float \| None` sin explicarlos |

Cada lección nueva trae sus ejercicios y soluciones.

**Secciones añadidas a temarios existentes:**
- **Módulo 01:** imprecisión de los `float`, `bool()` de valores vacíos, `f"{x=}"`.
- **Módulo 02:** comparaciones encadenadas, `match/case`, `for/else`.
- **Módulo 03:** valores por defecto mutables, argumentos por nombre, docstrings, `nonlocal` y la regla LEGB, `round(2.5)`.
- **Módulo 04:** copiar una lista frente a asignarla, `sort()` devuelve `None`, `setdefault`.
- **Módulo 05:** `__repr__`, `@classmethod`/`@staticmethod`, `@dataclass`, clases abstractas con `ABC`, name mangling y setters que lanzan errores.
- **Módulo 06:** `pathlib`, `Path(__file__)`.
- **Módulo 07:** `raise … from`, buenas prácticas, `JSONDecodeError`.
- **Módulo 09:** `functools.wraps`, `perf_counter`, decoradores con parámetros, `lru_cache`, iteradores, `islice`.

**Ayudas de orden pedagógico:**
- Pistas en los ejercicios de recursividad.
- `*args`, `lambda` y `for/else` marcados como «opcional / adelanto».
- Aviso en la práctica de promedio de que adelanta conceptos.
- Cierre limpio con `Ctrl+C` explicado en el proyecto básico.
- `pip install -e .` explicado en el proyecto avanzado.

---

## 5. Evidencia de la verificación final

- Todos los `.py` compilan y se ejecutan; los que se detienen es solo porque esperan `input()`. Fallos inesperados: 0.
- El comparador de salidas no encuentra diferencias reales. Lo que sigue marcando son comentarios explicativos, valores aleatorios o el orden de un set (avisado en el texto).
- `gestor-estudiantes`: `Ran 10 tests … OK`.
- `reportes-notas`, instalado en un entorno virtual temporal: `Ran 12 tests … OK`.
- Ningún enlace de los archivos Markdown está roto.
- Avisos de `ruff` que quedan (4), todos intencionales:
  - una variable sin usar en el ejemplo de `return`;
  - la redefinición del ejemplo «en vez de esto / mejor esto»;
  - el `import unittest` de la plantilla de ejercicios, para que el alumno lo use;
  - una f-string sin variables en el proyecto histórico.
- **Límite:** solo se probó en Linux con Python 3.13. Windows, macOS y Python 3.11 no se ejecutaron; el código no usa nada posterior a 3.10.

---

## 6. Lo que no se hizo, y por qué

| Propuesta de los testers | Decisión |
|---|---|
| `--delimiter` y `--encoding`, normalización Unicode NFC, migraciones con `PRAGMA user_version`, decoradores tipados con `ParamSpec` | No se hizo: tiene sentido técnico, pero sobrecarga un curso. Mejor terminar bien lo que ya existe |
| Pasar SQLite a `autocommit=` (Python 3.12+) | No se hizo: exigiría subir el mínimo a 3.12. El modo actual con `BEGIN IMMEDIATE` es correcto |
| Validar entradas en las soluciones del módulo 02 | Se deja así: la validación se enseña en el tema 05 del mismo módulo |
| `10_proyecto_final` | No se tocó: es material histórico |

---

## 7. Pendiente

1. **Subir los commits.** El `push` falló con un error 403 (Claude no tiene acceso al repositorio). Conecta GitHub en https://claude.ai/connect-github. Hasta entonces, los commits solo existen en este contenedor temporal.
2. **Autoría de los commits.** Están a tu nombre, como prefieres. Como no llevan firma, GitHub los mostrará como «Unverified».
3. **Prueba con una persona real.** Que un alumno de verdad recorra el nivel básico en Windows: es lo único que los testers simulados no pudieron cubrir.
4. **Opcional:** más ejercicios intermedios entre la teoría y el proyecto.

---

**Fuentes:** [Status of Python versions](https://devguide.python.org/versions/) · [Documentación de sqlite3](https://docs.python.org/3/library/sqlite3.html) · [Documentación de venv (PowerShell)](https://docs.python.org/3/library/venv.html)
