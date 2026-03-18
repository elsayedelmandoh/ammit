# AMMIT Docs Refactor Design
**Date:** 2026-03-18
**Scope:** Deduplicate and populate all markdown files under `docs/project-definition/`, `docs/research/`, `docs/planning/`, and `docs/results/`. No folder structure changes, same file count.
**Out of scope (leave untouched):** `docs/api/`, `docs/paper/`, `docs/presentation/`, `docs/itc-2026/`, `docs/skills/`, `docs/prev-docs/`, all PDFs and image files.
**Rule:** Strict single source. Each piece of information lives in exactly one file. Other files get a one-line cross-reference in the format: `> See [filename] for [topic].`

---

## Cross-Reference Format (Standard)

All cross-references use this blockquote format:
```
> See `07-architecture.md` for full implementation details and the AMMIT execution sequence.
```

---

## Content Map: `docs/project-definition/`

### `00-quickstart.md` — Project Overview (Navigation Index)
- Project name origin (AMMIT — Egyptian mythological beast)
- One-paragraph project summary (what AMMIT is and does)
- Core innovations list (one line each, no detail)
- Cross-references to all other files in this folder for details
- Tech stack summary (one line, cross-reference `06-stack.md`)
- **Strip:** single-sentence contribution (cross-reference `02-goal.md`), full tech stack detail (cross-reference `06-stack.md`)

### `01-problem.md` — Problem Statement
- Prompt injection definition
- Jailbreak attacks definition
- Limitations of existing guardrails (pre-execution only, fail silently, no recovery)
- Tactical environment vulnerability (hidden payload scenario)
- The need statement

### `02-goal.md` — Goals & Contribution
- Design goals (assume compromise, detect during execution, isolate, regenerate)
- Single-sentence contribution (CANONICAL HOME)
- Core objective quote

### `03-solution.md` — High-Level Solution Overview
- 3-layer overview only: Prevention / Detection / Recovery (2–3 sentences each)
- 5 core innovations list (one line each)
- **Strip:** full AMMIT execution sequence (FREEZE/DEVOUR/RESPAWN/LOG) — replace with: `> See \`07-architecture.md\` for full implementation details and the AMMIT execution sequence.`
- **Strip:** Phase 1/Phase 2 system flow detail — same cross-reference
- **Strip:** adversarial preprocessing sublayer detail — same cross-reference

### `04-dataset.md` — Datasets
- HackAPrompt dataset (description + relevance to DeBERTa fine-tuning)
- Tensor Trust dataset (description + relevance)
- JailbreakBench / JBB-Behaviors dataset (description + relevance)
- Military/intelligence injection corpus (to be created — rationale + collection plan)
- DeBERTa fine-tuning data plan
- Source: Innovation-Report.pdf section "What Needs to Be Built"

### `05-constraints.md` — Constraints
- Local/offline requirement (Ollama — no external API calls, air-gapped deployment)
- Zero-trust structural constraints (no shared memory between agents, Orchestrator-only kill authority, Sentinel never receives source document)
- Military domain privacy constraints (no cloud processing, data sovereignty)
- Hardware considerations (local LLM inference requirements)
- Source: derived from architecture principles in ammit-architecture.pdf

### `06-stack.md` — Tech Stack
- LLMs: Worker → Llama 3 via Ollama, Sentinel → Mistral via Ollama
- Adversarial defense models: GPT-2 (perplexity scoring), FLAN-T5 (prompt paraphrasing), DeBERTa HuggingFace (semantic scanner)
- Orchestration: LangGraph — brief conceptual explanation of State / Nodes / Edges only
- Backend: Python/FastAPI, Redis (state & checkpoints), PostgreSQL (incident logs), Docker (agent isolation)
- Frontend: **Streamlit** (Command Dashboard) — NOTE: current file incorrectly lists React; correct to Streamlit
- Document ingestion: PyMuPDF, pdfplumber
- **Strip:** "Why LangGraph fits" rationale block → move to `07-architecture.md`
- **Strip:** CAMEL integration section → move to `07-architecture.md`
- **Cross-reference:** `> See \`07-architecture.md\` for why LangGraph was chosen and how CAMEL patterns are applied.`

