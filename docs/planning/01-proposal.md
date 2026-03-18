# Planning — Project Proposal

## AMMIT: A Self-Healing Multi-Agent Intelligence System with Active Threat Immunity

Most AI security systems today act like a fence — they try to stop threats at the door. AMMIT works like a biological immune system — it assumes a threat may get through, and builds a system that can detect, isolate, and destroy the infection from the inside, and regenerate automatically.

---

## Single-Sentence Contribution

"AMMIT introduces the first reactive immune architecture for multi-agent LLM systems — where a dedicated Sentinel agent monitors live agent reasoning in real-time and triggers autonomous kill-and-respawn recovery upon detecting adversarial compromise."

> See `project-definition/02-goal.md` for the canonical goal statement.

---

## The Five Core Innovations

### 1. The Immune System Metaphor — Applied to AI Agents
*Architectural Innovation*

Existing security tools treat AI agents like networks — they build walls, filters, and firewalls. AMMIT applies the biological immune system model to AI agent security for the first time.

The core analogy:
- Pathogen enters the body → Weaponized document enters the pipeline
- White blood cell detects infection → Sentinel agent detects anomalous reasoning
- Infected cell is destroyed and replaced → Worker is killed and respawned
- Body continues to function → Intelligence pipeline resumes automatically

No published paper or open-source framework applies this immune-system architecture to multi-agent LLM systems. Rebuff, NeMo-Guardrails, and GuardrailsAI are all pre-infection filters — they have no recovery mechanism after a breach.

### 2. Real-Time LLM Behavioral Monitoring
*Most Novel Technical Contribution*

The Sentinel LLM does not read the source document. It watches only the Worker's live reasoning chain — monitoring for behavioral anomalies, not content anomalies. It acts while the Worker is still thinking, before any infected output reaches the system.

Key distinction from LLM-as-judge: LLM-as-judge receives the final output and evaluates it after the fact — the damage is already done. The AMMIT Sentinel intercepts the live reasoning stream and fires the kill switch before the infected output reaches the system.

### 3. Stateful Self-Healing — Kill, Wipe, Respawn
*Engineering Innovation*

Existing detection systems stop at alerting. AMMIT goes three steps further: it kills the infected agent, wipes its memory completely, and spawns a clean replacement — automatically, without halting the intelligence pipeline.

LangGraph's stateful graph architecture makes this possible — individual nodes can be frozen, killed, and replaced while the rest of the graph continues running.

### 4. Zero-Trust as Architecture, Not a Filter
*Design Innovation*

AMMIT applies zero-trust to multi-agent AI for the first time by making distrust a structural property of the graph, not a runtime check. Even if an attacker knows the system architecture, there is no path from a compromised Worker to the Sentinel or the Orchestrator.

### 5. Human-in-the-Loop for Threat Triage
*Operational Innovation*

AMMIT redefines HITL as a threat triage command interface. A human operator is given decision authority over whether to execute a kill command against a live AI agent. This mirrors the command authority model used in military operations.

---

## What Needs to Be Built

### Phase 1 — The 6-Layer Threat Gateway
- L1 — Static Analysis: scan metadata, macros, embedded scripts (PyMuPDF / pdfplumber)
- L2 — Semantic Scanner: fine-tune DeBERTa on HackAPrompt and Tensor Trust to classify injection patterns
- L3 — Sandbox Extraction: strip all formatting in an air-gapped container
- L4 — Routing Decision: aggregate scores and route to Worker (safe), Sandbox (suspicious), or DROP (dangerous)
- L5 — Perplexity Filter: GPT-2 perplexity scoring on extracted text
- L6 — Prompt Paraphraser: FLAN-T5 rewriting to disrupt injection patterns

### Phase 2 — The Immune System
- Worker Agent: Llama 3 via Ollama — reads document, extracts intel, writes reasoning to LangGraph state
- Sentinel Agent: Mistral via Ollama — watches Worker reasoning only, never receives the source document
- AMMIT Protocol: LangGraph interrupt → freeze → wipe → respawn → log
- HITL Interface: Streamlit dashboard with threat score gauge and Y/N kill command

### Novel Research Contribution
- Behavioral baseline: define what normal Worker reasoning looks like
- Military-domain injection dataset: create labeled examples of intelligence-style prompt injection
- Evaluation benchmark: measure detection accuracy, false positive rate, and respawn latency

> See `02-timeline.md` for the 4-week build schedule.
