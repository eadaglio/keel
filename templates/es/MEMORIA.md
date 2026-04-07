<!--
  MEMORIA.md — Índice de memoria persistente para Claude Code
  Colocar en ~/.claude/projects/YOUR_PROJECT/memory/MEMORIA.md
  Cada entrada apunta a un archivo en el directorio memory/.
  Claude lo lee al inicio de sesión para recordar contexto entre sesiones.
  Mantener entradas de ~150 caracteres máximo.
  Las líneas después de 200 se truncan — mantener el índice conciso.
-->

# Memoria — [PROJECT_NAME]

## Usuario
<!-- Lo que Claude sabe sobre vos — rol, expertise, preferencias -->
- [user_role.md](memory/user_role.md) — [descripción en una línea del contenido]

## Feedback
<!-- Cómo querés que trabaje Claude — correcciones y enfoques confirmados -->
- [feedback_example.md](memory/feedback_example.md) — [descripción en una línea]

## Proyecto
<!-- Trabajo en curso, decisiones, deadlines — cosas que cambian -->
- [project_state.md](memory/project_state.md) — [descripción en una línea]

## Referencias
<!-- Dónde encontrar cosas — sistemas externos, dashboards, repos -->
- [reference_infra.md](memory/reference_infra.md) — [descripción en una línea]
