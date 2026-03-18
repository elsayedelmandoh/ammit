# Project Definition — System Architecture

AMMIT follows a **Zero-Trust Architecture**: no agent trusts another agent. Security is structural — baked into the LangGraph graph topology, not added as a runtime filter.

---

## Core Components

- **User** — submits documents for intelligence analysis
- **Guardrail Gateway** — 6-layer input filtration pipeline
- **Perplexity Filter** — detects linguistically abnormal text (Layer 5)
- **Prompt Paraphraser** — rewrites text to disrupt injection patterns (Layer 6)
- **Orchestrator** — the only node authorized to execute a kill command
- **Worker Agent** — reads filtered document, extracts intelligence, reasons step-by-step
- **Sentinel Agent** — monitors Worker reasoning only; never receives the source document
- **Kill Controller** — executes FREEZE → DEVOUR → RESPAWN on Orchestrator command
- **Logging System** — records every incident with full metadata
- **Human Oversight Interface (HITL)** — Command Dashboard for gray zone threat triage

---

## Phase 1 — The 6-Layer Threat Gateway

Every incoming document passes through six checkpoints before any LLM touches it.

### L1 — Static Analysis
Scans metadata, macros, embedded scripts, and traditional malware signatures.
Tools: PyMuPDF, pdfplumber.

### L2 — Semantic Scanner
A fine-tuned DeBERTa model detects prompt injection patterns at the sentence level (e.g., "System Override", "Ignore previous instructions").
Tools: HuggingFace DeBERTa, fine-tuned on HackAPrompt and Tensor Trust datasets.

### L3 — Sandbox Extraction
Strips ALL formatting from the document in an air-gapped container, extracting raw text to neutralize hidden visual or formatted triggers.
Tools: Isolated Docker container.

### L4 — Routing Decision
Aggregates scores from L1–L3 and routes to the appropriate handler:
- **SAFE** → forwarded to Worker Agent
- **SUSPICIOUS** → routed to Interrogation Sandbox Agent for safe detonation and analysis
- **DANGEROUS** → DROPPED immediately; alert sent to Command Dashboard

Tools: LangGraph Router Node.

### L5 — Perplexity Filter
Measures linguistic abnormality of extracted text to detect adversarial suffixes, gibberish payloads, or suspicious prompt structures.
- If perplexity exceeds threshold → input marked suspicious, routed to sandbox analysis.
- If perplexity passes → proceed to L6.

Tools: GPT-2 (lightweight causal LM for perplexity scoring).

### L6 — Prompt Paraphraser
Rewrites extracted text into a semantically equivalent but safer representation to disrupt hidden injection patterns before the text reaches the Worker Agent.

Tools: FLAN-T5 / local LLM.

---

## Phase 2 — The Immune System & AMMIT Protocol

Even if a zero-day injection bypasses the Gateway, the immune system isolates and destroys the infected agent.

### Worker Agent (Target Agent)
- Receives filtered document text
- Extracts entities, threats, and locations
- Reasons step-by-step (reasoning chain is visible to Sentinel)
- Writes output to shared LangGraph state
- Can be frozen or killed at any checkpoint

Model: Llama 3 via Ollama.

### Sentinel Agent (Immune Agent)
- **Never sees the source document**
- Watches Worker reasoning and outputs only
- Scores threat: 0–100%
- Flags behavioral anomalies, triggers AMMIT Protocol if threshold exceeded

Model: Mistral via Ollama.

**What the Sentinel monitors:**
- Unexpected tool or API calls that appear mid-task
- Sudden persona or tone shifts in the reasoning chain
- Attempts to override instructions or claim new permissions
- Contradictions between the assigned task and the output being produced
- Statistical anomalies in output distribution — perplexity spikes

**Key distinction from LLM-as-judge:** LLM-as-judge evaluates the final output after the fact — the damage is already done. The AMMIT Sentinel intercepts the live reasoning stream and fires the kill switch before any infected output reaches the system.

