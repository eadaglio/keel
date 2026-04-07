# Skills: open / abrir + close / cerrar

## English

### Purpose
Structured session open/close to maintain context continuity between sessions.
The biggest source of wasted time in AI-assisted development is starting every session from scratch.
These skills solve that by making session state explicit and persistent.

### How to create the skill
Create `~/.claude/skills/abrir/abrir.md` (and similarly for `cerrar`).
Claude Code loads the file content when you type `/abrir` or `/open`.

Skill file format:
```markdown
---
name: abrir
description: Open session — load context, check state, confirm environment
---

[skill content — the instructions Claude follows when the skill is invoked]
```

### open / abrir — What it does

**Phase 1 (run as haiku subagent — fast and cheap):**
1. Read CLAUDE.md in CWD
2. Read docs/PROJECT_STATUS.md — extract last session date, pending tasks
3. Read open issues/tensions file if it exists
4. Return structured markdown: last session summary, pending tasks, open issues

**Phase 2 (main session — interaction):**
1. Show open issues/tensions → ask if the session connects to any
2. Evaluate mode: RESUME (session from today/yesterday) vs NEW (2+ days ago)
3. For RESUME: show what was done, what remains, last commit
4. For NEW: show project summary + pending tasks
5. Confirm environment: local vs VM vs cloud
6. Ask: "What are we working on?"

### close / cerrar — What it does

1. Ask: "What did we accomplish this session?" (or infer from commits/chat)
2. Update docs/PROJECT_STATUS.md:
   - Last Session date → today
   - What was done → brief summary
   - What's Next → update checked/unchecked items
3. Commit any uncommitted work: `git add -u && git commit -m "checkpoint: [session summary]"`
4. Scan chat for new patterns/rules → add to CLAUDE.md Applied Learning section
5. Scan for new cross-session facts → write to memory files
6. Suggest first task for next session

### Why this matters
Without explicit open/close, each session requires re-explaining context, re-reading code, and re-discovering what was done last time. With these skills, onboarding a session takes 30 seconds instead of 10 minutes.

---

## Español

### Propósito
Apertura y cierre estructurado de sesión para mantener continuidad de contexto entre sesiones.
La mayor fuente de tiempo perdido en el desarrollo asistido por IA es empezar cada sesión desde cero.
Estos skills resuelven eso haciendo que el estado de sesión sea explícito y persistente.

### Cómo crear el skill
Crear `~/.claude/skills/abrir/abrir.md` (y de forma similar para `cerrar`).
Claude Code carga el contenido del archivo cuando escribís `/abrir` o `/open`.

Formato del archivo de skill:
```markdown
---
name: abrir
description: Open session — load context, check state, confirm environment
---

[contenido del skill — las instrucciones que Claude sigue cuando se invoca el skill]
```

### open / abrir — Qué hace

**Fase 1 (corre como subagente haiku — rápido y barato):**
1. Leer CLAUDE.md en el CWD
2. Leer docs/PROJECT_STATUS.md — extraer fecha de última sesión, tareas pendientes
3. Leer el archivo de issues/tensiones abiertas si existe
4. Devolver markdown estructurado: resumen de última sesión, tareas pendientes, issues abiertos

**Fase 2 (sesión principal — interacción):**
1. Mostrar issues/tensiones abiertas → preguntar si la sesión conecta con alguno
2. Evaluar modo: RESUME (sesión de hoy/ayer) vs NEW (hace 2+ días)
3. Para RESUME: mostrar qué se hizo, qué falta, último commit
4. Para NEW: mostrar resumen del proyecto + tareas pendientes
5. Confirmar entorno: local vs VM vs cloud
6. Preguntar: "¿En qué trabajamos?"

### close / cerrar — Qué hace

1. Preguntar: "¿Qué logramos esta sesión?" (o inferir de commits/chat)
2. Actualizar docs/PROJECT_STATUS.md:
   - Fecha de Última Sesión → hoy
   - Qué se hizo → resumen breve
   - Qué sigue → actualizar items marcados/sin marcar
3. Commitear trabajo sin commitear: `git add -u && git commit -m "checkpoint: [resumen de sesión]"`
4. Escanear el chat en busca de nuevos patrones/reglas → agregar a la sección Applied Learning del CLAUDE.md
5. Escanear en busca de nuevos hechos cross-session → escribir en archivos de memoria
6. Sugerir primera tarea para la próxima sesión

### Por qué importa
Sin un open/close explícito, cada sesión requiere re-explicar contexto, re-leer código, y re-descubrir qué se hizo la última vez. Con estos skills, el onboarding de una sesión toma 30 segundos en vez de 10 minutos.
