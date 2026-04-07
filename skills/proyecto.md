# Skill: project / proyecto

## English

### Purpose
Switch context to a different project without changing CWD. Load that project's CLAUDE.md and PROJECT_STATUS.md into the session focus so Claude knows what it's working with.

### The problem it solves
In a multi-project setup, you might be in C:\work\ (root) but need Claude to focus on the "payments" project. Without this skill, you'd need to either `cd` into the project (which loses root context) or re-explain the project on every message.

### What it does
1. Read target project's CLAUDE.md
2. Read target project's docs/PROJECT_STATUS.md
3. Update session focus: "Now focused on: [PROJECT_NAME]"
4. List that project's pending tasks (unchecked items in What's Next)
5. Confirm: "Context loaded for [PROJECT_NAME]. Last session: [date]. [N] tasks pending."

### How to use
`/proyecto payments` or `/project payments`

The skill receives the project name as an argument and looks for it in known project directories.

### Configuration
In your root CLAUDE.md, list your projects:
```markdown
## Projects
- payments: ./payments/
- auth: ./auth/
- api: ./api/
```

---

## Español

### Propósito
Cambiar el contexto a un proyecto diferente sin cambiar el CWD. Cargar el CLAUDE.md y PROJECT_STATUS.md de ese proyecto en el foco de sesión para que Claude sepa con qué está trabajando.

### El problema que resuelve
En un setup multi-proyecto, podés estar en C:\work\ (raíz) pero necesitar que Claude se enfoque en el proyecto "payments". Sin este skill, tendrías que hacer `cd` al proyecto (lo que pierde el contexto raíz) o re-explicar el proyecto en cada mensaje.

### Qué hace
1. Leer el CLAUDE.md del proyecto destino
2. Leer el docs/PROJECT_STATUS.md del proyecto destino
3. Actualizar el foco de sesión: "Now focused on: [PROJECT_NAME]"
4. Listar las tareas pendientes de ese proyecto (items sin marcar en What's Next)
5. Confirmar: "Context loaded for [PROJECT_NAME]. Last session: [fecha]. [N] tasks pending."

### Cómo usarlo
`/proyecto payments` o `/project payments`

El skill recibe el nombre del proyecto como argumento y lo busca en los directorios de proyectos conocidos.

### Configuración
En tu CLAUDE.md raíz, listá tus proyectos:
```markdown
## Projects
- payments: ./payments/
- auth: ./auth/
- api: ./api/
```
