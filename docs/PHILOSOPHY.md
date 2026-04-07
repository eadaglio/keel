# Philosophy / Filosofía

## English

### Why protocols over prompts
Prompts degrade. Every session you re-explain the same rules loses tokens and introduces drift.
A CLAUDE.md protocol is always-loaded, version-controlled, and consistent.
You write it once. It applies every session without any extra cost.

### Why hooks over instructions
"Don't delete files with references" as an instruction relies on Claude's judgment under pressure.
A hook that runs before every `rm` command doesn't rely on judgment — it just blocks.
Instructions can be forgotten, ignored under time pressure, or overridden by complex reasoning.
Hooks cannot.

### Why per-project CLAUDE.md
One monolithic CLAUDE.md for all projects loads context for projects you're not working on.
Per-project files let you load exactly what's relevant.
Claude reads it at startup — you don't re-explain. You change the focus — you switch the file.

### Why memory over re-explaining
"Remember that in this project we use X instead of Y" said in session N is forgotten by session N+1.
A memory file that Claude reads at session start means you say it once.
Over time, memory compounds: each session starts from a higher baseline.

### Why model routing matters
Running every task through the most capable model is expensive and slow.
A haiku agent exploring a codebase costs 10-15x less than opus doing the same search.
Routing is not about cutting corners — it's about matching capability to task.
The right model for the right job produces better results and costs less.

### Why fast mode vs full mode
Heavy protocols on trivial tasks create friction that makes you skip them entirely.
The goal is: full rigor when it matters, zero friction when it doesn't.
Fast mode/full mode is the distinction that makes a methodology actually sustainable.
The discipline is knowing which mode applies — and having clear criteria for it.

### Why sessions have explicit open and close
Without structure, sessions start with "ok so where were we..." and end by trailing off.
Explicit open/close makes the session boundary a real event.
You start with context, you end with state preserved.
The cost is 30 seconds. The value is every future session starting faster.

---

## Español

### Por qué protocolos y no prompts
Los prompts se degradan. Cada sesión donde volvés a explicar las mismas reglas pierde tokens e introduce deriva.
Un protocolo en CLAUDE.md se carga siempre, está versionado, y es consistente.
Lo escribís una vez. Se aplica en cada sesión sin costo adicional.

### Por qué hooks y no instrucciones
"No borres archivos con referencias" como instrucción depende del criterio de Claude bajo presión.
Un hook que corre antes de cada comando `rm` no depende del criterio — simplemente bloquea.
Las instrucciones pueden olvidarse, ignorarse bajo presión de tiempo, o ser anuladas por razonamiento complejo.
Los hooks no.

### Por qué CLAUDE.md por proyecto
Un CLAUDE.md monolítico para todos los proyectos carga contexto de proyectos en los que no estás trabajando.
Los archivos por proyecto te permiten cargar exactamente lo relevante.
Claude lo lee al arrancar — no volvés a explicar. Cambiás el foco — cambiás el archivo.

### Por qué memoria y no re-explicación
"Recordá que en este proyecto usamos X en vez de Y" dicho en la sesión N lo olvidó para la sesión N+1.
Un archivo de memoria que Claude lee al iniciar la sesión significa que lo decís una vez.
Con el tiempo, la memoria se acumula: cada sesión arranca desde una base más alta.

### Por qué importa el routing de modelos
Pasar cada tarea por el modelo más capaz es caro y lento.
Un agente haiku explorando un codebase cuesta 10-15x menos que opus haciendo la misma búsqueda.
El routing no es un recorte de costos — es hacer coincidir la herramienta correcta con el trabajo correcto.
El modelo adecuado para cada tarea produce mejores resultados y cuesta menos.

### Por qué modo rápido vs modo completo
Los protocolos pesados en tareas triviales generan fricción que hace que los saltees completamente.
El objetivo es: todo el rigor cuando importa, cero fricción cuando no.
Modo rápido/modo completo es la distinción que hace que una metodología sea realmente sostenible.
La disciplina está en saber qué modo aplica — y tener criterios claros para eso.

### Por qué las sesiones tienen apertura y cierre explícitos
Sin estructura, las sesiones empiezan con "bueno, ¿dónde estábamos?" y terminan desvaneciendo.
Un abrir/cerrar explícito hace que el límite de sesión sea un evento real.
Arrancás con contexto, terminás con estado preservado.
El costo es 30 segundos. El valor es que cada sesión futura arranca más rápido.
