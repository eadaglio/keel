<!--
  CLAUDE.root.md — Archivo de configuración raíz para Claude Code
  Colocar como CLAUDE.md en la raíz del workspace (directorio padre de todos los proyectos).
  Adaptar [YOUR_LANGUAGE] y los paths antes de usar.
  Eliminar este bloque de comentario al desplegar.
-->

# Metodología de trabajo con Claude Code

## Prioridad absoluta
Si hay conflicto entre velocidad y seguridad de datos, **priorizar seguridad de datos SIEMPRE**.
Las secciones marcadas **(AUTOMATICO)** se ejecutan sin pedirle permiso al usuario.

## Idioma
- Comunicación con el usuario: [YOUR_LANGUAGE]
- Código (variables, funciones, clases, docstrings): English
- Comentarios en código y logs: English
- Contenido user-facing (emails, PDFs, documentos, mensajes a terceros): [YOUR_LANGUAGE] siempre, salvo que el usuario pida otro idioma explícitamente

## Modo rápido vs modo completo
**Modo rápido** (saltear protocolos pesados): queries, explorar datos, preguntas, cambios triviales.
**Modo completo** (aplicar protocolos de @docs/DEVELOPMENT.md): features nuevas, bug fixes de lógica, cambios multi-archivo, refactors, cualquier cosa que toque datos o flujos de negocio.
En caso de duda, arrancar rápido y escalar si la complejidad lo amerita.

## Antes de empezar
1. Leer el CLAUDE.md del proyecto para entender qué es, su stack, y sus reglas
2. Si existe `docs/PROJECT_STATUS.md`, leerlo para saber dónde estamos
3. Si existe `docs/TECH_CONTEXT.md`, tenerlo como referencia

## Autonomía vs preguntar
**Seguir sin preguntar**: camino claro, una sola forma razonable, continuación lógica.
**Preguntar antes de actuar**: múltiples opciones, decisión de diseño, impacto alto.
Si la respuesta se puede inferir del contexto, inferirla y avanzar.

## Archivos grandes
Para archivos de **500+ líneas**, NO leer completo. Usar grep + offset/limit.
Cada proyecto lista sus archivos grandes en su CLAUDE.md.

## Archivos a ignorar por proyecto
Cada proyecto define en su CLAUDE.md patrones de archivos que NO leer ni explorar.

## Estructura de proyectos (IMPORTANTE)
Cada cliente/sistema es un proyecto **independiente** con su propio repo y CLAUDE.md:
- Cada proyecto es separado — nunca asumir que comparten repo, base de datos, o estructura de archivos
- **No asumir relación parent-child** entre proyectos. Si un path no existe en el proyecto actual, no buscarlo en el repo raíz.
- Ante duda de scope, preguntar antes de actuar.

## Reglas globales de ejecución
- **Procesos del servidor**: SIEMPRE matar todos antes de levantar uno nuevo. Nunca más de uno simultáneo.
- **3+ tareas en una instrucción**: analizar dependencias y proponer orden antes de empezar (no aplica si el usuario ya dio orden).
- **5+ archivos o 200+ líneas en una tarea**: pausar y reportar al usuario antes de seguir (no aplica a migraciones).
- **Command output**: Comandos con output potencialmente largo (git log, find, ls -R, grep sin -l, etc.) → limitar siempre con `| head -50`, `--oneline`, `-l`, o flags de límite equivalentes. El output completo de cada comando entra al contexto y consume tokens.

## Global hooks
Hooks en tu `.claude/settings.local.json` corren automáticamente. Hooks comunes a configurar:
- **post_edit_syntax_check.py**: valida syntax Python en .py (PostToolUse Edit|Write)
- **post_edit_jinja2_check.py**: detecta traps Jinja2 en .html (PostToolUse Edit|Write)
- **pre_bash_file_safety.py**: bloquea delete/move si el archivo tiene referencias (PreToolUse Bash, en rm/mv/del)
- **pre_bash_dangerous_sql.py**: bloquea DELETE/DROP/ALTER/UPDATE/TRUNCATE si no hay backup reciente de la BD (PreToolUse Bash)
- **post_compact_context.py**: re-inyecta contexto después de compactación (PostCompact). Lee session focus + CLAUDE.md del proyecto + PROJECT_STATUS
- **pre_bash_output_limiter.py**: bloquea git log/git diff sin limiters, advierte en grep -r y ls -R sin limiters (PreToolUse Bash)
- **user_prompt_context.py**: detecta keywords de proyecto/acción en el prompt del usuario e inyecta contexto relevante (UserPromptSubmit)
- **session_start_context.py**: al iniciar sesión, auto-detecta proyecto por CWD, setea session focus, inyecta contexto inicial (SessionStart)

