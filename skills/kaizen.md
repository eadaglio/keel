# Skill: kaizen

## English

### Purpose
Internal improvement cycle: periodically review and improve the methodology itself.
Intelligence (external) + Kaizen (internal) = a system that gets better over time.

### What it does
1. **Audit CLAUDE.md files**: Are the rules still accurate? Any outdated references? Any new rules to add from recent Applied Learning bullets?
2. **Review hooks**: Are they triggering correctly? Any false positives blocking normal work? Any new guard-worthy patterns discovered?
3. **Review skills**: Are the workflows still accurate? Any steps that always fail or need updating?
4. **Review protocols**: SESSION.md and DEVELOPMENT.md — still matching actual behavior?
5. **Check PROCESS_BENCHMARKS.json**: Are the timings still accurate? Any unmeasured processes?
6. **Produce improvement list**: Prioritized list of changes with rationale

### Output format
```
KAIZEN REPORT — [DATE]

High priority (do now):
- [Change] — [Why: what's wrong, what it fixes]

Medium priority (do this week):
- [Change] — [Why]

Low priority (backlog):
- [Change] — [Why]

No action needed:
- [Component]: still accurate
```

### Kaizen vs intelligence
| | Intelligence | Kaizen |
|---|---|---|
| **Focus** | External: what changed in Claude Code | Internal: what should change in your setup |
| **Frequency** | Weekly | Monthly |
| **Source** | Web search, changelogs, CVEs | Your own sessions, Applied Learning bullets |
| **Output** | digest in memory repo | Changes to CLAUDE.md, hooks, skills |

### When to run
- Monthly (first session of the month)
- After a painful session where the methodology failed you
- After accumulating 10+ Applied Learning bullets in CLAUDE.md

---

## Español

### Propósito
Ciclo de mejora interna: revisar y mejorar periódicamente la metodología en sí misma.
Intelligence (externo) + Kaizen (interno) = un sistema que mejora con el tiempo.

### Qué hace
1. **Auditar los archivos CLAUDE.md**: ¿Las reglas siguen siendo precisas? ¿Alguna referencia desactualizada? ¿Alguna regla nueva para agregar de los bullets recientes de Applied Learning?
2. **Revisar hooks**: ¿Están disparando correctamente? ¿Algún falso positivo que bloquea trabajo normal? ¿Algún patrón nuevo que valga la pena guardar?
3. **Revisar skills**: ¿Los workflows siguen siendo precisos? ¿Algún paso que siempre falla o necesita actualización?
4. **Revisar protocolos**: SESSION.md y DEVELOPMENT.md — ¿siguen coincidiendo con el comportamiento real?
5. **Verificar PROCESS_BENCHMARKS.json**: ¿Los tiempos siguen siendo precisos? ¿Algún proceso sin medir?
6. **Producir lista de mejoras**: Lista priorizada de cambios con justificación

### Formato de salida
```
KAIZEN REPORT — [FECHA]

High priority (do now):
- [Cambio] — [Por qué: qué está mal, qué corrige]

Medium priority (do this week):
- [Cambio] — [Por qué]

Low priority (backlog):
- [Cambio] — [Por qué]

No action needed:
- [Componente]: still accurate
```

### Kaizen vs intelligence
| | Intelligence | Kaizen |
|---|---|---|
| **Focus** | Externo: qué cambió en Claude Code | Interno: qué debería cambiar en tu setup |
| **Frequency** | Semanal | Mensual |
| **Source** | Web search, changelogs, CVEs | Tus propias sesiones, bullets de Applied Learning |
| **Output** | digest en memory repo | Cambios en CLAUDE.md, hooks, skills |

### Cuándo correrlo
- Mensualmente (primera sesión del mes)
- Después de una sesión dolorosa donde la metodología te falló
- Después de acumular 10+ bullets de Applied Learning en CLAUDE.md
