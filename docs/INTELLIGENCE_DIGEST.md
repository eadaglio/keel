# Intelligence Digest / Intelligence Digest

## English

### What it is
A weekly structured summary of what changed in Claude Code and the broader AI development ecosystem.

It answers: What new features should I start using? What bugs were fixed that affected me? What CVEs affect my tools? Are there new patterns the community discovered?

### Why it matters
Claude Code evolves fast — major updates roughly monthly, minor ones weekly.
A methodology optimized for a 3-month-old version may be missing features that cut your token usage in half, or working around bugs that were already fixed.
The digest keeps your setup current with minimal effort.

### Setting up your memory repo

1. Create a private GitHub repository (e.g., `your-username/code-memory`)

2. Clone it to a local path:
```bash
git clone https://github.com/you/code-memory C:/code-memory
# or
git clone https://github.com/you/code-memory ~/code-memory
```

3. Create the directory structure:
```
code-memory/
└── intelligence/
    └── LATEST.md
```

4. Initialize LATEST.md with:
```markdown
# Intelligence Digest — YYYY-MM-DD

## Executive Summary
- No digest yet — run /intelligence to generate the first one

## HIGH / CRITICAL Alerts
None

## Feature Updates
None yet

## Tool & Model Changes
None yet

## What to do
Run /intelligence to generate your first digest
```

5. Configure your session_start_context hook to read from this path, or add the path to your root CLAUDE.md.

### LATEST.md structure

| Section | What goes here |
|---------|---------------|
| **Executive Summary** | 3-5 bullets: most important things this week |
| **HIGH / CRITICAL Alerts** | Security issues, breaking changes — or "None this week" |
| **Feature Updates** | New capabilities, changed defaults, deprecated tools |
| **Tool & Model Changes** | New model releases, tool limit changes, API changes |
| **What to do** | Concrete next actions |

### Connecting to session open

In your `open`/`abrir` skill, add this check:
1. Read `intelligence/LATEST.md` from your memory repo
2. Parse the date from the header `# Intelligence Digest — YYYY-MM-DD`
3. Calculate age in days
4. If age > 7: suggest running `/intelligence` before starting
5. If age ≤ 7: show Executive Summary and any HIGH/CRITICAL alerts

### Running the digest manually

Even without the `intelligence` skill, you can run it manually:
1. Search: "[current month] Claude Code changelog release notes"
2. Search: "[current month] Claude Code CVE security advisory"
3. Search: "Claude Code community patterns tips [current month]"
4. Write findings to LATEST.md using the structure above
5. `git -C /path/to/code-memory add -A && git commit -m "digest: YYYY-MM-DD" && git push`

The `intelligence` skill automates this entirely — see [skills/intelligence.md](../skills/intelligence.md).

### Cadence
- Run weekly (Monday recommended)
- Run whenever `open` reports digest is >7 days old
- Run after any major Claude Code release

---

## Español

### Qué es
Un resumen semanal estructurado de qué cambió en Claude Code y en el ecosistema de desarrollo de IA en general.

Responde: ¿Qué nuevas features debería empezar a usar? ¿Qué bugs que me afectaban fueron corregidos? ¿Qué CVEs afectan mis herramientas? ¿Qué nuevos patrones descubrió la comunidad?

### Por qué importa
Claude Code evoluciona rápido — actualizaciones mayores aproximadamente mensual, menores semanalmente.
Una metodología optimizada para una versión de hace 3 meses puede estar ignorando features que reducen el uso de tokens a la mitad, o trabajando alrededor de bugs que ya fueron corregidos.
El digest mantiene tu setup actualizado con el mínimo esfuerzo.

### Configurar tu repo de memoria

1. Creá un repositorio privado en GitHub (ej: `tu-usuario/code-memory`)

2. Clonarlo a una ruta local:
```bash
git clone https://github.com/vos/code-memory C:/code-memory
# o
git clone https://github.com/vos/code-memory ~/code-memory
```

3. Crear la estructura de directorios:
```
code-memory/
└── intelligence/
    └── LATEST.md
```

4. Inicializar LATEST.md con:
```markdown
# Intelligence Digest — YYYY-MM-DD

## Executive Summary
- No hay digest aún — ejecutá /intelligence para generar el primero

## Alertas HIGH / CRITICAL
Ninguna

## Actualizaciones de features
Ninguna todavía

## Cambios en herramientas y modelos
Ninguno todavía

## Qué hacer
Ejecutá /intelligence para generar tu primer digest
```

5. Configurá tu hook session_start_context para leer desde esta ruta, o agregá la ruta a tu CLAUDE.md raíz.

### Estructura de LATEST.md

| Sección | Qué va acá |
|---------|-----------|
| **Executive Summary** | 3-5 bullets: las cosas más importantes de esta semana |
| **Alertas HIGH / CRITICAL** | Problemas de seguridad, breaking changes — o "Ninguna esta semana" |
| **Actualizaciones de features** | Nuevas capacidades, defaults cambiados, herramientas deprecadas |
| **Cambios en herramientas y modelos** | Nuevos lanzamientos de modelos, cambios en límites de herramientas, cambios de API |
| **Qué hacer** | Próximas acciones concretas |

### Conexión con la apertura de sesión

En tu skill `open`/`abrir`, agregá esta verificación:
1. Leer `intelligence/LATEST.md` desde tu repo de memoria
2. Parsear la fecha del header `# Intelligence Digest — YYYY-MM-DD`
3. Calcular la antigüedad en días
4. Si antigüedad > 7: sugerir ejecutar `/intelligence` antes de empezar
5. Si antigüedad ≤ 7: mostrar Executive Summary y cualquier alerta HIGH/CRITICAL

### Ejecutar el digest manualmente

Incluso sin el skill `intelligence`, podés ejecutarlo manualmente:
1. Buscar: "[mes actual] Claude Code changelog release notes"
2. Buscar: "[mes actual] Claude Code CVE security advisory"
3. Buscar: "Claude Code community patterns tips [mes actual]"
4. Escribir los hallazgos en LATEST.md usando la estructura de arriba
5. `git -C /ruta/a/code-memory add -A && git commit -m "digest: YYYY-MM-DD" && git push`

El skill `intelligence` automatiza esto completamente — ver [skills/intelligence.md](../skills/intelligence.md).

### Cadencia
- Ejecutar semanalmente (se recomienda los lunes)
- Ejecutar cuando `open` reporte que el digest tiene más de 7 días
- Ejecutar después de cualquier lanzamiento mayor de Claude Code
