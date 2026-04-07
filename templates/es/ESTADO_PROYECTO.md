<!--
  ESTADO_PROYECTO.md — Estado actual del proyecto para Claude Code
  Colocar en docs/ESTADO_PROYECTO.md dentro del proyecto.
  Actualizar al final de cada sesión con /close (o /checkpoint para guardados intermedios).
-->

# Estado del Proyecto — [PROJECT_NAME]

**Actualizado:** YYYY-MM-DD (Sesión N)

---

## Última sesión (YYYY-MM-DD — Sesión N — [TÍTULO DESCRIPTIVO])

### Objetivo
[1-2 oraciones describiendo el objetivo principal de la sesión]

### Completado
- [Tarea 1 completada — suficiente detalle para retomar donde quedamos]
- [Tarea 2]

### Archivos modificados
| Archivo | Cambio |
|---|---|
| `file1.py` | Descripción del cambio |

### Verificaciones realizadas
- [Qué se verificó y cómo (curl, test en browser, query, unit test)]

### Bugs encontrados
- [Bug 1: descripción + contexto para seguimiento] (o "Ninguno")

### Decisiones tomadas
- [Decisión 1: qué se decidió y por qué] (o "Ninguna nueva")

---

## Estado actual
[1-2 oraciones: en qué estado está el proyecto ahora mismo. Qué funciona, qué está roto, qué está en progreso.]

---

## Qué sigue (priorizado)
- [ ] Tarea pendiente 1 (la más importante primero)
- [ ] Tarea pendiente 2
- [x] ~~Tarea completada~~ (marcar con [x] cuando esté lista)

### Pipeline (a desarrollar después)
- [ ] Idea futura o tarea no urgente
- [x] ~~Idea ya implementada~~

---

## Sesión anterior (YYYY-MM-DD — Sesión N-1 — [TÍTULO])

(Mover la "Última sesión" actual aquí al cerrar una nueva sesión con /close)

---

<!--
INSTRUCCIONES PARA CLAUDE (no borrar):
- /checkpoint: actualiza "Última sesión" con progreso parcial, agrega "(checkpoint parcial, sesión en curso)" al título. NO mueve la sesión anterior.
- /close: actualiza "Última sesión" con resumen final, mueve la anterior a "Sesión anterior". Marca tareas completadas con [x] en "Qué sigue".
- /open: lee "Última sesión" para detectar modo resume vs nuevo. Si dice "checkpoint parcial", es modo resume.
- Mantener máximo 2 sesiones con detalle (última + anterior). Sesiones más viejas se resumen en 1-2 líneas o se eliminan.
-->
