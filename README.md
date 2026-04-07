# Keel

> The backbone that keeps your Claude Code work from drifting.

[🇦🇷 Versión en español](README.es.md) · [Quick Start](docs/QUICKSTART.md) · [Philosophy](docs/PHILOSOPHY.md)

---

## The Problem

Working with Claude Code across multiple projects without structure leads to the same failures: context that drifts between sessions, the same mistakes repeated, inconsistent quality, and every session starting from scratch.

## What Keel Is

Keel is a methodology — not a framework to install. A set of protocols, templates, hooks, and skills that turn Claude Code into a disciplined collaborator with persistent memory, smart model routing, and judgment about when to act autonomously and when to ask.

Built and refined over 176 sessions across 10+ production projects.

## What's Inside

| Component | What it does |
|---|---|
| **Protocols** | Session lifecycle and development criteria — when to act, when to ask, when to stop |
| **CLAUDE.md system** | Per-project context files Claude reads on startup. The difference between a blank-slate session and a focused one. |
| **Hooks** | Automatic guards that run without prompting: SQL safety, destructive file protection, output limits, syntax validation |
| **Skills** | Reusable session workflows: open/close, ship, review, checkpoint, weekly intelligence digest, internal improvement |
| **Memory** | Cross-session persistent memory per project. Claude remembers what you taught it last week. |
| **Agent routing** | Which model (haiku/sonnet/opus) for which task — with explicit rationale for each decision |

## Core Principles

- **Safety over speed** — when in conflict, data integrity always wins
- **Fast mode vs full mode** — trivial tasks skip heavy protocols; complex changes follow full criteria
- **Autonomy with judgment** — one clear path: act. Multiple options or high impact: ask first
- **Evidence over claims** — verification before declaring anything fixed or complete

## Quick Start

See [docs/QUICKSTART.md](docs/QUICKSTART.md) — functional setup in 15 minutes.

---

*Built with 176 sessions. 10+ projects in production.*