### `07-architecture.md` — System Architecture (CANONICAL HOME)
Pull in all duplicated arch content from `03-solution.md`, `06-stack.md`, `08-workflow.md`:
- Zero-trust principles and structural enforcement (no shared memory, Sentinel cannot execute tools, Orchestrator-only kill)
- Core components list (User, Guardrail Gateway, Perplexity Filter, Prompt Paraphraser, Orchestrator, Worker Agent, Sentinel Agent, Kill Controller, Logging System, HITL Interface)
- Phase 1: 4-Layer Threat Gateway (L1 Static Analysis, L2 Semantic Scanner, L3 Sandbox Extraction, L4 Routing Decision, L5 Perplexity Filter, L6 Prompt Paraphraser) with routing outcomes
- Phase 2: Immune System (Worker Agent role, Sentinel Agent role, Kill Switch, HITL)
- What the Sentinel monitors (tool calls, persona shifts, instruction overrides, contradictions, perplexity spikes)
- Threat scoring tiers: < 40% auto-resume, 40–75% gray zone HITL, > 75% auto-kill
- Gray Zone Protocol (full detail — CANONICAL HOME)
- **AMMIT execution sequence — CANONICAL HOME:** FREEZE → DEVOUR → RESPAWN → LOG (full step-by-step detail)
- CAMEL / inception prompting integration and how it maps to Worker/Sentinel roles
- Why LangGraph fits this architecture (state-machine orchestration, HITL support, zero-trust design, persistence/checkpoints)
- **Strip:** build roadmap (4-week schedule) — it appears twice in the current file; remove entirely, canonical home is `planning/02-timeline.md`

### `08-workflow.md` — Operational Workflow
- Target / Goal / Duration fields
- Phase 1–4 operational steps (brief bullet list only)
- **Strip:** full Gray Zone Protocol block → replace with: `> See \`07-architecture.md\` for threat scoring tiers and Gray Zone Protocol details.`
- **Strip:** full AMMIT execution sequence block → replace with: `> See \`07-architecture.md\` for the AMMIT execution sequence (FREEZE → DEVOUR → RESPAWN → LOG).`
- UI demo scenarios (Safe Scenario, Attack Scenario, AMMIT Execution) — keep these, they are workflow/operational content
- Full system flow compact one-liner (PHASE 1 → PHASE 2 summary)

### `09-structure.md` — Project Directory Structure
- Component hierarchy diagram (User → Guardrail Gateway → Orchestrator → Worker/Sentinel)
- Planned code directory structure:
  - `src/` — main source (contains `gateway/`, `agents/`, `orchestrator/`, `models/`, `logging/` subdirs)
  - `dashboard/` — Streamlit Command Dashboard
  - `data/` — datasets (HackAPrompt, Tensor Trust, JailbreakBench, military corpus)
  - `training/` — DeBERTa fine-tuning scripts
  - `tests/` — full test suite
  - `docs/` — project documentation
- Brief one-line description of each module
- Source: derive from architecture components in `ammit-architecture.pdf`

---

## Content Map: `docs/research/`

### `00-quickstart.md` — Research Index
- One-paragraph summary of the research landscape
- Cross-references to `01-related-work.md` and `02-references.md`
- Currently empty — populate as a brief navigation stub

### `01-related-work.md` — Related Work
Populate from Innovation-Report.pdf and `02-references.md`:
- Comparison table: existing SOTA vs AMMIT contributions (5 rows from Innovation-Report.pdf)
- Per-tool analysis: Rebuff, garak, GuardrailsAI, LangGraph, JailbreakBench, OpenSandbox
- Per-paper analysis: CAMEL, Baseline Defenses, Formalizing Prompt Injection
- Why each existing approach falls short compared to AMMIT

### `02-references.md` — References (NO CHANGE)
Already complete with GitHub links and paper summaries. The two Arabic-language paper summaries are kept as-is (they are the author's research notes in their native language and are not inconsistent with the file's purpose as a personal reference document).

### `03-research-notes.md` — Research Notes (NO CHANGE)
Personal notes/to-do log. No edits.

---

## Content Map: `docs/planning/`

### `00-quickstart.md` — Planning Index
- Currently empty — populate as a brief navigation stub pointing to `01-proposal.md` and `02-timeline.md`