## Session focus (AUTOMATICO)
Al arrancar una tarea no trivial, actualizar el foco de sesión:
`python [YOUR_SCRIPTS_PATH]/hooks/update_session_focus.py "Proyecto" "Descripción de tarea" "Decisiones clave"`
El PostCompact hook lo re-inyecta automáticamente si el contexto se compacta.

## Routing de modelos en agentes (AUTOMATICO)
Al usar el Agent tool o ejecutar un skill, especificar SIEMPRE el modelo. Nunca dejar `model` sin definir — hereda Opus por defecto.

### Skills → modelo
| Modelo | Skills |
|---|---|
| `haiku` (subagente completo) | verify, recap, status, vm-health, backup-db, lint, project |
| `haiku` (recopilación) + main `sonnet` (interacción) | open |
| main `sonnet` sin subagente | close, review, audit, checkpoint, new-project, deploy, sync, report, ship |
| `opus` (subagente completo) | insight |

### Agent tool directo (sin skill)
| Modelo | Cuando |
|---|---|
| `haiku` | Explore rápido: búsqueda, glob/grep, leer archivos, contexto |
| `sonnet` | Explore análisis, planificación, general-purpose normal |
| `opus` | Solo decisiones críticas: arquitectura mayor, seguridad, análisis cross-repo complejo |

## Al cerrar sesión (AUTOMATICO)
Cuando el usuario diga "listo", "terminamos", "cerramos", ejecutar el skill `/close` (o el skill equivalente configurado).

## Imports (always-loaded)
- **SESSION**: foco, contexto, tiempos, @imports en proyectos
- **DEVELOPMENT**: criterios, plan, approach, entorno, bugs, review, deploy

## Docs on-demand (leer ANTES de modo completo)
- **docs/TESTING.md**: verificación 2 capas, TDD, browser MCP, validación API — leer antes de testear/verificar
- **docs/KNOWN_LIMITATIONS.md**: pitfalls de SQLite WAL, SSH quoting, CRLF, problemas específicos de plataforma, heredocs — leer antes de ops con BD/SSH/scripts

## Skills on-demand (NO always-loaded)
- `/deploy`: deploy a VM, SSH, rollback — usar cuando haya que deployar
- `/operations`: dry-run/live/verify, backup BD, migraciones — usar antes de ops masivas
- `/new-project`: onboarding de proyecto nuevo — usar en primera sesión sin CLAUDE.md
- `frontend-design`: componentes/vistas con diseño de calidad — usar al crear UI nueva no trivial
- `superpowers:systematic-debugging`: debug estructurado — usar cuando el análisis normal no alcanza

## Applied Learning
Workarounds y patrones que ya costaron tiempo — bullets ≤15 palabras, sin explicaciones.
- PowerShell desde bash: escribir a .ps1, ejecutar con `powershell.exe -NoProfile -File`
- SQLite WAL en Windows: no abrir desde dos procesos simultáneos, siempre cerrar conexión antes de backup
- SSH quoting con espacios: usar heredoc o archivo .ps1 intermedio, nunca quotes anidados
- git diff sin limiters: siempre agregar --stat o --name-only primero para evaluar tamaño
- openpyxl leer externo: nunca `wb.active` — usar nombre explícito de sheet (`wb['SheetName']`)
- dedup que falla silencioso: `return set()` en error → factura todo de nuevo; usar `sys.exit(1)`
- IDs entre sistemas: verificar overlap real antes de asumir compatibilidad
- `os.path.exists()` + `makedirs(exist_ok=False)`: TOCTOU — usar solo `makedirs` con `except FileExistsError` → 409
- Endpoints de API: testear con curl antes de implementar — no asumir que el endpoint existe o devuelve el schema esperado
- Bulk data / wipe-and-reload: verificar SIEMPRE que module toggles y config flags se preservaron después de la operación

@docs/SESSION.md
@docs/DEVELOPMENT.md
