# Keel

> La quilla que mantiene tu trabajo con Claude Code en curso.

[🇺🇸 English version](README.md) · [Quick Start](docs/QUICKSTART.md) · [Filosofía](docs/PHILOSOPHY.md)

---

## El Problema

Trabajar con Claude Code en múltiples proyectos sin estructura lleva siempre a los mismos problemas: contexto que se pierde entre sesiones, los mismos errores repetidos, calidad inconsistente, y cada sesión comenzando desde cero.

## Qué es Keel

Keel es una metodología — no un framework para instalar. Un conjunto de protocolos, templates, hooks y skills que convierten Claude Code en un colaborador disciplinado con memoria persistente, routing inteligente de modelos, y criterio para saber cuándo actuar de forma autónoma y cuándo preguntar.

Construido y refinado en 176 sesiones en 10+ proyectos en producción.

## Qué incluye

| Componente | Qué hace |
|---|---|
| **Protocolos** | Ciclo de vida de sesión y criterios de desarrollo — cuándo actuar, cuándo preguntar, cuándo parar |
| **Sistema CLAUDE.md** | Archivos de contexto por proyecto que Claude lee al iniciar. La diferencia entre una sesión en blanco y una enfocada. |
| **Hooks** | Guardas automáticas que corren sin prompting: seguridad SQL, protección de archivos, límites de output, validación de sintaxis |
| **Skills** | Workflows de sesión reutilizables: abrir/cerrar, ship, review, checkpoint, digest de inteligencia semanal, mejora interna |
| **Memoria** | Memoria persistente entre sesiones por proyecto. Claude recuerda lo que le enseñaste la semana pasada. |
| **Routing de agentes** | Qué modelo (haiku/sonnet/opus) para qué tarea — con rationale explícito para cada decisión |

## Principios fundamentales

- **Seguridad sobre velocidad** — ante conflicto, la integridad de datos siempre gana
- **Modo rápido vs modo completo** — tareas triviales saltan protocolos pesados; cambios complejos siguen criterios completos
- **Autonomía con criterio** — un camino claro: actuar. Múltiples opciones o impacto alto: preguntar primero
- **Evidencia sobre claims** — verificación antes de declarar algo arreglado o terminado

## Quick Start

Ver [docs/QUICKSTART.md](docs/QUICKSTART.md) — setup funcional en 15 minutos.

---

*Construido con 176 sesiones. 10+ proyectos en producción.*