### `01-proposal.md` — Project Proposal
Populate from Innovation-Report.pdf:
- Project pitch and overview
- The 5 core innovations with full descriptions (these live here for proposal context, not in `03-solution.md`)
- Single-sentence contribution (cross-reference `project-definition/02-goal.md` as canonical)
- What needs to be built (component list from Innovation-Report.pdf section 4)

### `02-timeline.md` — Build Timeline
Populate from ammit-architecture.pdf (primary source — do not use `07-architecture.md` as source since the roadmap block will be stripped from it):
- 4-week build roadmap:
  - Week 1: Gateway (L1–L4) + DeBERTa fine-tuning on adversarial datasets
  - Week 2: Worker + Sentinel in LangGraph, behavioral baseline logging, state graph wiring
  - Week 3: AMMIT Protocol (freeze/kill/respawn), HITL interrupt logic, incident logging
  - Week 4: Streamlit dashboard, demo scenarios, evaluation & QA

---

## Content Map: `docs/results/`

### `00-quickstart.md` — Results Index
- Currently empty — populate as a brief navigation stub pointing to all result files

### `01-evaluation.md` — Evaluation Criteria
Populate from Innovation-Report.pdf ("Novel Research Contribution" section):
- Detection accuracy (true positive rate for adversarial inputs)
- False positive rate (clean inputs incorrectly flagged)
- Respawn latency (time from kill to clean agent resumption)
- Benchmark methodology (HackAPrompt / Tensor Trust / military corpus)

### `02-testing.md` — Testing Plan
Populate from `08-workflow.md` UI demo scenarios:
- Safe scenario test (clean document → green path, Worker extracts successfully)
- Attack scenario test (weaponized PDF → infection detected, node turns red)
- Gray zone test (ambiguous threat 40–75% → HITL alert fires)
- AMMIT protocol recovery test (kill → respawn → resume from last safe checkpoint)

### `03-performance-comparison.md` — Performance Comparison
Populate from Innovation-Report.pdf comparison table (5 rows):
- AMMIT vs Rebuff / NeMo-Guardrails (static filter vs reactive immune response)
- AMMIT vs LLM-as-judge (post-hoc evaluation vs live Sentinel mid-execution)
- AMMIT vs AutoGen / CrewAI (trust-by-default vs zero-trust topology)
- AMMIT vs general adversarial datasets vs military injection corpus
- AMMIT HITL vs standard HITL (output approval vs kill command authority)

### `04-results-analysis.md` — Results Analysis Framework
Structure placeholder for experimental results (to be filled after experiments run):
- Metrics tracking table (columns: scenario, detection accuracy, FPR, respawn latency)
- Analysis methodology section
- Expected vs observed behavior sections
- Anomaly notes section

### `05-future-work.md` — Future Work
Populate from Innovation-Report.pdf:
- Military injection corpus expansion and potential public release
- Sentinel fine-tuning on domain-specific behavioral data
- Multi-agent graph scaling (multiple Workers, multiple Sentinels)
- Red team evaluation against adaptive adversaries
- Formal academic publication pathway

---

## Execution Order

1. **`project-definition/07-architecture.md`** first — strip roadmap, pull in arch content from other files; this is the canonical destination for most stripped content
2. **`project-definition/03-solution.md`** — strip execution sequence and system flow, add cross-reference
3. **`project-definition/06-stack.md`** — fix React→Streamlit, strip rationale/CAMEL, add cross-reference
4. **`project-definition/08-workflow.md`** — strip Gray Zone and AMMIT sequence blocks, add cross-references
5. **`project-definition/00-quickstart.md`** — strip duplicated details, add cross-references to all sibling files
6. **`project-definition/04-dataset.md`** — populate from Innovation-Report.pdf
7. **`project-definition/05-constraints.md`** — populate from architecture principles
8. **`project-definition/09-structure.md`** — expand with code directory structure
9. **`research/01-related-work.md`** — populate from Innovation-Report.pdf
10. **`research/00-quickstart.md`** — populate as navigation stub
11. **`planning/01-proposal.md`** — populate from Innovation-Report.pdf
12. **`planning/02-timeline.md`** — populate from ammit-architecture.pdf
13. **`planning/00-quickstart.md`** — populate as navigation stub
14. **`results/01-evaluation.md`** through **`05-future-work.md`** — populate per map above
15. **`results/00-quickstart.md`** — populate as navigation stub
