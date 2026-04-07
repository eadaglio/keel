# Skills Catalog / Catálogo de Skills

## English

Skills are reusable workflow definitions that Claude Code loads on demand.
Each skill tells Claude *how* to approach a specific type of task — the process, not the destination.

Create a skill by making a directory `~/.claude/skills/skill-name/` with a markdown file inside.
Claude Code loads it when you type `/skill-name`.

### Session Lifecycle

| Skill | What it does | Detailed spec |
|-------|-------------|---------------|
| `open` / `abrir` | Initialize session: check open issues, load project state, confirm environment | [abrir-cerrar.md](abrir-cerrar.md) |
| `close` / `cerrar` | Close session: save state, commit, update memory, suggest next steps | [abrir-cerrar.md](abrir-cerrar.md) |
| `checkpoint` | Mid-session save: commit current work, update PROJECT_STATUS | [checkpoint.md](checkpoint.md) |
| `project` / `proyecto` | Switch project context without changing CWD | [proyecto.md](proyecto.md) |

### Quality & Delivery

| Skill | What it does | Detailed spec |
|-------|-------------|---------------|
| `ship` | Commit + review + deploy + verify in one command | [ship.md](ship.md) |
| `review` | Structured code review against plan and coding standards | [review.md](review.md) |
| `deploy` | Deploy to VM/server with rollback support | — |
| `verify` | Post-deploy health checks and data integrity | — |

### Intelligence & Improvement

| Skill | What it does | Detailed spec |
|-------|-------------|---------------|
| `intelligence` | Weekly external digest: Claude Code updates, CVEs, new features | [intelligence.md](intelligence.md) |
| `kaizen` | Internal improvement cycle: review hooks, skills, protocols, CLAUDE.md | [kaizen.md](kaizen.md) |
| `insight` | Deep analysis of patterns across sessions | — |
| `audit` | Compare Claude Code versions, detect prompt/tool changes | — |

### Operations

| Skill | What it does | Detailed spec |
|-------|-------------|---------------|
| `sync` | Sync files/DBs between local, VMs, and storage | — |
| `operaciones` | Dry-run/live/verify pattern for risky bulk operations | — |
| `backup-db` | Backup databases with integrity verification | — |
| `report` | Generate and export structured reports | — |
| `new-project` | Onboard a new project: create CLAUDE.md, PROJECT_STATUS, memory | — |

### Status & Context

| Skill | What it does | Detailed spec |
|-------|-------------|---------------|
| `status` | System and project health overview | — |
| `vm-health` | VM connectivity and resource check | — |
| `recap` | Session summary in one message | — |
| `lint` | Lint CLAUDE.md files, hooks, and MCP configs for issues | — |

---

Skills marked with `—` in the spec column can be implemented by following the patterns in the detailed specs. Start with `open`/`close` — they're the highest ROI.

---

## Español

Los skills son definiciones de flujo de trabajo reutilizables que Claude Code carga bajo demanda.
Cada skill le dice a Claude *cómo* abordar un tipo específico de tarea — el proceso, no el destino.

Para crear un skill, crear un directorio `~/.claude/skills/nombre-skill/` con un archivo markdown adentro.
Claude Code lo carga cuando escribís `/nombre-skill`.

### Ciclo de sesión

| Skill | Qué hace | Spec detallada |
|-------|----------|----------------|
| `open` / `abrir` | Inicializar sesión: revisar issues abiertos, cargar estado del proyecto, confirmar entorno | [abrir-cerrar.md](abrir-cerrar.md) |
| `close` / `cerrar` | Cerrar sesión: guardar estado, commitear, actualizar memoria, sugerir próximos pasos | [abrir-cerrar.md](abrir-cerrar.md) |
| `checkpoint` | Guardado a mitad de sesión: commitear trabajo actual, actualizar PROJECT_STATUS | [checkpoint.md](checkpoint.md) |
| `project` / `proyecto` | Cambiar contexto de proyecto sin cambiar el CWD | [proyecto.md](proyecto.md) |

### Calidad y entrega

| Skill | Qué hace | Spec detallada |
|-------|----------|----------------|
| `ship` | Commit + review + deploy + verify en un solo comando | [ship.md](ship.md) |
| `review` | Code review estructurado contra el plan y los estándares de código | [review.md](review.md) |
| `deploy` | Deploy a VM/servidor con soporte de rollback | — |
| `verify` | Health checks post-deploy e integridad de datos | — |

### Inteligencia y mejora

| Skill | Qué hace | Spec detallada |
|-------|----------|----------------|
| `intelligence` | Digest semanal externo: actualizaciones de Claude Code, CVEs, nuevas features | [intelligence.md](intelligence.md) |
| `kaizen` | Ciclo de mejora interna: revisar hooks, skills, protocolos, CLAUDE.md | [kaizen.md](kaizen.md) |
| `insight` | Análisis profundo de patrones entre sesiones | — |
| `audit` | Comparar versiones de Claude Code, detectar cambios en prompts/tools | — |

### Operaciones

| Skill | Qué hace | Spec detallada |
|-------|----------|----------------|
| `sync` | Sincronizar archivos/BDs entre local, VMs y almacenamiento | — |
| `operaciones` | Patrón dry-run/live/verify para operaciones bulk riesgosas | — |
| `backup-db` | Backup de bases de datos con verificación de integridad | — |
| `report` | Generar y exportar reportes estructurados | — |
| `new-project` | Onboarding de proyecto nuevo: crear CLAUDE.md, PROJECT_STATUS, memoria | — |

### Estado y contexto

| Skill | Qué hace | Spec detallada |
|-------|----------|----------------|
| `status` | Resumen de salud del sistema y del proyecto | — |
| `vm-health` | Verificación de conectividad y recursos de la VM | — |
| `recap` | Resumen de sesión en un mensaje | — |
| `lint` | Lintear archivos CLAUDE.md, hooks y configs MCP en busca de problemas | — |

---

Los skills marcados con `—` en la columna de spec se pueden implementar siguiendo los patrones de las specs detalladas. Empezar con `open`/`close` — son los de mayor ROI.
