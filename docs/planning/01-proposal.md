# ITC 2026 — Project Proposal

**Project Title:** AMMIT: A Self-Healing Multi-Agent Intelligence System with Active Threat Immunity

---

## 1. Project Description

### 1.1. Problem Definition

Modern AI systems increasingly rely on multi-agent pipelines to process sensitive documents — including intelligence reports, legal files, and classified data. These pipelines are vulnerable to **prompt injection attacks**: malicious instructions embedded inside documents that hijack an AI agent's behavior mid-task, causing it to leak data, override instructions, or act against its operators.

Existing defenses are **pre-execution filters only** — they attempt to block malicious input at the door. If an attack bypasses the filter (a zero-day injection), there is no mechanism to detect or recover from the breach. The infected agent continues executing, and the damage is done before any human notices.

In tactical and military environments, this is especially dangerous: a weaponized field report or intelligence document could silently redirect an AI agent to exfiltrate coordinates, suppress threat data, or produce false intelligence outputs — with no alert fired and no recovery.

**The core gap:** No existing system can detect a live AI agent behaving maliciously *during* execution and automatically kill, clean, and replace it without halting the pipeline.

### 1.2. Approach and Tools / Techniques

AMMIT applies the **biological immune system metaphor** to AI agent security — the first system to do so. Rather than trying to block all threats at the boundary, AMMIT assumes compromise is possible and builds a reactive system that detects infection in real-time and self-heals.

**Two-phase architecture:**

**Phase 1 — 6-Layer Threat Gateway (Prevention)**
Every document passes through six checkpoints before any LLM processes it:
- **L1** Static Analysis — PyMuPDF / pdfplumber (metadata, macros, embedded scripts)
- **L2** Semantic Scanner — fine-tuned DeBERTa (HuggingFace) detecting injection patterns
- **L3** Sandbox Extraction — Docker air-gapped container strips all formatting
- **L4** Routing Decision — LangGraph Router Node classifies: SAFE / SUSPICIOUS / DANGEROUS
- **L5** Perplexity Filter — GPT-2 detects linguistically abnormal text
- **L6** Prompt Paraphraser — FLAN-T5 rewrites text to disrupt hidden injection patterns

**Phase 2 — Immune System (Detection + Recovery)**
- **Worker Agent** (Llama 3 via Ollama) — processes the document, reasons step-by-step
- **Sentinel Agent** (Mistral via Ollama) — monitors Worker reasoning in real-time; never receives the source document
- **AMMIT Protocol** — on threat detection: FREEZE → DEVOUR (wipe memory) → RESPAWN (clean agent) → LOG
- **HITL Interface** — Streamlit Command Dashboard; operator authorizes kill commands in the gray zone (40–75% threat)

**Key tools:** LangGraph, Ollama, HuggingFace Transformers, FastAPI, Redis, PostgreSQL, Docker, Streamlit, PyMuPDF, pdfplumber

### 1.3. Overview of System Modules

| Module | Role |
|--------|------|
| Guardrail Gateway | 6-layer input filtration pipeline (L1–L6) |
| Worker Agent | Document analysis and intelligence extraction (Llama 3) |
| Sentinel Agent | Live behavioral monitoring of Worker reasoning (Mistral) |
| Orchestrator | LangGraph state machine — controls agent lifecycle |
| Kill Controller | Executes FREEZE → DEVOUR → RESPAWN → LOG on Orchestrator command |
| Logging System | PostgreSQL incident records with full metadata |
| HITL Interface | Streamlit Command Dashboard — gray zone threat triage |

> See `../project-definition/07-architecture.md` for full architecture details.

### 1.4. References

- Perez, F. & Ribeiro, I. (2022). *Ignore Previous Prompt: Attack Techniques For Language Models.* NeurIPS ML Safety Workshop.
- Li, H. et al. (2023). *Multi-step Jailbreaking Privacy Attacks on ChatGPT.* arXiv:2304.05197.
- CAMEL: Communicative Agents for "Mind" Exploration of Large Language Model Society. NeurIPS 2023.
- Baseline Defenses for Adversarial Attacks Against Aligned Language Models. arXiv:2309.00614.
- Formalizing and Benchmarking Prompt Injection Attacks and Defenses. arXiv:2310.12815.
- HackAPrompt Dataset — https://github.com/trigaten/Learn_Prompting
- Tensor Trust Dataset — https://tensortrust.ai
- JailbreakBench — https://jailbreakbench.github.io
- LangGraph — https://github.com/langchain-ai/langgraph

> See `../research/02-references.md` for the full annotated reference list.

### 1.5. Possibility to Make a Research Paper

**Yes — high potential.** AMMIT's core contribution is novel and publishable:

> *"AMMIT introduces the first reactive immune architecture for multi-agent LLM systems — where a dedicated Sentinel agent monitors live agent reasoning in real-time and triggers autonomous kill-and-respawn recovery upon detecting adversarial compromise."*

No published paper or open-source framework describes this architecture as of 2025. Target venues:
- **IEEE S&P** (Security and Privacy)
- **USENIX Security**
- **ACL / EMNLP** workshops on LLM safety and robustness
- **arXiv** pre-print alongside competition submission

---

## 2. Impact

### 2.1. Why Do You Consider This Project?

AI agents are being deployed in sensitive decision-making pipelines — intelligence analysis, legal review, medical triage — where a single adversarial input causing a silent behavioral change could have catastrophic consequences. Current defenses are input-only filters with no recovery capability.

This project addresses a real and growing attack surface with a principled, novel architecture. It demonstrates that AI systems can be made **resilient by design** — not just protected at the boundary — by applying established security principles (zero-trust, kill-switch isolation) to multi-agent AI for the first time.

