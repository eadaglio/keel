# Session Protocol / Protocolo de Sesión

## English

Rules for session management, context, and timing. Always active.

### Session Focus (AUTOMATIC)
Prefer one task/feature/bug per session. If the user asks for something non-trivial and unrelated, suggest a new session.
Does NOT apply to trivial requests (queries, typos, quick questions).

### Context Management (AUTOMATIC)
- Context ≥60% (via /context or status line) → suggest /compact with instructions on what to preserve. Don't wait for auto-compact at 95% — at that point the context is already degraded.
- After 3-4 /compact in the same session: request session summary, /clear, and continue with the summary as base.
- Before pause >5 min: suggest /compact or /clear. Context cache expires at 5 min; returning without compacting reprocesses everything from scratch at full cost.
- 15-20 exchanges: suggest /checkpoint
- 30+ exchanges: suggest new session
- On degradation signals (forgotten context, repetitions): proactively warn
- After /compact: re-read project CLAUDE.md and PROJECT_STATUS.md

### Peak Hours (AUTOMATIC)
Anthropic throttles session budget based on demand. Peak hours: 8am-2pm ET (weekdays) — budget drains faster.
- Heavy tasks (multi-file refactors, multi-agent sessions): prefer off-peak (evenings/weekends)
- Near reset with budget remaining: go heavy, release agents, push hard
- Near limit with time remaining: pause, return with full budget rather than burning the last 5% on something small

### MCP Overhead (reminder)
Each active MCP server loads ~18K tokens per message — invisible but constant.
At session start, evaluate which MCPs configured are needed for the task. Unnecessary ones should be disconnected from the Claude Code UI (the user does this manually).

### Process Time Estimation (AUTOMATIC)
Before long processes (sync, deploy, reports, backups), show an estimate:
1. Decompose into phases, calculate with current input
2. Use rates from `PROCESS_BENCHMARKS.json` if available
3. Format: "Estimated: ~X min (phase1: N items at Y/sec → Zs, phase2: ...)"

After each process, update benchmarks with the real measurement.

---

## Español

Reglas de gestion de sesion, contexto, y tiempos. Siempre activo.

### Foco por sesion (AUTOMATICO)
Preferir una tarea/feature/bug por sesion. Si el usuario pide algo no trivial no relacionado, sugerir nueva sesion.
NO aplica a pedidos triviales (queries, typos, preguntas rapidas).

### Gestion de contexto (AUTOMATICO)
- Si context ≥60% (via /context o status line) → sugerir /compact con instrucciones de que preservar. No esperar el autocompact al 95% — a ese punto el contexto ya esta degradado.
- Despues de 3-4 /compact seguidos en la misma sesion: pedir session summary, /clear, y continuar con el resumen como base.
- Antes de pausa >5 min: sugerir /compact o /clear. El cache de contexto expira a los 5 min; volver sin compactar reprocesa todo desde cero al costo completo.
- 15-20 intercambios: sugerir /checkpoint
- 30+ intercambios: sugerir nueva sesion
- Ante señal de degradacion (olvidos, repeticiones): avisar proactivamente
- Despues de /compact: releer CLAUDE.md del proyecto y ESTADO_PROYECTO.md

### Peak hours (AUTOMATICO)
Anthropic throttlea el session budget segun demanda. Peak hours: 8am-2pm ET (11am-5pm ARG) dias de semana — el budget drena mas rapido.
- Tareas pesadas (refactors multi-archivo, sesiones multi-agente): preferir off-peak (tarde/noche ARG, fines de semana)
- Cerca del reset con budget restante: aprovechar, soltar agentes, ir pesado
- Cerca del limite con tiempo sobrante: pausar, volver con budget lleno en vez de quemar el 5% restante en algo chico

### MCPs activos (recordatorio)
Cada MCP conectado carga ~18K tokens en cada mensaje — invisible pero constante.
Al iniciar sesion, evaluar si todos los MCPs configurados son necesarios para la tarea. Los no necesarios deben desconectarse desde la UI de Claude Code (el usuario lo hace manualmente).

### Estimacion de tiempos de proceso (AUTOMATICO)
Antes de procesos largos (sync, deploy, reportes, backups), mostrar estimado:
1. Descomponer en fases, calcular con input actual
2. Usar rates de `PROCESS_BENCHMARKS.json` si existen
3. Formato: "Estimado: ~X min (fase1: N items a Y/sec -> Zs, fase2: ...)"

Despues de cada proceso, actualizar benchmarks con medicion real.
