# Development Protocol / Protocolo de Desarrollo

## English

Load when the task involves writing or modifying code, fixing bugs, or implementing features.
Do NOT load for DB queries, exploring data, questions about code, or trivial tasks.

### Acceptance Criteria Before Coding (AUTOMATIC)
Before implementing a fix or new feature, LIST explicitly:
1. **What must happen**: concrete expected result
2. **What must NOT happen**: side effects to avoid
3. **How to verify**: which command/page/test to run after
4. **Test data**: what data exists to validate

If the request is ambiguous, ask BEFORE coding.
Does NOT apply to trivial changes (typos, adding a field, CSS).

### Implementation Plan (AUTOMATIC)
For tasks spanning **3+ files or multiple steps**, create a numbered plan before coding.
Work in order, verify each step before proceeding. If a step fails, fix before continuing.
Does NOT apply to 1-2 file bug fixes.

### Approach Before Implementing (AUTOMATIC)
For non-trivial features or changes, propose **2 approaches with tradeoffs** before implementing.
Wait for user approval. Does NOT apply to obvious bug fixes.

### File Operations (AUTOMATIC)
Before moving, renaming, or reorganizing files:
1. Map ALL references with `grep -r 'filename' .`
2. Update references in the same step as the moves
3. Verify the app starts without import/404 errors

**NEVER** delete files during cleanup without user confirmation.

### Environment Verification (AUTOMATIC)
1. Verify which ENVIRONMENT the component runs in (local vs VM vs cloud)
2. **NEVER declare a fix applied** without confirming it was deployed to the correct environment
3. Before editing env vars or config: verify which endpoint/client is actually used in the code

### Bug Investigation (AUTOMATIC)
1. **Verify independently against source data** — don't assume external reports are correct
2. **Trace the data through the full pipeline** (source → transform → output)
3. **Identify the correct field** before coding — field errors waste cycles

If there's ambiguity about which field/data/logic to use, **ask the user BEFORE coding**.

### Course Corrections (AUTOMATIC)
If Claude went the wrong way or did something slightly wrong:
- **Prefer**: edit the original message + regenerate — replaces the bad exchange completely, no history cost
- **Avoid**: follow-up correction message — stacks permanently on history, costs extra tokens

Applies to direction corrections. Does NOT apply when you want to build on the result (then a follow-up is correct).

### Post-Task Suggestions (AUTOMATIC)
- If 3+ files were modified or a critical file was touched: suggest `/review`
- If the project has a VM configured: suggest `/deploy` (not if the change was trivial)

---

## Español

Cargar cuando la tarea involucre escribir o modificar codigo, fixear bugs, o implementar features.
NO cargar para queries a BD, explorar datos, preguntas sobre el codigo, o tareas triviales.

### Criterios de aceptacion antes de codear (AUTOMATICO)
Antes de implementar un fix o feature nueva, LISTAR explicitamente:
1. **Que debe pasar**: resultado esperado concreto
2. **Que NO debe pasar**: efectos secundarios a evitar
3. **Como verificarlo**: que comando/pagina/test se va a ejecutar despues
4. **Datos de prueba**: que datos existen para validar

Si el pedido es ambiguo, **preguntar ANTES de codear**.
NO aplica a cambios triviales (typos, agregar un campo, CSS).

### Plan de implementacion (AUTOMATICO)
Para tareas de **3+ archivos o multiples pasos**, crear plan numerado antes de codear.
Trabajar en orden, verificar cada paso antes de avanzar. Si un paso falla, corregir antes de seguir.
NO aplica a bug fixes de 1-2 archivos.

### Approach antes de implementar (AUTOMATICO)
Para features o cambios no triviales, proponer **2 approaches con tradeoffs** antes de implementar.
Esperar aprobacion del usuario. NO aplica a bug fixes obvios.

### Operaciones de archivos (AUTOMATICO)
Antes de mover, renombrar, o reorganizar archivos:
1. Mapear TODAS las referencias con `grep -r 'nombre_archivo' .`
2. Actualizar referencias en el mismo paso que los movimientos
3. Verificar que la app arranca sin errores de import/404

**NUNCA** borrar archivos durante cleanup sin confirmacion del usuario.

### Verificacion de entorno antes de actuar (AUTOMATICO)
1. Verificar en QUE ENTORNO corre el componente (local vs VM vs NAS)
2. **NUNCA declarar un fix como aplicado** sin confirmar que se desplego al entorno correcto
3. Antes de editar env vars o config: verificar en el codigo que endpoint/cliente se usa realmente

### Investigacion de bugs (AUTOMATICO)
1. **Verificar independientemente contra datos fuente** — no asumir que reportes externos son correctos
2. **Trazar el dato por todo el pipeline** (fuente -> transformacion -> salida)
3. **Identificar el campo correcto** antes de codear — errores de campo causan ciclos desperdiciados

Si hay ambiguedad sobre que campo/dato/logica usar, **preguntar al usuario ANTES**.

### Correcciones de rumbo (AUTOMATICO)
Si Claude fue por el camino incorrecto o hizo algo levemente mal:
- **Preferir**: editar el mensaje original + regenerar — reemplaza el intercambio malo completamente, sin costo de historial
- **Evitar**: mandar follow-up de correccion — apila sobre el historial permanentemente y cuesta tokens adicionales

Aplica a correcciones de direccion. No aplica cuando se quiere construir sobre el resultado (ahi si conviene follow-up).

### Sugerencias post-tarea (AUTOMATICO)
- Si se modificaron 3+ archivos o se toco archivo critico: sugerir `/review`
- Si el proyecto tiene VM configurada: sugerir `/deploy` (no si fue trivial)
