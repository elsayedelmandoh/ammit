# Planning — Build Timeline

## 4-Week Build Roadmap

### Week 1 — Gateway + DeBERTa Fine-Tuning
- Implement L1 Static Analysis (PyMuPDF / pdfplumber metadata and macro scanning)
- Implement L2 Semantic Scanner (DeBERTa integration)
- Fine-tune DeBERTa on HackAPrompt and Tensor Trust adversarial datasets
- Implement L3 Sandbox Extraction (Docker air-gapped container)
- Implement L4 Routing Decision (LangGraph Router Node)
- Basic gateway pipeline integration test (clean doc → Worker, flagged doc → DROP)

### Week 2 — Worker + Sentinel Agents + LangGraph Wiring
- Implement Worker Agent (Llama 3 via Ollama) with step-by-step reasoning output to LangGraph state
- Implement Sentinel Agent (Mistral via Ollama) reading Worker reasoning chain only
- Wire Worker ↔ Sentinel in LangGraph graph
- Define behavioral baseline: log what normal Worker reasoning looks like across clean document samples
- State graph integration test: Sentinel receives Worker reasoning, outputs threat score

### Week 3 — AMMIT Protocol + HITL
- Implement L5 Perplexity Filter (GPT-2 scoring)
- Implement L6 Prompt Paraphraser (FLAN-T5)
- Implement Kill Controller (FREEZE → DEVOUR → RESPAWN → LOG sequence)
- Implement HITL interrupt logic (pause Worker on gray zone, await Y/N from operator)
- Implement incident logging (PostgreSQL, full metadata record)
- End-to-end attack scenario test: weaponized PDF → Sentinel fires → AMMIT Protocol executes

### Week 4 — Dashboard + Evaluation + QA
- Build Streamlit Command Dashboard (gateway status, agent node graph, threat gauge, HITL panel)
- Build demo scenarios (safe, attack, gray zone)
- Run evaluation benchmark (detection accuracy, false positive rate, respawn latency)
- QA and refinement
- Final demo preparation
