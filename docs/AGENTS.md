# Agent Patterns / Patrones de Agentes

## English

Claude Code's Agent tool lets you dispatch subagents — separate Claude instances that run tasks independently and return results to your session. These patterns maximize the value of subagents while controlling cost and context pollution.

### Pattern 1: Two-phase gather → interact

A cheap haiku subagent reads files and returns structured data.
The main session processes the data and interacts with the user.

**Why:** Reading 20 files costs 20x less in haiku. The main session only pays for reasoning.

**Example — session open skill:**
- Phase 1 (haiku): read CLAUDE.md + PROJECT_STATUS + open issues → return structured markdown block
- Phase 2 (main sonnet): process results, present to user, decide what to work on

**When to use:** Any time you need to gather information before making decisions. The rule: if it's mostly reading, use haiku for phase 1.

---

### Pattern 2: Parallel agents for independent tasks

When 2+ tasks have no shared state and no sequential dependency, dispatch them simultaneously.

**Example:**
```
# Check health on two servers simultaneously
Agent 1 (haiku): ssh server1 "df -h && systemctl status app"
Agent 2 (haiku): ssh server2 "df -h && systemctl status app"
# Both run in parallel — results come back together
```

**When NOT to use:** Tasks that write to the same file, or where task 2 depends on task 1's output.

---

### Pattern 3: Explore subagent for codebase search

Instead of reading files in your main session (polluting context), dispatch an Explore subagent.
The subagent returns only what's relevant. Your main session never loads the noise.

**When to use:** Open-ended searches ("find all places that call X"), multi-directory exploration, any search that might return more than ~500 lines.

**Model:** Always haiku for pure search/read tasks.

---

### Pattern 4: Worktree isolation

For risky work that needs isolation from your current state:
1. Create a git worktree: `git worktree add ../feature-branch -b feature-branch`
2. Dispatch agent to work in the worktree path
3. Agent's changes don't affect your main working tree
4. Merge when ready

**When to use:** Risky refactors, experimental features, parallel work on two independent features.

---

### Always specify model

See [AGENT_ROUTING.md](AGENT_ROUTING.md) for the full routing table.
The one rule that applies everywhere: always set `model=` explicitly.
Never leave it unspecified.

---

## Español

El Agent tool de Claude Code te permite despachar subagentes — instancias separadas de Claude que ejecutan tareas de forma independiente y devuelven resultados a tu sesión. Estos patrones maximizan el valor de los subagentes mientras controlan el costo y la contaminación del contexto.

### Patrón 1: Dos fases — recopilar → interactuar

Un subagente haiku barato lee archivos y devuelve datos estructurados.
La sesión principal procesa los datos e interactúa con el usuario.

**Por qué:** Leer 20 archivos cuesta 20x menos en haiku. La sesión principal solo paga por el razonamiento.

**Ejemplo — skill de apertura de sesión:**
- Fase 1 (haiku): leer CLAUDE.md + PROJECT_STATUS + issues abiertos → devolver bloque markdown estructurado
- Fase 2 (sonnet principal): procesar resultados, presentar al usuario, decidir en qué trabajar

**Cuándo usarlo:** Siempre que necesitás recopilar información antes de tomar decisiones. La regla: si es principalmente lectura, usá haiku para la fase 1.

---

### Patrón 2: Agentes en paralelo para tareas independientes

Cuando 2+ tareas no tienen estado compartido ni dependencia secuencial, despachárlas simultáneamente.

**Ejemplo:**
```
# Verificar salud en dos servidores simultáneamente
Agente 1 (haiku): ssh servidor1 "df -h && systemctl status app"
Agente 2 (haiku): ssh servidor2 "df -h && systemctl status app"
# Ambos corren en paralelo — los resultados llegan juntos
```

**Cuándo NO usarlo:** Tareas que escriben en el mismo archivo, o donde la tarea 2 depende del output de la tarea 1.

---

### Patrón 3: Subagente Explore para búsqueda en el codebase

En vez de leer archivos en tu sesión principal (contaminando el contexto), despachar un subagente Explore.
El subagente devuelve solo lo relevante. Tu sesión principal nunca carga el ruido.

**Cuándo usarlo:** Búsquedas abiertas ("encontrá todos los lugares que llaman a X"), exploración multi-directorio, cualquier búsqueda que pueda devolver más de ~500 líneas.

**Modelo:** Siempre haiku para tareas de búsqueda/lectura pura.

---

### Patrón 4: Aislamiento con worktree

Para trabajo riesgoso que necesita aislamiento del estado actual:
1. Crear un git worktree: `git worktree add ../feature-branch -b feature-branch`
2. Despachar agente para trabajar en la ruta del worktree
3. Los cambios del agente no afectan tu árbol de trabajo principal
4. Mergear cuando esté listo

**Cuándo usarlo:** Refactors riesgosos, features experimentales, trabajo paralelo en dos features independientes.

---

### Siempre especificar el modelo

Ver [AGENT_ROUTING.md](AGENT_ROUTING.md) para la tabla de routing completa.
La única regla que aplica en todas partes: siempre setear `model=` explícitamente.
Nunca dejarlo sin definir.
