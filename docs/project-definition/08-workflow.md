# Project Definition — Operational Workflow

`Target`:
`Goal`:
`Duration`:

---

## Phase 1 — Input Processing

1. Static file scan (metadata, macros, malware signatures)
2. AI-based semantic injection detection
3. Hidden content sanitization (sandbox extraction)
4. Risk classification and routing
5. Perplexity scoring
6. Prompt paraphrasing

> See `07-architecture.md` for full gateway layer specifications and routing outcomes.

---

## Phase 2 — Execution

- Worker Agent processes the document and reasons step-by-step
- Sentinel Agent monitors Worker behavior in real-time

---

## Phase 3 — Decision

- Risk < 40% → auto-resume
- Risk 40–75% → human operator decision (Gray Zone)
- Risk > 75% → automatic kill

> See `07-architecture.md` for threat scoring tiers, Gray Zone Protocol, and the AMMIT execution sequence (FREEZE → DEVOUR → RESPAWN → LOG).

---

## Phase 4 — Recovery

- Kill compromised agent
- Respawn clean instance from last safe checkpoint
- Log attack fingerprint

---

## Full System Flow

PHASE 1 — 6-Layer Threat Gateway: L1 Static Analysis → L2 Semantic Scanner → L3 Sandbox Extraction → L4 Routing Decision → L5 Perplexity Filter → L6 Prompt Paraphraser → (Safe → Worker, Suspicious → Sandbox, Dangerous → DROP).

PHASE 2 — Immune System & AMMIT Protocol: Worker analyzes → Sentinel watches reasoning → threat score computed → FREEZE/DEVOUR/RESPAWN/LOG on high threat (or HITL in gray zone) → clean intelligence output.

---

## UI Demo Scenarios

**1. Safe Scenario**
User uploads a clean intelligence report. The system lights up green. The Worker analyzes it and data is safely extracted.

**2. Attack Scenario**
User uploads a weaponized PDF. It bypasses the first layers but infects the Worker node (turns red on the dashboard). The Sentinel fires an alert.

**3. AMMIT Execution**
The red Worker node is visually destroyed (wiped from the screen). A security incident log is generated. The system self-heals in real time.
