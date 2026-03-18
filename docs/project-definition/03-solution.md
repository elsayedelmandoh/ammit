# Project Definition — Solution Overview

AMMIT consists of three integrated layers that together form a reactive immune system for multi-agent LLM pipelines.

## Layer 1 — Prevention (Guardrail Gateway)

A 6-layer input filtration pipeline that reduces attack surface before any LLM processes the document. Includes static analysis, semantic injection detection, sandbox extraction, routing, perplexity filtering, and prompt paraphrasing.

## Layer 2 — Detection (Sentinel Agent)

A dedicated AI agent that monitors the Worker's live reasoning chain in real-time — watching for behavioral anomalies, not content. It does not read the source document. It acts while the Worker is still thinking, before any infected output reaches the system.

## Layer 3 — Recovery (Kill & Respawn)

When malicious behavior is detected, the Orchestrator executes the AMMIT Protocol: freeze the Worker, wipe its memory, respawn a clean instance, and resume from the last safe checkpoint — all without halting the intelligence pipeline.

---

## Five Core Innovations

1. **The Immune System Metaphor** — Biological immune system model applied to AI agent security for the first time
2. **Real-Time LLM Behavioral Monitoring** — Sentinel watches live agent reasoning mid-execution, not post-hoc
3. **Stateful Self-Healing** — Kill, wipe, and respawn an infected agent automatically without pipeline downtime
4. **Zero-Trust as Architecture** — Distrust baked into graph topology, not bolted on as a runtime filter
5. **Human-in-the-Loop for Threat Triage** — Operator authorizes kill commands against live agents, not just output approval

> See `07-architecture.md` for full implementation details, the AMMIT execution sequence, and threat scoring tiers.
