# Project Definition — Quickstart

**AMMIT** (named after the Ancient Egyptian mythological beast that devours the corrupted hearts of the dead) is a self-healing multi-agent intelligence system with active threat immunity.

> "AMMIT introduces the first reactive immune architecture for multi-agent LLM systems — where a dedicated Sentinel agent monitors live agent reasoning in real-time and triggers autonomous kill-and-respawn recovery upon detecting adversarial compromise."

> See `02-goal.md` for the full goal statement and contribution.

---

## Core Innovations (Summary)

1. Reactive Immune Response — detect, kill, and self-heal in a live running graph
2. LLM Watching LLM — Sentinel monitors Worker reasoning mid-execution, not post-hoc
3. Zero-Trust MAS Design — distrust is structural, baked into graph topology
4. Stateful Self-Healing — kill, wipe, respawn without pipeline downtime
5. Human-in-the-Loop Threat Triage — operator authorizes kill commands against live agents

---

## This Folder

| File | Contents |
|------|----------|
| `01-problem.md` | Problem statement, prompt injection, existing guardrail limitations |
| `02-goal.md` | Design goals and single-sentence contribution |
| `03-solution.md` | High-level 3-layer solution overview and 5 innovations |
| `04-dataset.md` | Datasets used for training and evaluation |
| `05-constraints.md` | System constraints (offline, zero-trust, military domain) |
| `06-stack.md` | Full tech stack |
| `07-architecture.md` | Complete system architecture (canonical reference) |
| `08-workflow.md` | Operational workflow and UI demo scenarios |
| `09-structure.md` | Code directory structure |

> See `06-stack.md` for the full tech stack detail.
