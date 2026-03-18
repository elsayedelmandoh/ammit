# Project Definition - The Stack

## Domain Expertises & Tools 
### Language Models
- Worker Agent → Llama 3 
- Sentinel Agent → Mistral
   
### Adversarial Defense Components
- GPT-2 or another lightweight causal LM for perplexity scoring
- FLAN-T5 / T5 / local LLM for prompt paraphrasing
  
### Orchestration
- 
- 

### Backend & Infrastructure
- Python (FastAPI)
- Redis (state & checkpoints)
- PostgreSQL (incident logs)
- Docker (agent isolation)

### Monitoring
- Real-time dashboard (React)
- Risk scoring engine
- Human-in-the-loop control panel

---

- Framework: LangGraph (Crucial for state-machine logic, allowing us to freeze, kill, and restart specific agent nodes).

- LLM Engine: Localized, offline models via Ollama (e.g., Llama 3 for reasoning, Mistral for the Sentinel).

- Security Models: HuggingFace transformers (DeBERTa) for semantic threat detection.

- Frontend/Simulation: Streamlit for the interactive Command Dashboard and visual graph simulation


Tech stack (high-level):
- LangGraph — state-machine orchestration (freeze/kill/restart agent nodes)
- Ollama (Llama 3 / Mistral) — offline/local LLM engines for Worker and Sentinel
- DeBERTa (HuggingFace) — semantic injection detection (fine-tuned on adversarial datasets)
- PyMuPDF / pdfplumber — document ingestion and formatting strip
- Streamlit — interactive Command Dashboard and visual graph demo

1. What is LangGraph? (Overview)

LangGraph is an advanced framework built on LangChain, designed specifically for creating stateful AI applications that support complex workflows and multi-agent systems. The framework models the system workflow as a graph to make control, routing, and state management simpler and more explicit.

2. Core Concepts

LangGraph relies on three core concepts that suit complex system design:

- State: a central data structure representing shared memory. It is passed and updated by agents over time.
- Nodes: represent discrete actions or functions (e.g., LLM calls, agent behaviors, or external tools).
- Edges: control workflow routing and determine the next Node based on conditions (conditional routing). Edges also allow cycles/loops, a capability not available in traditional linear pipelines.
