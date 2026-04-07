# Skill: review

## English

### Purpose
Structured code review against the original plan and coding standards.
Used by the `ship` skill automatically, or run manually with `/review`.

### What it checks

**Spec compliance**
- Does the implementation match what was planned?
- Are there features added that weren't requested? (YAGNI violations)
- Are there requirements that were missed?

**Security**
- SQL injection, command injection, path traversal
- Hardcoded credentials or secrets in code
- Unvalidated input at system boundaries (user input, external APIs)
- Insecure deserialization, XXE, SSRF

**Code quality**
- Unused variables or dead code
- Functions doing more than one thing
- Unnecessary complexity
- Missing error handling at system boundaries (not internal code — internal code can fail loudly)

**Data integrity**
- Operations that could corrupt data without a way to recover
- Missing transaction boundaries
- Bulk operations without dry-run option

### Output format

```
REVIEW RESULT: [PASS | WARN | BLOCK]

BLOCK issues (must fix before shipping):
- [file:line] [issue description]

WARN issues (should fix, can proceed with acknowledgment):
- [file:line] [issue description]

Strengths:
- [what was done well]
```

### Integration with ship
When called from `ship`, review operates on the staged diff.
BLOCK → ship aborts.
WARN → ship shows warnings, asks user to confirm before proceeding.
PASS → ship proceeds.

---

## Español

### Propósito
Code review estructurado contra el plan original y los estándares de código.
Lo usa el skill `ship` automáticamente, o se corre manualmente con `/review`.

### Qué verifica

**Cumplimiento del spec**
- ¿La implementación coincide con lo que se planeó?
- ¿Hay features agregadas que no fueron solicitadas? (violaciones de YAGNI)
- ¿Hay requerimientos que se omitieron?

**Seguridad**
- SQL injection, command injection, path traversal
- Credenciales o secrets hardcodeados en el código
- Input no validado en los límites del sistema (input de usuario, APIs externas)
- Deserialización insegura, XXE, SSRF

**Calidad de código**
- Variables sin usar o dead code
- Funciones que hacen más de una cosa
- Complejidad innecesaria
- Manejo de errores faltante en los límites del sistema (no en código interno — el código interno puede fallar ruidosamente)

**Integridad de datos**
- Operaciones que podrían corromper datos sin forma de recuperarlos
- Límites de transacción faltantes
- Operaciones bulk sin opción de dry-run

### Formato de salida

```
REVIEW RESULT: [PASS | WARN | BLOCK]

BLOCK issues (must fix before shipping):
- [file:line] [descripción del issue]

WARN issues (should fix, can proceed with acknowledgment):
- [file:line] [descripción del issue]

Strengths:
- [qué se hizo bien]
```

### Integración con ship
Cuando se llama desde `ship`, review opera sobre el diff staged.
BLOCK → ship aborta.
WARN → ship muestra los warnings, le pregunta al usuario si quiere continuar.
PASS → ship continúa.
