# Project Definition - Solution

AMMIT consists of three integrated layers:

### 3.1 Guardrails (Prevention Layer)

Used to reduce attack surface:
- Multi-layer input scanning
- Prompt injection pattern detection
- Macro and script analysis
- Hidden content removal
- Risk classification (Safe / Sandbox / Drop)
### 3.1.1 Adversarial Preprocessing Defenses

### 3.1.1 Adversarial Preprocessing Defenses

To strengthen the prevention layer, AMMIT adds lightweight adversarial preprocessing defenses before the Worker Agent executes any task.

These defenses include:

- **Perplexity Filtering**: detects linguistically abnormal prompts, adversarial suffixes, or gibberish-like payloads before execution.
- **Prompt Paraphrasing**: rewrites incoming text into a semantically equivalent but safer representation to disrupt hidden injection patterns.

This sublayer reduces the probability that prompt injection or jailbreak payloads reach the Worker Agent, lowering the burden on the Sentinel and improving overall system resilience.

### 3.2 Sentinel Agent (Detection Layer)

A dedicated AI agent that:
- Does NOT read user input
- Does NOT access original data
- Monitors **behavior and reasoning patterns** of the worker agent

The Sentinel detects:
- Sudden goal changes
- Abnormal reasoning trajectories
- Unauthorized tool usage
- Capability escalation attempts

### 3.3 Kill & Respawn (Recovery Layer)

When malicious behavior is detected:

1. **FREEZE** – Stop the worker agent
2. **DEVOUR** – Wipe its memory and context
3. **RESPAWN** – Create a clean agent instance
4. **LOG** – Record incident details

The system continues operating without collapse.

---

AMMIT's solution bundles five core innovations that together provide robust, real-time protection and recovery for multi-agent LLM pipelines:

1. The Immune System Metaphor — Applied to AI Agents

2. Real-Time LLM Behavioral Monitoring

3. Stateful Self-Healing — Kill, Wipe, Respawn

4. Zero-Trust as Architecture

5. Human-in-the-Loop for Threat Triage

## System Flow (summary)

PHASE 1 — 4-Layer Threat Gateway:
- L1 Static Analysis (metadata, macros, signatures)
- L2 Semantic Scanner (DeBERTa fine-tuned to detect prompt-injection patterns)
- L3 Sandbox Extraction (strip formatting in isolated container)
- L4 Routing Decision (aggregate scores → safe / suspicious / drop)

PHASE 2 — Immune System & AMMIT Protocol:
- Worker Agent: reads filtered text and performs stepwise reasoning (visible to Sentinel).
- Sentinel Agent: watches the Worker's reasoning only, scores threat (0–100%), and flags anomalies.
- On high threat: Orchestrator executes FREEZE → DEVOUR → RESPAWN → LOG to isolate and recover.

