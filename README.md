# 🐍 Python Journey

> **A complete Python course from scratch — no shortcuts, no skipped steps.**  
> **Un curso completo de Python desde cero — sin atajos, sin saltarse nada.**

<br>

[![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-22c55e?style=flat-square)](LICENSE)
[![Author](https://img.shields.io/badge/Author-AngheloBR-6366f1?style=flat-square)](https://github.com/AngheloBR)
[![Status](https://img.shields.io/badge/Status-In%20Progress-f59e0b?style=flat-square)]()

## Empieza aquí

La [guía de primeros pasos](docs/primeros-pasos.md) te lleva desde la instalación de Python hasta tu primera lección en Windows, macOS o Linux. Puedes seguirla con VS Code o con tu editor habitual.

En cada práctica, ejecuta el ejemplo, cambia un dato y predice qué saldrá antes de volver a ejecutarlo. Si el resultado te sorprende, revisa el paso donde se introdujo esa idea.

| Nivel | Empieza con esta práctica | Meta del nivel |
| --- | --- | --- |
| [Básico](docs/roadmap/basico.md) | [Escribe tu primer programa](01_fundamentos/02_ejercicios/00_primera_practica.md) | [Construye un gestor de notas en memoria](proyectos/gestor-notas/README.md). |
| [Intermedio](docs/roadmap/intermedio.md) | [Guarda y recupera tus notas](docs/practicas/02-guardar-notas.md) | [Construye un gestor de estudiantes con JSON](proyectos/gestor-estudiantes/README.md). |
| [Avanzado](docs/roadmap/avanzado.md) | [Lee un archivo de notas fila por fila](docs/practicas/03-leer-notas-csv.md) | [Construye una herramienta de reportes con CSV y SQLite](proyectos/reportes-notas/README.md). |

Los roadmaps indican qué material ya existe y qué se propone para cada entrega.

---

## 🌐 Languages / Idiomas

- 🇬🇧 [English](#english)
- 🇵🇪 [Español](#español)

---

<a name="english"></a>
## 🇬🇧 English

### What is this?

This repository is a structured Python course built for anyone who wants to learn the language seriously — from absolute zero to a real working project. Every concept is covered in order, nothing is skipped.

It's also my personal practice space. I use the same materials I create here to reinforce my own knowledge.

### Who is it for?

- Complete beginners with no programming experience
- People who learned bits and pieces and want to fill the gaps
- Spanish speakers who want bilingual resources

### Repository Structure

```
python-journey/
│
├── 📁 01_fundamentos/
│   ├── 01_temario/       ← theory + examples
│   ├── 02_ejercicios/    ← exercise prompts
│   └── 03_soluciones/    ← solutions
│
├── 📁 02_control_de_flujo/
├── 📁 03_funciones/
├── 📁 04_estructuras_de_datos/
├── 📁 05_poo/
├── 📁 06_archivos/
├── 📁 07_excepciones/
├── 📁 08_modulos/
├── 📁 09_avanzado/
├── 📁 10_proyecto_final/  ← original student manager, kept for reference
├── 📁 docs/               ← setup, roadmaps and guided practice
└── 📁 proyectos/          ← current capstone projects
```

### Curriculum

| # | Module | Topics |
|---|--------|--------|
| 01 | **Fundamentos** | Variables, data types, operators, input/output, string methods |
| 02 | **Control de flujo** | if/elif/else, match/case, for, while, break, continue, pass, input validation |
| 03 | **Funciones** | Definition, parameters, return, args/kwargs, lambda, scope (LEGB), recursion |
| 04 | **Estructuras de datos** | Lists, tuples, dictionaries, sets |
| 05 | **POO** | Classes, objects, dataclasses, inheritance, polymorphism, ABCs, encapsulation |
| 06 | **Archivos** | Read/write files, pathlib, CSV, JSON |
| 07 | **Excepciones** | try/except/finally, custom exceptions |
| 08 | **Módulos** | import, pip, virtual environments, unittest, debugging |
| 09 | **Avanzado** | Comprehensions, decorators, generators, context managers, type hints |

Finish each level with its own project. The guides are in Spanish. [Basic grade manager](proyectos/gestor-notas/README.md) · [Intermediate JSON student manager](proyectos/gestor-estudiantes/README.md) · [Advanced CSV and SQLite reports](proyectos/reportes-notas/README.md)

The original student manager is available as historical material. [Original project](10_proyecto_final/README.md)

### How to use this repo

1. Set up Python and run your first example. [Getting started guide in Spanish](docs/primeros-pasos.md)
2. Read and run the examples in [`01_temario`](01_fundamentos/01_temario/).
3. Try the prompts in [`02_ejercicios`](01_fundamentos/02_ejercicios/) and compare your work with [`03_soluciones`](01_fundamentos/03_soluciones/).
4. Move to the next module only when you feel comfortable

### Requirements

- Python 3.11 or higher (3.13+ recommended; 3.10 reached end of life in October 2026)
- Any code editor (VS Code recommended)

### Author

Made by **[Anghelo](https://github.com/AngheloBR)** — Networks & Computer Security graduate, Python teacher.

---

<a name="español"></a>
## 🇵🇪 Español

### ¿Qué es esto?

Este repositorio es un curso estructurado de Python pensado para quien quiere aprender el lenguaje en serio — desde cero absoluto hasta un proyecto real funcional. Cada concepto está cubierto en orden, sin saltarse nada.

También es mi espacio personal de práctica. Uso los mismos materiales que creo aquí para reforzar mi propio conocimiento.

### ¿Para quién es?

- Personas sin ninguna experiencia en programación
- Quienes aprendieron cosas sueltas y quieren rellenar los vacíos
- Cualquiera que quiera una guía ordenada y en español

### Estructura del repositorio

```
python-journey/
│
├── 📁 01_fundamentos/
│   ├── 01_temario/       ← teoría y ejemplos
│   ├── 02_ejercicios/    ← enunciados
│   └── 03_soluciones/    ← soluciones
│
├── 📁 02_control_de_flujo/
├── 📁 03_funciones/
├── 📁 04_estructuras_de_datos/
├── 📁 05_poo/
├── 📁 06_archivos/
├── 📁 07_excepciones/
├── 📁 08_modulos/
├── 📁 09_avanzado/
├── 📁 10_proyecto_final/  ← gestor original, material histórico
├── 📁 docs/               ← instalación, roadmaps y prácticas guiadas
└── 📁 proyectos/          ← proyectos de cierre actuales
```

### Temario

| # | Módulo | Temas |
|---|--------|-------|
| 01 | **Fundamentos** | Variables, tipos de datos, operadores, input/output, métodos de texto |
| 02 | **Control de flujo** | if/elif/else, match/case, for, while, break, continue, pass, validar entradas |
| 03 | **Funciones** | Definición, parámetros, retorno, args/kwargs, lambda, alcance (LEGB), recursividad |
| 04 | **Estructuras de datos** | Listas, tuplas, diccionarios, sets |
| 05 | **POO** | Clases, objetos, dataclasses, herencia, polimorfismo, clases abstractas, encapsulamiento |
| 06 | **Archivos** | Leer/escribir archivos, pathlib, CSV, JSON |
| 07 | **Excepciones** | try/except/else/finally, raise ... from, excepciones personalizadas |
| 08 | **Módulos** | import, pip, entornos virtuales, pruebas con unittest, depuración |
| 09 | **Avanzado** | Comprehensions, decoradores, generadores, gestores de contexto, anotaciones de tipos |

Cada nivel termina con un proyecto guiado. [Básico · Gestor de notas](proyectos/gestor-notas/README.md) · [Intermedio · Gestor de estudiantes con JSON](proyectos/gestor-estudiantes/README.md) · [Avanzado · Reportes con CSV y SQLite](proyectos/reportes-notas/README.md)

El primer gestor de estudiantes se conserva como material histórico. [Proyecto original](10_proyecto_final/README.md)

### ¿Cómo usar este repo?

1. Instala Python y ejecuta tu primer ejemplo. [Guía de primeros pasos](docs/primeros-pasos.md)
2. Lee y ejecuta los ejemplos de [`01_temario`](01_fundamentos/01_temario/).
3. Intenta resolver los enunciados de [`02_ejercicios`](01_fundamentos/02_ejercicios/) y compara tu trabajo con [`03_soluciones`](01_fundamentos/03_soluciones/).
4. Comprueba qué puedes hacer por tu cuenta con los ejercicios y el proyecto. [Roadmap básico](docs/roadmap/basico.md)

### Requisitos

- Python 3.11 o superior (se recomienda 3.13 o más reciente; 3.10 dejó de recibir soporte en octubre de 2026)
- Cualquier editor de código (se recomienda VS Code)

### Autor

Hecho por **[Anghelo](https://github.com/AngheloBR)** — Técnico en Redes y Seguridad Informática, profesor de Python.

---

## 📄 License / Licencia

[MIT](LICENSE) © [AngheloBR](https://github.com/AngheloBR)
