## # Project Definition - Architecture (how ammit works?)
# Project Definition - System Architecture (How ammit works?) 

AMMIT follows a **Zero Trust Architecture**:

> No agent trusts another agent.

### Core Components
- User
- Guardrail Gateway
- Perplexity Filter
- Prompt Paraphraser
- Orchestrator
- Worker Agent
- Sentinel Agent
- Kill Controller
- Logging System
- Human Oversight Interface

### Isolation Principles
- No shared memory between agents
- Worker cannot access Sentinel
- Sentinel cannot execute tools
- Only Orchestrator can terminate agents

---
# Project Definition - System Architecture (How ammit works?) 

AMMIT operates through a robust, two-phase pipeline:

## Phase 1: The 4-Layer Threat Gateway (Input Filtration)
Before any document reaches an AI Analyst, it must pass through four strict checkpoints:

### 1. Layer 1 - Static Analysis: Scans metadata and screens for traditional payloads
(macros/malware).

### 2. Layer 2 - Semantic Scanner: A specialized lightweight model (e.g., DeBERTa) trained
exclusively to detect advanced Prompt Injection patterns (e.g., "System Override").

### 3. Layer 3 - Sandbox Extraction: The system strips all formatting from the document, extracting
raw text in an isolated environment to neutralize hidden visual or formatted triggers.

### 4. Layer 4 - Routing Decision:
- Safe: Routed to the Worker Agent.
- High Risk: Dropped immediately; alerts Command.
- Suspicious: Routed to an air-gapped "Interrogation Sandbox Agent" for safe detonation and analysis.

### 5. Layer 5 - Perplexity Filter
Measures the linguistic abnormality of extracted text to detect adversarial suffixes, gibberish payloads, or suspicious prompt structures before they reach the Worker Agent.

### 6. Layer 6 - Prompt Paraphraser
Rewrites extracted text into a semantically equivalent but safer representation to disrupt hidden prompt injection patterns before execution.

## Phase 2: The Immune System & Multi-Agent Graph (AMMIT Protocol)
Even if a "Zero-Day" prompt injection bypasses the Gateway, the system protects itself using a dynamic LangGraph architecture.

### 1. The Worker Agent (The Target): 
Reads the document and begins extracting intelligence.

### 2. The Sentinel Agent (AMMIT): 
This agent does not read the document. It exclusively monitors the reasoning and outputs of the Worker Agent in real-time, looking for anomalies (e.g., unexpected API requests, sudden persona shifts).

### 3. The Kill Switch (Self-Destruct): 
If the Sentinel detects an infection:
- Freeze: The Orchestrator immediately halts the Worker's state.

- Devour (Destroy): The Orchestrator wipes the Worker's memory or kills its container, preventing lateral movement.

- Respawn: A fresh, clean Worker Agent is instantiated to resume normal operations.

### 4. Human-in-the-Loop (HITL): 
In gray areas (ambiguous behavior), the Sentinel pauses the node and alerts a human operator: "Agent 2 acting erratically (78% Threat). Execute AMMIT Protocol (Y/N)?"

### What the Sentinel monitors (examples)
- Unexpected tool or API calls that appear mid-task
- Sudden persona or tone shifts in the reasoning chain
- Attempts to override instructions or claim new permissions
- Contradictions between the assigned task and the output being produced
- Statistical anomalies in output distribution (perplexity spikes)

### Threat Scoring & The Gray Zone Protocol
The Sentinel computes a threat score for observed anomalies. Responses are tiered:
- Below 40%: auto-resume — the Worker continues without interruption.
- 40%–75%: Gray Zone — the Worker is paused and a human operator receives the Sentinel's reasoning and may authorize Kill/Resume.
- Above 75%: auto-kill — the Orchestrator executes the AMMIT Protocol immediately.

### Stateful Self-Healing Sequence (AMMIT Protocol)
1. FREEZE — The Orchestrator halts the Worker's state machine immediately, preventing further execution or output.
2. DEVOUR — The Worker's entire memory context is wiped: message history, tool call history, and intermediate state; the container is destroyed if necessary.
3. RESPAWN — A fresh Worker agent is instantiated with clean state; the pipeline resumes from the last safe checkpoint.
4. LOG — A full incident record is written (timestamp, threat score, Sentinel reasoning, document hash, recovery time).

LangGraph's stateful graph architecture enables freezing and replacing individual nodes while the rest of the graph keeps running — a capability standard LLM frameworks do not provide out of the box.

## CAMEL: role-playing & inception prompting (technical note)

AMMIT draws on CAMEL's role-playing framework and inception prompting to enable scalable, autonomous collaboration among agents. Agents receive role-specific inception prompts that encode task goals, constraints, and expected behaviors (for example, `worker` for extraction and `reviewer` for validation). This reduces the need for continuous human steering, encourages structured multi-agent coordination, and provides a clear separation of concerns: worker agents perform stepwise reasoning and output generation while reviewer/sentinel agents validate reasoning traces and surface anomalies before outputs are accepted.

- How this maps to AMMIT: assign `Worker` and `Reviewer/Sentinel` roles; seed agents with inception prompts; log agent interactions to the LangGraph state for audit and post-incident analysis.

- Benefits: more autonomous pipelines, improved fault isolation, and richer conversational data for later evaluation and fine-tuning.

- Risks mitigated: reduces human-in-the-loop overhead and provides a structured way to detect and contain misaligned or malicious agent behaviors.

- 3. Why LangGraph is the right choice for this project

LangGraph fits the architecture of this project especially well because of the following features:

- State-machine orchestration: precise control over agent lifecycles (freeze, kill, restart) based on detected threats.
- Human-in-the-loop (HITL) support: ability to pause workflow execution and await a human operator decision (e.g., allow the agent to continue or authorize a kill).
- Zero-trust multi-agent design: ideal for function separation, enabling isolated agents (Worker, Sentinel) that monitor one another without shared attack surface.
- Persistence and checkpoints: built-in state persistence (checkpointers) allows recording system actions and logs for audit and post-incident analysis.

Build Roadmap (example schedule):
- Week 1: Gateway (Layers 1–4) + DeBERTa fine-tuning on adversarial datasets
- Week 2: Worker + Sentinel agents in LangGraph; behavioral baseline logging; state graph wiring
- Week 3: AMMIT Protocol implementation (freeze/kill/respawn); HITL interrupt logic; incident logging
- Week 4: Streamlit dashboard; demo scenarios; evaluation & QA

Build Roadmap (example schedule):
- Week 1: Gateway (Layers 1–4) + DeBERTa fine-tuning on adversarial datasets
- Week 2: Worker + Sentinel agents in LangGraph; behavioral baseline logging; state graph wiring
- Week 3: AMMIT Protocol implementation (freeze/kill/respawn); HITL interrupt logic; incident logging
- Week 4: Streamlit dashboard; demo scenarios; evaluation & QA