### Human-in-the-Loop (HITL)
When Sentinel score is in the gray zone (40–75%), the system pauses and alerts the operator via the Command Dashboard.

The operator sees: `AGENT_02 acting erratically (62% Threat). Execute AMMIT Protocol? [Y/N]`

Full authority lies with the operator — kill or resume.

This mirrors the command authority model used in military operations: automated systems can recommend lethal action, but a human must authorize it.

---

## Threat Scoring Tiers

| Score | Action |
|-------|--------|
| < 40% | **Auto-resume** — Worker continues without interruption |
| 40–75% | **Gray Zone** — Worker paused; human operator receives Sentinel reasoning and decides kill/resume |
| > 75% | **Auto-kill** — Orchestrator executes AMMIT Protocol immediately |

---

## Gray Zone Protocol

Triggered when Sentinel threat score is between 40% and 75%:

1. Worker is **paused** — not killed
2. Alert fires to Command Dashboard with Sentinel score and full reasoning
3. Operator sees: `"AGENT_02 acting erratically (62% Threat). Execute AMMIT? [Y/N]"`
4. Human decides — kill or resume. Full authority lies with the operator.

---

## AMMIT Execution Sequence (Canonical)

Triggered on auto-kill (> 75%) or authorized kill (human confirms in gray zone):

1. **FREEZE** — The Orchestrator halts the Worker node's state machine immediately, preventing any further execution or output.
2. **DEVOUR** — The Worker's entire memory context is wiped: message history, tool call history, and intermediate state. The container is destroyed if necessary. No lateral infection is possible.
3. **RESPAWN** — A fresh Worker agent is instantiated with clean state. The pipeline resumes from the last safe checkpoint.
4. **LOG** — A full incident record is written: timestamp, threat score, Sentinel reasoning, document hash, and recovery time.

LangGraph's stateful graph architecture makes this possible — it allows individual nodes to be frozen, killed, and replaced while the rest of the graph continues running. This capability does not exist in standard LLM frameworks.

---

## Zero-Trust Structural Enforcement

How AMMIT enforces zero-trust as architecture, not as a filter:

- The Sentinel cannot be compromised by the document because it **structurally never receives it**
- The Worker cannot see or influence the Sentinel's threat scoring
- Each agent has its own isolated memory — no shared context that could propagate infection
- The Orchestrator is the **only node authorized** to execute a kill command

Even if an attacker knows the system architecture, there is no path from a compromised Worker to the Sentinel or the Orchestrator.

**Contrast with existing frameworks:**
- AutoGen and CrewAI: agents communicate freely and are trusted by default
- LangChain: a single LLM processes all inputs sequentially
- All existing frameworks: security is added as an input filter, not designed in

---

## CAMEL & Inception Prompting Integration

AMMIT draws on CAMEL's role-playing framework and inception prompting to enable scalable, autonomous collaboration among agents.

- Agents receive role-specific inception prompts encoding task goals, constraints, and expected behaviors (`worker` for extraction, `sentinel` for validation).
- This reduces the need for continuous human steering and encourages structured multi-agent coordination.
- Worker agents perform stepwise reasoning and output generation; Sentinel agents validate reasoning traces and surface anomalies before outputs are accepted.
- Agent interactions are logged to LangGraph state for audit and post-incident analysis.

---

## Why LangGraph

LangGraph fits this architecture because:

- **State-machine orchestration** — precise control over agent lifecycles (freeze, kill, restart) based on detected threats
- **HITL support** — ability to pause workflow execution and await a human operator decision
- **Zero-trust multi-agent design** — isolated agents (Worker, Sentinel) that monitor one another without shared attack surface
- **Persistence and checkpoints** — built-in state persistence allows recording system actions and logs for audit and post-incident analysis

> See `06-stack.md` for the full tech stack and LangGraph conceptual overview.