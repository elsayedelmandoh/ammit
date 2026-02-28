# Project Definition - quickstart

AMMIT (named after the Ancient Egyptian mythological beast that devours the corrupted hearts of the dead) is an advanced, localized Multi-Agent System (MAS) designed for military and intelligence data analysis.

The core innovation is its "Zero-Trust Agent Immune System." Unlike traditional AI systems where an LLM blindly processes inputs, AMMIT assumes all incoming intelligence (radio intercepts, enemy documents) is potentially weaponized. If an AI Agent (Worker) is compromised by a sophisticated Adversarial Attack or Prompt Injection, the "AMMIT Protocol" acts as an immune system isolating, freezing, and destroying the corrupted agent before it can poison the network.

AMMIT introduces the first reactive immune architecture for multi-agent LLM systems — where a dedicated Sentinel agent monitors live agent reasoning in real-time and triggers autonomous kill-and-respawn recovery upon detecting adversarial compromise.

Core innovations (summary):

- Reactive Immune Response: detect, kill, and respawn infected agents mid-execution (not just pre-filtering).
- LLM-watching-LLM Sentinel: behavioral monitoring of an agent's reasoning stream without seeing the source document.
- Zero-Trust MAS: distrust baked into graph topology; isolated memories and strict routing.

Tech stack (high-level): LangGraph orchestration, Ollama (local LLMs), DeBERTa for semantic scanning, PyMuPDF/pdfplumber for ingestion, and a Streamlit command dashboard.

```

