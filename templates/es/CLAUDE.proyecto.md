<!--
  CLAUDE.proyecto.md — Contexto de proyecto para Claude Code
  Copiar como CLAUDE.md dentro del directorio de cada proyecto.
  Reemplazar todos los valores [PLACEHOLDER] antes de usar.
-->

# [PROJECT_NAME] — Contexto para Claude

## Qué es
[Un párrafo: qué hace el proyecto, quién lo usa, por qué existe]

## Stack
- Lenguaje/runtime: [ej., Python 3.11]
- Base de datos: [ej., SQLite / PostgreSQL]
- Librerías clave: [listar dependencias principales]
- Deploy: [local / VM en IP / servicio cloud]

## Archivos grandes (NO leer completo — usar grep + offset/limit)
- `path/to/large_file.py` — [qué hace, por qué es grande]

## Archivos a ignorar
- `venv/`, `node_modules/`, `*.log`, `__pycache__/`, `*.pyc`

## Reglas del proyecto
- [Regla 1: ej., "Nunca modificar X sin verificar Y primero"]
- [Regla 2: ej., "Siempre correr migraciones en este orden: paso1 → paso2"]

## Entorno
- Dev: [path local o connection string]
- Prod: [IP de VM, URL, o cloud endpoint]

## Gotchas / Applied Learning
<!-- Bullets ≤15 palabras cada uno — cosas que costaron tiempo -->
- [ej., "openpyxl: nunca usar wb.active — usar nombre explícito de sheet wb['SheetName']"]

## @imports (para secciones de docs >30 líneas)
@docs/PROJECT_STATUS.md
