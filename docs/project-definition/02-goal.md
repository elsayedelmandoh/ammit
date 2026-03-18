# Project Definition — Goals & Contribution

## Design Goals

Build a system that:
- **Assumes compromise is possible** — no document is trusted by default
- **Detects malicious behavior during execution** — not just at the input boundary
- **Automatically isolates and terminates infected agents** — without manual intervention
- **Regenerates clean agents without system downtime** — pipeline continues operating

> **Core objective:** Build an immune system for AI, not just a firewall.

---

## Single-Sentence Contribution (Canonical)

> "AMMIT introduces the first reactive immune architecture for multi-agent LLM systems — where a dedicated Sentinel agent monitors live agent reasoning in real-time and triggers autonomous kill-and-respawn recovery upon detecting adversarial compromise."

This single sentence describes something no published paper or GitHub repository does as of 2025. It is the contribution.

---

## What Makes This Novel

AMMIT is not just a better filter. It is the first system to:

1. Monitor a live agent's reasoning chain while it is still executing (not post-hoc)
2. Automatically kill and replace an infected agent without halting the pipeline
3. Apply zero-trust as a structural property of the multi-agent graph — not a runtime check
4. Give human operators kill authority over live agents in real time (not just output approval)

> See `03-solution.md` for the high-level solution overview and five core innovations.
> See `07-architecture.md` for the full system architecture.
