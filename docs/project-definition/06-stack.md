# Project Definition — Tech Stack

## Language Models

| Role | Model | Engine |
|------|-------|--------|
| Worker Agent | Llama 3 | Ollama (local) |
| Sentinel Agent | Mistral | Ollama (local) |

## Adversarial Defense Models

| Purpose | Model |
|---------|-------|
| Perplexity scoring (L5) | GPT-2 (lightweight causal LM) |
| Prompt paraphrasing (L6) | FLAN-T5 / local LLM |
| Semantic injection detection (L2) | DeBERTa (HuggingFace, fine-tuned) |

## Orchestration

**LangGraph** — stateful graph framework for building long-running, stateful multi-agent systems.

Three core concepts:
- **State** — a central data structure representing shared memory, passed and updated by agents over time
- **Nodes** — discrete actions or functions (LLM calls, agent behaviors, tool executions)
- **Edges** — control workflow routing; support conditional routing and cycles/loops not available in linear pipelines

## Backend & Infrastructure

| Component | Technology |
|-----------|-----------|
| API layer | Python / FastAPI |
| State & checkpoints | Redis |
| Incident logs | PostgreSQL |
| Agent isolation | Docker |

## Document Ingestion

- PyMuPDF
- pdfplumber

## Frontend

- **Streamlit** — interactive Command Dashboard and visual graph demo

> See `07-architecture.md` for why LangGraph was chosen and how CAMEL inception prompting is applied.
