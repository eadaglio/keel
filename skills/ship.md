# Skill: ship

## English

### Purpose
Commit + review + deploy + verify in one command, with safety checks at each step.
Eliminates the "I forgot to run tests" and "deployed but didn't verify" failure modes.

### The problem it solves
Shipping code involves a sequence that's easy to get wrong under pressure:
stage → commit → test → review → deploy → verify
Skip any step and you create a problem. Ship enforces the sequence every time.

### What ship does

**Step 1: Stage changes**
`git add -u` — staged changes only. Never `git add .` (avoids accidentally committing .env, credentials, etc.)

**Step 2: Generate commit message**
Read the diff and generate a concise commit message:
- Format: `type: brief description`
- Types: feat, fix, refactor, docs, chore, test
- Present to user for confirmation or edit

**Step 3: Run review**
Invoke the `review` skill against the staged diff.
If review finds **BLOCK** issues: abort. Fix before shipping.
If review finds **WARN** issues: show warnings, ask if user wants to proceed.
If review finds no issues: proceed.

**Step 4: Commit**
`git commit -m "[confirmed message]"`

**Step 5: Deploy (optional)**
If the project CLAUDE.md has a deploy command configured:
`deploy_command` from CLAUDE.md → run it

**Step 6: Verify**
If the project CLAUDE.md has verification checks configured:
Run them. Report pass/fail.

**Step 7: Report**
"Shipped: [commit SHA] — [message]. Deployed: [yes/no]. Verified: [pass/fail/skipped]"

### Configuration in project CLAUDE.md
```markdown
## Ship config
deploy_command: ssh user@server "cd /app && git pull && systemctl restart app"
verify_checks:
  - curl -sf https://your-app.com/health
  - python scripts/verify_data.py
```

### Safety rules
- Never `git add .` — always `git add -u` or explicit paths
- Never skip review if it finds BLOCK issues
- Never declare "shipped" if verify fails

---

## Español

### Propósito
Commit + review + deploy + verify en un solo comando, con verificaciones de seguridad en cada paso.
Elimina los modos de falla "me olvidé de correr los tests" y "deployé pero no verifiqué".

### El problema que resuelve
Hacer ship de código implica una secuencia que es fácil de arruinar bajo presión:
stage → commit → test → review → deploy → verify
Saltear cualquier paso crea un problema. Ship fuerza la secuencia cada vez.

### Qué hace ship

**Paso 1: Stagear cambios**
`git add -u` — solo cambios staged. Nunca `git add .` (evita commitear accidentalmente .env, credenciales, etc.)

**Paso 2: Generar mensaje de commit**
Leer el diff y generar un mensaje de commit conciso:
- Formato: `type: descripción breve`
- Types: feat, fix, refactor, docs, chore, test
- Presentar al usuario para confirmación o edición

**Paso 3: Correr review**
Invocar el skill `review` contra el diff staged.
Si review encuentra issues **BLOCK**: abortar. Corregir antes de hacer ship.
Si review encuentra issues **WARN**: mostrar warnings, preguntar si el usuario quiere continuar.
Si review no encuentra issues: continuar.

**Paso 4: Commit**
`git commit -m "[mensaje confirmado]"`

**Paso 5: Deploy (opcional)**
Si el CLAUDE.md del proyecto tiene un deploy command configurado:
`deploy_command` del CLAUDE.md → ejecutarlo

**Paso 6: Verify**
Si el CLAUDE.md del proyecto tiene checks de verificación configurados:
Correrlos. Reportar pass/fail.

**Paso 7: Reportar**
"Shipped: [commit SHA] — [mensaje]. Deployed: [yes/no]. Verified: [pass/fail/skipped]"

### Configuración en el CLAUDE.md del proyecto
```markdown
## Ship config
deploy_command: ssh user@server "cd /app && git pull && systemctl restart app"
verify_checks:
  - curl -sf https://your-app.com/health
  - python scripts/verify_data.py
```

### Reglas de seguridad
- Nunca `git add .` — siempre `git add -u` o paths explícitos
- Nunca saltear review si encuentra issues BLOCK
- Nunca declarar "shipped" si verify falla