### 2.2. Impact on Community / Market / End User / Egypt 2030

**National security & defense:** AMMIT directly addresses vulnerabilities in AI-assisted intelligence analysis pipelines. In military and government contexts, a compromised AI agent processing classified documents is a critical risk. AMMIT provides the first live defense layer for this scenario, relevant to Egypt's national security modernization efforts.

**Egypt Vision 2030 alignment:**
- *Digital transformation* — AMMIT is a foundational security layer for AI systems deployed in government and critical infrastructure
- *Knowledge economy* — produces novel research, datasets (military injection corpus), and open-source tooling that position Egyptian research in the international AI safety landscape
- *Sustainable innovation* — the immune system architecture is generalizable beyond intelligence analysis to any multi-agent AI deployment

**Market potential:** AI security is a rapidly growing market. AMMIT's architecture is applicable to any organization deploying LLM-based document processing pipelines — financial services, healthcare, legal tech, and government contractors.

**End users:** Security operators managing AI pipelines in sensitive environments; organizations needing auditable, recoverable AI workflows.

---

## 3. Novelty and Features

### 3.1. Novelty

AMMIT is the **first system** to:

1. **Monitor a live AI agent's reasoning chain mid-execution** — not post-hoc output evaluation
2. **Automatically kill and replace an infected agent without halting the pipeline** — stateful self-healing
3. **Apply zero-trust as a structural property of the multi-agent graph** — not a runtime filter bolted on
4. **Give human operators kill authority over live agents** — not just output approval

The biological immune system metaphor applied to AI agent security has not appeared in any published paper or open-source framework as of 2025.

### 3.2. Features

- **6-layer input gateway** — defense-in-depth before any LLM processes a document
- **Real-time behavioral Sentinel** — watches Worker reasoning, not document content
- **AMMIT Protocol** — FREEZE → DEVOUR → RESPAWN → LOG automated recovery sequence
- **Gray Zone HITL** — human operator receives Sentinel reasoning and authorizes kill/resume in ambiguous cases (40–75% threat score)
- **Zero-trust topology** — Sentinel structurally cannot be compromised by the document; Orchestrator is the only kill authority
- **Full audit trail** — every incident logged with timestamp, threat score, Sentinel reasoning, document hash, and recovery time
- **Local / offline deployment** — all LLM inference via Ollama; no data leaves the air-gapped environment
- **Visual Command Dashboard** — Streamlit real-time graph view with threat gauge and HITL panel

### 3.3. Related Products

| Product | Approach | Gap vs AMMIT |
|---------|----------|-------------|
| Rebuff | Static injection filters | Pre-execution only; no recovery after breach |
| NeMo-Guardrails (NVIDIA) | Input/output guardrails | No runtime agent monitoring; no self-healing |
| GuardrailsAI | I/O boundary validation | No visibility into live reasoning chain |
| LLM-as-judge | Post-hoc output evaluation | Evaluates after damage is done; not real-time |
| AutoGen / CrewAI | Multi-agent frameworks | Trust agents by default; security is not architectural |

---

## 4. Deliverables

### 4.1. Final Outcome

**Software package** — a fully functional, locally deployable system comprising:

- Runnable AMMIT pipeline (gateway + agents + orchestrator + kill controller)
- Streamlit Command Dashboard with live graph visualization and HITL interface
- Fine-tuned DeBERTa model for prompt injection detection
- Military/intelligence-domain injection dataset (labeled, novel research contribution)
- Evaluation benchmark results (detection accuracy, false positive rate, respawn latency)
- Full source code and Docker deployment setup
- Technical documentation

### 4.2. Potential Marketing / Customers

**Primary customers:**
- Government and military organizations deploying AI document analysis systems
- Defense contractors building LLM-based intelligence pipelines
- Enterprises in regulated industries (finance, healthcare, legal) using multi-agent AI workflows

**Secondary:**
- AI security vendors (can license the immune system architecture)
- Academic institutions (dataset + benchmark as research infrastructure)

**Go-to-market potential:** The military injection corpus and AMMIT benchmark could be offered as a commercial evaluation service for AI security teams.

---

## 5. Role of the Industrial Partner

*(No industrial partner at this stage.)*

If an industrial partner is engaged, anticipated support types:
- **Technical** — access to domain-specific documents for dataset construction (intelligence report formats, field report templates)
- **Financial** — GPU compute resources for DeBERTa fine-tuning and evaluation runs
- **Access** — subject matter experts to validate realism of military injection corpus attack scenarios

---

## 6. Estimated Expenses

| # | Item | Type | Specifications | Justification | Vendor / Source | Unit Cost (EGP) | No. of Items | Total Cost (EGP) |
|---|------|------|---------------|---------------|-----------------|-----------------|--------------|-----------------|
| 1 | GPU Cloud Compute | Software / Service | NVIDIA A100 or equivalent — ~40 GPU-hours for DeBERTa fine-tuning + evaluation runs | Local hardware insufficient for fine-tuning DeBERTa on combined adversarial corpus | Google Colab Pro / vast.ai / RunPod | 1,500 | 1 | 1,500 |
| 2 | Project Printing & Binding | Other | Technical report, poster, documentation printout for competition submission | Competition submission and presentation materials | Local print shop | 300 | 2 | 600 |
| 3 | Poster Design & Print | Other | A1 format, color, competition poster | Visual presentation of AMMIT architecture for ITC exhibition | Local print shop | 400 | 1 | 400 |
| 4 | Storage (USB / External Drive) | Hardware | 128GB USB or portable SSD — model weights, datasets, trained checkpoints | Transport and backup of fine-tuned models and datasets | Local electronics vendor | 500 | 1 | 500 |
| **Total** | | | | | | | | **3,000** |
