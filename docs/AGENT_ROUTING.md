# Agent Routing / Routing de Agentes

## English

### Why routing matters
Claude Code's Agent tool defaults to the most capable model when no model is specified.
The most capable model costs 15x more per token than the fastest model.
A fast agent doing a codebase search is 15x cheaper and often faster.
Routing is not a cost hack — it's matching the right tool to the right job.

### Model capabilities (2026)
| Model | Best for | Avoid for |
|-------|----------|-----------|
| **haiku** | Search, read files, gather context, status checks | Complex reasoning, design decisions |
| **sonnet** | Most tasks: implementation, analysis, planning | Critical architecture decisions |
| **opus** | Architecture decisions, security analysis, cross-repo analysis | Routine tasks (overkill) |

### Routing table — Skills

| Model | Skills |
|-------|--------|
| `haiku` (full subagent) | verify, recap, status, vm-health, backup-db, lint, proyecto |
| `haiku` (gather) + main `sonnet` (interact) | abrir / open |
| main `sonnet` without subagent | cerrar, review, audit, checkpoint, new-project, kaizen, deploy, sync, report, operaciones, intelligence, ship |
| `opus` (full subagent) | insight |

The two-phase pattern for `abrir`: a cheap haiku subagent reads all context files (CLAUDE.md, PROJECT_STATUS, open issues), returns a structured block, then the main sonnet session processes it and interacts with the user. Reading 10 files costs 10x less in haiku.

### Routing table — Agent tool (direct)

| Model | When to use |
|-------|------------|
| `haiku` | Fast explore: search, glob/grep, read files, gather context |
| `sonnet` | Explore with analysis, Plan agent, general-purpose tasks |
| `opus` | Critical decisions only: major architecture, security analysis, complex cross-repo |

### Always specify model explicitly

```python
# In Claude Code's Agent tool:
# Always set model= — never leave it unspecified
# Unspecified defaults to the most expensive model
```

### Rule: never leave model unspecified
An unspecified model defaults to the most capable (and most expensive) option.
Even for a 5-second file search, an unspecified model may invoke opus.
This is the single highest-impact routing decision: add `model="haiku"` to every fast subagent.

---

## Español

### Por qué importa el routing
El Agent tool de Claude Code usa el modelo más capaz por defecto si no se especifica uno.
El modelo más capaz cuesta 15x más por token que el modelo más rápido.
Un agente rápido haciendo una búsqueda en el codebase es 15x más barato y a menudo más veloz.
El routing no es un truco de costos — es hacer coincidir la herramienta correcta con el trabajo correcto.

### Capacidades por modelo (2026)
| Modelo | Ideal para | Evitar para |
|--------|-----------|-------------|
| **haiku** | Búsqueda, leer archivos, recopilar contexto, chequeos de estado | Razonamiento complejo, decisiones de diseño |
| **sonnet** | La mayoría de tareas: implementación, análisis, planificación | Decisiones críticas de arquitectura |
| **opus** | Decisiones de arquitectura, análisis de seguridad, análisis cross-repo | Tareas de rutina (excesivo) |

### Tabla de routing — Skills

| Modelo | Skills |
|--------|--------|
| `haiku` (subagente completo) | verify, recap, status, vm-health, backup-db, lint, proyecto |
| `haiku` (recopilación) + main `sonnet` (interacción) | abrir / open |
| main `sonnet` sin subagente | cerrar, review, audit, checkpoint, new-project, kaizen, deploy, sync, report, operaciones, intelligence, ship |
| `opus` (subagente completo) | insight |

El patrón en dos fases para `abrir`: un subagente haiku barato lee todos los archivos de contexto (CLAUDE.md, PROJECT_STATUS, issues abiertos), devuelve un bloque estructurado, luego la sesión principal sonnet lo procesa e interactúa con el usuario. Leer 10 archivos cuesta 10x menos en haiku.

### Tabla de routing — Agent tool (directo)

| Modelo | Cuándo usar |
|--------|------------|
| `haiku` | Explore rápido: búsqueda, glob/grep, leer archivos, contexto |
| `sonnet` | Explore con análisis, agente Plan, tareas general-purpose |
| `opus` | Solo decisiones críticas: arquitectura mayor, análisis de seguridad, cross-repo complejo |

### Siempre especificar el modelo explícitamente

```python
# En el Agent tool de Claude Code:
# Siempre setear model= — nunca dejarlo sin definir
# Sin definir, hereda el modelo más caro por defecto
```

### Regla: nunca dejar el modelo sin definir
Un modelo sin definir usa la opción más capaz (y más cara) por defecto.
Incluso para una búsqueda de archivos de 5 segundos, un modelo sin definir puede invocar opus.
Esta es la decisión de routing de mayor impacto: agregá `model="haiku"` a cada subagente rápido.
