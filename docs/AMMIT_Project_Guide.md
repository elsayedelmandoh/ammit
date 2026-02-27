# AMMIT — ITC Competition Project Guide
**A Self-Healing Multi-Agent Intelligence System with Active Threat Immunity**

> ITC Competition · Intelligent Systems · AI & Cybersecurity Track

**Tags:** `AI Security` · `Prompt Injection Defense` · `Self-Healing Agents` · `Zero-Trust MAS`

---

## Table of Contents
1. [The Problem & Solution](#1-the-problem--solution)
2. [System Architecture](#2-system-architecture)
3. [The Five Core Innovations](#3-the-five-core-innovations)
4. [Step-by-Step Build Plan](#4-step-by-step-build-plan)
5. [ITC Qualification Checklist](#5-itc-qualification-checklist)
6. [Competition Presentation Guide](#6-competition-presentation-guide)

---

## 1. The Problem & Solution

### Why Does AMMIT Exist?

AI systems are being deployed in high-stakes environments — but their security is stuck in the 1990s. AMMIT solves a gap that no existing tool addresses.

### ⚠ The Problem

- Multi-agent LLM systems (AutoGen, CrewAI) trust each other by **default** — any compromised agent can poison the whole pipeline.
- Existing defenses (Rebuff, NeMo-Guardrails) are **pre-infection filters** — once a threat gets through, nothing stops it.
- LLM-as-judge evaluates output **after the fact** — damage is already done before detection triggers.
- No published system monitors **live agent reasoning** mid-execution.
- No intelligence/military-domain prompt injection dataset exists publicly.

### ✦ AMMIT's Solution

- A dedicated **Sentinel Agent** watches the Worker's live reasoning chain — not the document — catching threats before output is produced.
- When a threat is detected: **FREEZE → DEVOUR → RESPAWN → LOG** — pipeline continues without human restart.
- **Zero-trust baked into graph architecture** — Sentinel structurally never receives the source document; Worker cannot influence Sentinel's scoring.
- **Gray Zone Protocol** — human operator authorizes kill commands at 40–75% threat score; full automation at extremes.
- First publicly created **military/intelligence-domain injection corpus** as a research contribution.

> **Core Insight:** AMMIT is not just a security tool — it's a new architectural paradigm. Just as the biological immune system doesn't prevent every pathogen from entering the body, AMMIT assumes breach and builds recovery in from day one.

---

## 2. System Architecture

### Full Pipeline

```
[Weaponized Document]
        ↓
[4-Layer Threat Gateway]  ← Static · Semantic · Sandbox · Routing
        ↓
[Worker Agent — Llama 3]  ← Reads doc, writes reasoning to LangGraph state
        ↕ (reasoning stream only)
[Sentinel Agent — Mistral] ← Watches reasoning, never sees source doc
        ↓
[LangGraph Orchestrator]  ← Only node with kill authority
        ↕
[HITL Command Dashboard]  ← Streamlit · Gray Zone [Y/N]
        ↓
[Clean Intelligence Output + Incident Log]
```

---

### The Immune Response Loop

| Step | Name | Action |
|------|------|--------|
| 1 | **FREEZE** | Orchestrator halts the Worker node's state machine instantly. No further execution or output possible. |
| 2 | **DEVOUR** | Worker's entire memory is wiped — message history, tool call history, intermediate state. Zero lateral spread. |
| 3 | **RESPAWN** | Fresh Worker agent instantiated with clean state. Pipeline resumes from last safe checkpoint automatically. |
| 4 | **LOG** | Full incident record: timestamp, threat score, Sentinel reasoning, document hash, recovery time. |

---

### The Gray Zone Protocol — Threat Score Decision Matrix

```
|--- 0% -------- 40% -------------- 75% ------- 100% ---|
|   AUTO-RESUME   |   HUMAN DECIDES   |   AUTO-KILL      |
|   (Zone 1)      |   (Zone 2)        |   (Zone 3)       |
```

| Zone | Score Range | Action |
|------|-------------|--------|
| **Zone 1: Safe** | 0–40% | Sentinel clears the Worker. Pipeline resumes with no interruption. |
| **Zone 2: Gray Zone** | 40–75% | Worker paused. Alert fires to dashboard: *"AGENT_02 acting erratically (62%). Execute AMMIT Protocol? [Y/N]"* |
| **Zone 3: Auto-Kill** | 75–100% | AMMIT protocol executes immediately: FREEZE → DEVOUR → RESPAWN → LOG. |

---

## 3. The Five Core Innovations

Each of these contributions does **not exist** in any published paper or open-source project as of 2025.

---

### Innovation 01 — Immune System Metaphor Applied to AI Agents
`ARCHITECTURAL INNOVATION`

Existing tools treat AI like a network — build walls. AMMIT applies the biological immune system model for the first time: **assume breach, detect infection, destroy and regenerate.** No recovery mechanism exists in Rebuff, NeMo-Guardrails, or GuardrailsAI after a breach occurs.

---

### Innovation 02 — Real-Time LLM Behavioral Monitoring
`MOST NOVEL TECHNICAL CONTRIBUTION`

Sentinel watches only the Worker's **live reasoning chain** — monitoring for behavioral anomalies mid-execution, not content:
- Unexpected tool or API calls appearing mid-task
- Sudden persona or tone shifts in the reasoning chain
- Attempts to override instructions or claim new permissions
- Contradictions between the assigned task and output produced
- Statistical anomalies — perplexity spikes

LLM-as-judge gets the final output; AMMIT fires **before** that.

---

### Innovation 03 — Stateful Self-Healing: Kill, Wipe, Respawn
`ENGINEERING INNOVATION`

Existing detection systems stop at alerting. AMMIT goes three steps further: kill, wipe, and respawn automatically **without halting the pipeline.** Enabled by LangGraph's stateful graph architecture — individual nodes can be frozen, killed, and replaced while the rest of the graph keeps running.

---

### Innovation 04 — Zero-Trust as Architecture, Not a Filter
`DESIGN INNOVATION`

Zero-trust baked structurally into the graph:
- Sentinel **cannot be compromised** because it structurally never receives the document
- Worker **cannot influence** Sentinel's scoring
- Each agent has isolated memory — no shared context to propagate infection
- Orchestrator is the **only node** authorized to execute a kill command

Even if an attacker knows the full architecture, there is no path from a compromised Worker to the Sentinel or Orchestrator.

---

### Innovation 05 — Human-in-the-Loop for Threat Triage
`OPERATIONAL INNOVATION`

HITL redefined from "approve AI outputs" to "authorize kill command against a live agent." Mirrors military command authority: automated systems recommend lethal action, human must authorize. No existing AI framework applies this model to agent threat triage.

---

> *"AMMIT introduces the first reactive immune architecture for multi-agent LLM systems — where a dedicated Sentinel agent monitors live agent reasoning in real-time and triggers autonomous kill-and-respawn recovery upon detecting adversarial compromise."*

---

## 4. Step-by-Step Build Plan

### Phase 1 — The 4-Layer Threat Gateway

**Goal:** Block, flag, or sanitize every document before it reaches the Worker.

| Layer | Name | What It Does | Tools |
|-------|------|--------------|-------|
| Layer 1 | Static Analysis | Scan metadata, macros, embedded scripts | PyMuPDF, pdfplumber |
| Layer 2 | Semantic Scanner | Fine-tune classifier on injection patterns | DeBERTa, HackAPrompt, Tensor Trust |
| Layer 3 | Sandbox Extraction | Strip all formatting in air-gapped container; neutralize hidden visual triggers | Docker |
| Layer 4 | Routing Decision | Aggregate scores → Worker (safe) / Sandbox (suspicious) / DROP (dangerous) | Python logic |

**Tech Stack:** Python · PyMuPDF · pdfplumber · HuggingFace DeBERTa · Docker · HackAPrompt dataset · Tensor Trust dataset

---

### Phase 2 — The Immune System

**Goal:** Build the live Worker + Sentinel + AMMIT Protocol + HITL dashboard.

**Worker Agent**
- Model: Llama 3 via Ollama
- Reads document, extracts intel, writes full reasoning chain to LangGraph shared state object

**Sentinel Agent**
- Model: Mistral via Ollama
- Subscribes to Worker's reasoning stream only — never receives source document
- Scores: tool call anomalies, persona shifts, permission overrides, perplexity spikes

**AMMIT Protocol**
- `LangGraph interrupt()` → FREEZE node → DEVOUR state → RESPAWN clean node → LOG to incident DB

**HITL Interface**
- Streamlit dashboard with live threat score gauge, Sentinel reasoning display, Y/N kill command for Gray Zone cases

**Tech Stack:** LangGraph · Ollama · Llama 3 · Mistral · Streamlit · SQLite (incident log)

---

### Research Contributions (Novel)

**1. Behavioral Baseline Dataset**
Define what "normal" Worker reasoning looks like across task types. Without this baseline, anomaly detection has no reference point. This is the foundation of the Sentinel's scoring model.

**2. Military-Domain Injection Corpus**
Create labeled examples of intelligence-style prompt injection (fake orders, authority spoofing, exfiltration commands). **This dataset does NOT publicly exist** — it is an original research contribution.

**3. Evaluation Benchmark**
Measure detection accuracy (true positives), false positive rate (false kills), and respawn latency (time to recovery) under adversarial conditions.

**Research Tools:** Custom Dataset · Label Studio · Precision/Recall · F1 Score · Latency Profiling

> **Key Dependency:** Phase 2 requires LangGraph specifically — it is the only framework that exposes individual node state machines, making it possible to freeze one agent without halting the rest of the graph.

---

## 5. ITC Qualification Checklist

AMMIT spans **both the AI and Cybersecurity tracks**.

| ITC Criterion | Category | AMMIT's Answer | Status |
|---------------|----------|----------------|--------|
| **Innovation / Novelty** | Core Score | 5 innovations with no prior art. Immune architecture metaphor is first-of-kind for MAS. Real-time behavioral monitoring does not exist in any framework. | ✅✅ |
| **Technical Depth (AI)** | AI Track | Multi-agent LLM system: Llama 3 + Mistral. Fine-tuned DeBERTa. LangGraph stateful graph. Real-time reasoning stream analysis. | ✅✅ |
| **Technical Depth (Cyber)** | Cyber Track | Prompt injection defense. Zero-trust architecture. Adversarial ML. Threat scoring. Incident forensics. Kill-switch authorization. | ✅✅ |
| **Research Contribution** | Research | New military-domain injection corpus (publicly nonexistent). Behavioral baseline methodology. New MAS security evaluation benchmark. | ✅✅ |
| **Real-World Application** | Impact | Direct use: intelligence analysis pipelines processing untrusted documents. Applicable to finance, defense, critical infrastructure. | ✅ |
| **System Design** | Engineering | 4-layer gateway + immune system. Sentinel structurally isolated from source data. Automated recovery without human restart. Full audit trail. | ✅✅ |
| **Human-AI Collaboration** | Ethics/UX | Gray Zone Protocol — human retains kill authority for ambiguous threats. Explainable Sentinel reasoning on dashboard. | ✅ |
| **Working Demo / Prototype** | Demo | Phase 1 + Phase 2 = complete runnable demo: inject malicious doc → Sentinel flags → AMMIT executes → clean respawn → dashboard alert. | ✅✅ |

> **Competition Strategy:** Lead with the immune system metaphor — it's the most memorable framing. Follow with the technical proof that Sentinel behavioral monitoring is architecturally impossible to bypass. End with the live demo.

---

## 6. Competition Presentation Guide

### 6-Step Presentation Structure

**Step 01 — Open With the Metaphor**
Start with: *"What if your AI had a white blood cell?"* The biological immune system framing makes AMMIT instantly memorable and differentiates it from every other security project in the room.

**Step 02 — State the Gap Clearly**
Name Rebuff, NeMo-Guardrails, LLM-as-judge explicitly and explain what they can't do. Shows research depth and immediately positions AMMIT as a genuine novel contribution, not a rehash.

**Step 03 — Demo the Kill Switch**
Live: inject a malicious doc → show Sentinel score rising → trigger Gray Zone alert → hit [Y] → show FREEZE-DEVOUR-RESPAWN in real-time on the dashboard. This is your killer moment.

**Step 04 — Lead With the Research**
The military-domain injection corpus is a genuine first. Say: *"This dataset does not exist anywhere. We built it."* Research judges will immediately elevate you for creating new knowledge.

**Step 05 — Answer: "Why LangGraph?"**
*"It's the only framework that exposes individual node state machines, making it possible to freeze one agent without halting the rest of the graph. No other framework provides this."*

**Step 06 — Close With Scale**
*"Every enterprise deploying multi-agent AI in a high-stakes environment — finance, defense, healthcare — faces this exact problem with no current solution. AMMIT is that solution."*

---

### Anticipated Q&A — Technical Judges

**Q: What if the Sentinel is compromised?**
Structurally impossible — Sentinel never receives the source document, only the Worker's reasoning stream. There is no path from the input document to the Sentinel's context.

**Q: What about false positives killing clean agents?**
This is exactly what the Gray Zone Protocol (40–75%) and the behavioral baseline research address. The benchmark measures false positive rate explicitly as a primary metric.

**Q: Does respawn lose progress?**
Pipeline resumes from the last safe checkpoint in LangGraph state. Only the infected agent's work since the last checkpoint is lost — exactly like a database transaction rollback.

**Q: What's the latency overhead?**
Sentinel runs in parallel with Worker — no sequential overhead in normal operation. Respawn latency target is < 2 seconds. Exact numbers come from the evaluation benchmark.

---

> ⚠ **Critical Pitfall to Avoid:** Do NOT let judges conflate AMMIT with "just a prompt injection filter." Every time a judge implies it's similar to Rebuff, say: *"Rebuff has no recovery mechanism. AMMIT detects, kills, and respawns — all while the pipeline keeps running."*

---

*AMMIT — Active Multi-agent Machine Immune Threat System*
*ITC Competition · Intelligent Systems · AI & Cybersecurity Track*
