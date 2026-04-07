# Skill: checkpoint

## English

### Purpose
Save progress mid-session without closing. Commit the current state and update PROJECT_STATUS so that if the session ends unexpectedly, work is recoverable.

### When to run
- After completing a logical unit of work
- Before switching to a different task within the same session
- When context approaches 60% (just before suggesting /compact)
- Before a risky operation

### What it does
1. Commit current work: `git add -u && git commit -m "checkpoint: [brief description of what was just done]"`
2. Update PROJECT_STATUS.md "Last Session" section with current date and what was done
3. Note what remains in "What's Next"
4. Report: "Checkpoint saved. Committed: [SHA]. Remaining: [N tasks]"

### What it does NOT do
- Does not close the session
- Does not update memory files (that's close/cerrar's job)
- Does not suggest next session tasks

---

## Español

### Propósito
Guardar el progreso a mitad de sesión sin cerrarla. Commitear el estado actual y actualizar PROJECT_STATUS para que si la sesión termina inesperadamente, el trabajo sea recuperable.

### Cuándo correrlo
- Después de completar una unidad lógica de trabajo
- Antes de cambiar a una tarea diferente dentro de la misma sesión
- Cuando el contexto se acerca al 60% (justo antes de sugerir /compact)
- Antes de una operación riesgosa

### Qué hace
1. Commitear el trabajo actual: `git add -u && git commit -m "checkpoint: [descripción breve de lo que se acaba de hacer]"`
2. Actualizar la sección "Last Session" de PROJECT_STATUS.md con la fecha actual y lo que se hizo
3. Anotar qué falta en "What's Next"
4. Reportar: "Checkpoint saved. Committed: [SHA]. Remaining: [N tasks]"

### Qué NO hace
- No cierra la sesión
- No actualiza los archivos de memoria (eso es trabajo de close/cerrar)
- No sugiere tareas para la próxima sesión
