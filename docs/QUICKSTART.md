# Quick Start / Quick Start

## English

Get a functional Keel setup in 15 minutes.

### Prerequisites
- Claude Code installed and authenticated
- Python 3.8+ in PATH
- A working directory (your project root)
- Git initialized in your working directory

### Step 1: Root CLAUDE.md (2 min)

Copy `templates/en/CLAUDE.root.md` to your working directory as `CLAUDE.md`.

Edit these values:
- `[YOUR_LANGUAGE]` → your preferred language for Claude's responses (e.g., English, Spanish)
- `[YOUR_SCRIPTS_PATH]` → absolute path where you'll save the hook scripts

### Step 2: Install hooks (5 min)

Copy the `hooks/` directory to a permanent location:
```
# Windows
xcopy /E /I hooks C:\Users\you\.claude\hooks

# Mac/Linux
cp -r hooks ~/.claude/hooks
```

Copy `hooks/settings.example.json` to `.claude/settings.local.json` in your working directory.

Replace `/ABSOLUTE/PATH/TO/hooks/` with your actual hooks path:
- Windows: `C:/Users/you/.claude/hooks/`
- Mac/Linux: `/home/you/.claude/hooks/`

Restart Claude Code.

**Verify:** Run `rm nonexistent.txt` in Claude Code terminal. The file safety hook should respond.

### Step 3: First project CLAUDE.md (3 min)

Pick one project directory. Copy `templates/en/CLAUDE.project.md` to that directory as `CLAUDE.md`.

Fill in:
- Project name and description
- Stack (language, database, key libraries)
- Any large files (500+ lines) that shouldn't be read completely
- Key rules specific to this project

### Step 4: Project status file (2 min)

Create `YOUR_PROJECT/docs/` directory.
Copy `templates/en/PROJECT_STATUS.md` to `YOUR_PROJECT/docs/PROJECT_STATUS.md`.

Fill in:
- Current state: one sentence about where things stand
- What's next: 2-3 pending tasks

### Step 5: Set up memory (2 min)

Create the memory directory:
```
# Windows
mkdir C:\Users\you\.claude\projects\YOUR_PROJECT\memory

# Mac/Linux
mkdir -p ~/.claude/projects/YOUR_PROJECT/memory
```

Copy `templates/en/MEMORY.md` to that directory as `MEMORY.md`.

### Step 6: Initialize process benchmarks (1 min)

Copy `templates/en/PROCESS_BENCHMARKS.json` to your working directory root.
Leave it with the example structure for now — fill in real timings as you measure.

### What's next

You now have:
- A root CLAUDE.md that Claude reads at every session
- Hooks that guard destructive operations and verbose output
- A project context file for your first project
- A project status file that persists between sessions
- A memory system for cross-session learnings

**Next step:** Implement the `open`/`close` skills — see [skills/abrir-cerrar.md](../skills/abrir-cerrar.md).
The session lifecycle is the highest-ROI addition after the basics.

**Then:** Set up the intelligence digest — see [docs/INTELLIGENCE_DIGEST.md](INTELLIGENCE_DIGEST.md).

---

## Español

Tené un setup funcional de Keel en 15 minutos.

### Prerrequisitos
- Claude Code instalado y autenticado
- Python 3.8+ en el PATH
- Un directorio de trabajo (la raíz de tu proyecto)
- Git inicializado en tu directorio de trabajo

### Paso 1: CLAUDE.md raíz (2 min)

Copiá `templates/en/CLAUDE.root.md` a tu directorio de trabajo como `CLAUDE.md`.

Editá estos valores:
- `[YOUR_LANGUAGE]` → tu idioma preferido para las respuestas de Claude (ej: English, Spanish)
- `[YOUR_SCRIPTS_PATH]` → ruta absoluta donde vas a guardar los scripts de hooks

### Paso 2: Instalar hooks (5 min)

Copiá el directorio `hooks/` a una ubicación permanente:
```
# Windows
xcopy /E /I hooks C:\Users\vos\.claude\hooks

# Mac/Linux
cp -r hooks ~/.claude/hooks
```

Copiá `hooks/settings.example.json` a `.claude/settings.local.json` en tu directorio de trabajo.

Reemplazá `/ABSOLUTE/PATH/TO/hooks/` con tu ruta real de hooks:
- Windows: `C:/Users/vos/.claude/hooks/`
- Mac/Linux: `/home/vos/.claude/hooks/`

Reiniciá Claude Code.

**Verificación:** Ejecutá `rm archivo_inexistente.txt` en la terminal de Claude Code. El hook de seguridad de archivos debería responder.

### Paso 3: Primer CLAUDE.md de proyecto (3 min)

Elegí un directorio de proyecto. Copiá `templates/en/CLAUDE.project.md` a ese directorio como `CLAUDE.md`.

Completá:
- Nombre y descripción del proyecto
- Stack (lenguaje, base de datos, librerías clave)
- Archivos grandes (500+ líneas) que no deberían leerse completos
- Reglas clave específicas de este proyecto

### Paso 4: Archivo de estado del proyecto (2 min)

Creá el directorio `TU_PROYECTO/docs/`.
Copiá `templates/en/PROJECT_STATUS.md` a `TU_PROYECTO/docs/PROJECT_STATUS.md`.

Completá:
- Estado actual: una oración sobre dónde están las cosas
- Qué sigue: 2-3 tareas pendientes

### Paso 5: Configurar la memoria (2 min)

Creá el directorio de memoria:
```
# Windows
mkdir C:\Users\vos\.claude\projects\TU_PROYECTO\memory

# Mac/Linux
mkdir -p ~/.claude/projects/TU_PROYECTO/memory
```

Copiá `templates/en/MEMORY.md` a ese directorio como `MEMORY.md`.

### Paso 6: Inicializar benchmarks de procesos (1 min)

Copiá `templates/en/PROCESS_BENCHMARKS.json` a la raíz de tu directorio de trabajo.
Dejalo con la estructura de ejemplo por ahora — completá los tiempos reales a medida que los medís.

### Qué sigue

Ahora tenés:
- Un CLAUDE.md raíz que Claude lee en cada sesión
- Hooks que protegen operaciones destructivas y output verbose
- Un archivo de contexto de proyecto para tu primer proyecto
- Un archivo de estado de proyecto que persiste entre sesiones
- Un sistema de memoria para aprendizajes entre sesiones

**Siguiente paso:** Implementá los skills `open`/`close` — ver [skills/abrir-cerrar.md](../skills/abrir-cerrar.md).
El ciclo de vida de sesión es la adición de mayor ROI después de los básicos.

**Luego:** Configurá el intelligence digest — ver [docs/INTELLIGENCE_DIGEST.md](INTELLIGENCE_DIGEST.md).
