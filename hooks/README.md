## English

Hooks are shell commands Claude Code runs automatically in response to events.
They enforce rules without relying on Claude's judgment.

### Installation
1. Copy the `hooks/` directory to an absolute path (e.g., `~/.claude/hooks/`)
2. Copy `settings.example.json` to `.claude/settings.local.json` in your working directory
3. Replace `/ABSOLUTE/PATH/TO/hooks/` with the actual path where you saved the scripts
4. Restart Claude Code

### What each hook does

| Hook | Event | What it does |
|------|-------|-------------|
| `pre_bash_file_safety.py` | Before Bash (rm/del/mv) | Checks if the file has references elsewhere; blocks deletion if it does |
| `pre_bash_output_limiter.py` | Before Bash (git log/diff/find/grep) | Warns or blocks commands that would dump unbounded output into context |
| `post_edit_syntax_check.py` | After Edit/Write (.py) | Runs py_compile on the saved file; surfaces syntax errors immediately |
| `session_start_context.py` | Session start | Reads CLAUDE.md + PROJECT_STATUS.md and injects them as context |

### Customization
Each script has a configuration section near the top. Key settings:
- `pre_bash_file_safety.py`: `SAFE_PATTERNS` — file name fragments that are always safe to delete without a reference check. `SEARCH_EXTENSIONS` — file types scanned for references.
- `pre_bash_output_limiter.py`: `BLOCK_RULES` / `WARN_RULES` — add or remove commands that trigger enforcement.
- `post_edit_syntax_check.py`: `SKIP_DIRS` — directory fragments whose files are never checked.
- `session_start_context.py`: `CONTEXT_FILES` — list of files (relative to CWD) to inject at session start. `MAX_LINES_PER_FILE` — cap to avoid injecting huge files.

### Note on paths
All hooks must use absolute paths in `settings.local.json`.
- On Windows: `C:/Users/you/.claude/hooks/script.py`
- On Mac/Linux: `/home/you/.claude/hooks/script.py`

### Exit codes
Claude Code interprets hook exit codes as follows:
- `0` — allow (warnings on stderr are shown but do not block)
- `2` — block the tool call and show the stderr message to Claude

---

## Español

Los hooks son comandos de shell que Claude Code ejecuta automáticamente en respuesta a eventos.
Hacen cumplir reglas sin depender del juicio de Claude.

### Instalación
1. Copiar el directorio `hooks/` a una ruta absoluta (por ejemplo, `~/.claude/hooks/`)
2. Copiar `settings.example.json` a `.claude/settings.local.json` en el directorio de trabajo
3. Reemplazar `/ABSOLUTE/PATH/TO/hooks/` con la ruta real donde se guardaron los scripts
4. Reiniciar Claude Code

### Qué hace cada hook

| Hook | Evento | Qué hace |
|------|--------|----------|
| `pre_bash_file_safety.py` | Antes de Bash (rm/del/mv) | Verifica si el archivo tiene referencias en el proyecto; bloquea el borrado si las hay |
| `pre_bash_output_limiter.py` | Antes de Bash (git log/diff/find/grep) | Advierte o bloquea comandos que producirían output no acotado en el contexto |
| `post_edit_syntax_check.py` | Después de Edit/Write (.py) | Ejecuta py_compile sobre el archivo guardado; muestra errores de sintaxis inmediatamente |
| `session_start_context.py` | Inicio de sesión | Lee CLAUDE.md + PROJECT_STATUS.md e inyecta su contenido como contexto |

### Personalización
Cada script tiene una sección de configuración al inicio. Ajustes clave:
- `pre_bash_file_safety.py`: `SAFE_PATTERNS` — fragmentos de nombre de archivo que siempre son seguros para borrar sin verificar referencias. `SEARCH_EXTENSIONS` — tipos de archivo que se escanean en busca de referencias.
- `pre_bash_output_limiter.py`: `BLOCK_RULES` / `WARN_RULES` — agregar o quitar comandos que disparan la verificación.
- `post_edit_syntax_check.py`: `SKIP_DIRS` — fragmentos de directorio cuyos archivos nunca se verifican.
- `session_start_context.py`: `CONTEXT_FILES` — lista de archivos (relativos al CWD) que se inyectan al inicio de sesión. `MAX_LINES_PER_FILE` — límite para no inyectar archivos enormes.

### Nota sobre rutas
Todos los hooks deben usar rutas absolutas en `settings.local.json`.
- En Windows: `C:/Users/tu-usuario/.claude/hooks/script.py`
- En Mac/Linux: `/home/tu-usuario/.claude/hooks/script.py`

### Códigos de salida
Claude Code interpreta los códigos de salida de los hooks de la siguiente manera:
- `0` — permitir (las advertencias en stderr se muestran pero no bloquean)
- `2` — bloquear la llamada al tool y mostrar el mensaje de stderr a Claude
