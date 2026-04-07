# Skill: intelligence

## English

### Purpose
Weekly external improvement: stay current on Claude Code changes, new capabilities, security advisories, and community patterns.
Without regular updates, your methodology optimizes for a version of Claude Code that no longer exists.

### What it does
1. Search for Claude Code changelog entries and release notes since last digest
2. Search for community discussions about new patterns or gotchas
3. Search for security advisories related to AI coding tools and your stack
4. Synthesize into a structured digest written to `intelligence/LATEST.md` in your memory repo
5. Commit and push the memory repo

### LATEST.md structure
```markdown
# Intelligence Digest — YYYY-MM-DD

## Executive Summary
[3-5 bullets: most important things this week]

## HIGH / CRITICAL Alerts
[Security issues, breaking changes — or "None this week"]

## Feature Updates
[New capabilities, changed defaults, deprecated tools]

## Tool & Model Changes
[New model releases, tool changes, API updates]

## What to do
[Concrete next actions: update this setting, try this feature, review this risk]
```

### Integration with session open
The `open`/`abrir` skill checks digest age at session start:
- Age ≤ 7 days: show Executive Summary + any HIGH/CRITICAL alerts
- Age > 7 days: suggest running `/intelligence` before starting

### Setup
1. Create a private GitHub repo (e.g., `your-username/code-memory`)
2. Clone it locally: `git clone https://github.com/you/code-memory C:/code-memory`
3. Create `intelligence/LATEST.md` with the structure above
4. Set `INTELLIGENCE_REPO_PATH` in your environment or configure in CLAUDE.md

Full setup guide: [docs/INTELLIGENCE_DIGEST.md](../docs/INTELLIGENCE_DIGEST.md)

### When to run
- Every Monday (recommended)
- When `open` reports digest is >7 days old
- After a major Claude Code release

---

## Español

### Propósito
Mejora externa semanal: mantenerse actualizado sobre cambios en Claude Code, nuevas capacidades, advisories de seguridad, y patrones de la comunidad.
Sin actualizaciones regulares, tu metodología optimiza para una versión de Claude Code que ya no existe.

### Qué hace
1. Buscar entradas del changelog y release notes de Claude Code desde el último digest
2. Buscar discusiones de la comunidad sobre nuevos patrones o gotchas
3. Buscar security advisories relacionados con herramientas de AI coding y tu stack
4. Sintetizar en un digest estructurado escrito en `intelligence/LATEST.md` en tu memory repo
5. Commitear y pushear el memory repo

### Estructura de LATEST.md
```markdown
# Intelligence Digest — YYYY-MM-DD

## Executive Summary
[3-5 bullets: las cosas más importantes de esta semana]

## HIGH / CRITICAL Alerts
[Issues de seguridad, breaking changes — o "None this week"]

## Feature Updates
[Nuevas capacidades, defaults cambiados, herramientas deprecadas]

## Tool & Model Changes
[Nuevos releases de modelos, cambios de herramientas, actualizaciones de API]

## What to do
[Próximas acciones concretas: actualizar este setting, probar esta feature, revisar este riesgo]
```

### Integración con session open
El skill `open`/`abrir` verifica la antigüedad del digest al inicio de sesión:
- Antigüedad ≤ 7 días: mostrar Executive Summary + cualquier alerta HIGH/CRITICAL
- Antigüedad > 7 días: sugerir correr `/intelligence` antes de empezar

### Setup
1. Crear un repo privado de GitHub (ej., `tu-usuario/code-memory`)
2. Clonarlo localmente: `git clone https://github.com/vos/code-memory C:/code-memory`
3. Crear `intelligence/LATEST.md` con la estructura de arriba
4. Setear `INTELLIGENCE_REPO_PATH` en tu entorno o configurar en CLAUDE.md

Guía de setup completa: [docs/INTELLIGENCE_DIGEST.md](../docs/INTELLIGENCE_DIGEST.md)

### Cuándo correrlo
- Cada lunes (recomendado)
- Cuando `open` reporta que el digest tiene más de 7 días
- Después de un release mayor de Claude Code
