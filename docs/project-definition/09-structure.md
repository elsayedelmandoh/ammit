# Project Definition — Project Structure

## Component Hierarchy

```
User
  ↓
Guardrail Gateway (6-Layer)
  ├── L1: Static Analysis
  ├── L2: Semantic Scanner (DeBERTa)
  ├── L3: Sandbox Extraction
  ├── L4: Routing Decision
  ├── L5: Perplexity Filter (GPT-2)
  └── L6: Prompt Paraphraser (FLAN-T5)
        ↓
    Orchestrator (LangGraph)
    ├── Worker Agent (Llama 3) ←──── monitored by ────→ Sentinel Agent (Mistral)
    │     ↓                                                      ↓
    │  Tool Layer                                        Threat Score (0–100%)
    │                                                           ↓
    │                                              ┌────────────┴────────────┐
    │                                              │                         │
    │                                         Gray Zone                  Auto-kill
    │                                         (40–75%)                   (> 75%)
    │                                              ↓                         ↓
    │                                         HITL Interface          Kill Controller
    │                                         (Streamlit)            FREEZE→DEVOUR→RESPAWN
    ↓                                                                        ↓
Clean Intelligence Output ←─────────────────────────────── RESPAWN + LOG
```

---

## Proposed Code Directory Structure

```
ammit/
├── src/
│   ├── gateway/                   # Phase 1: 6-Layer Threat Gateway
│   │   ├── l1_static_analysis.py  # Metadata, macros, malware scan (PyMuPDF, pdfplumber)
│   │   ├── l2_semantic_scanner.py # DeBERTa injection detection
│   │   ├── l3_sandbox_extraction.py # Formatting strip in isolated env
│   │   ├── l4_router.py           # Routing decision (safe/suspicious/dangerous)
│   │   ├── l5_perplexity_filter.py # GPT-2 perplexity scoring
│   │   ├── l6_paraphraser.py      # FLAN-T5 prompt paraphrasing
│   │   └── gateway.py             # Gateway pipeline entrypoint
│   │
│   ├── agents/                    # Phase 2: Agent definitions
│   │   ├── worker_agent.py        # Llama 3 Worker — document analysis & reasoning
│   │   ├── sentinel_agent.py      # Mistral Sentinel — behavioral monitoring
│   │   └── sandbox_agent.py       # Interrogation Sandbox for suspicious docs
│   │
│   ├── orchestrator/              # LangGraph graph and state management
│   │   ├── graph.py               # LangGraph state machine definition
│   │   ├── state.py               # Shared state schema
│   │   ├── kill_controller.py     # FREEZE → DEVOUR → RESPAWN → LOG logic
│   │   └── hitl.py                # Human-in-the-loop interrupt and resume
│   │
│   ├── models/                    # Model loading and configuration
│   │   ├── ollama_client.py       # Ollama interface for Llama 3 / Mistral
│   │   └── deberta_scanner.py     # DeBERTa model loader and inference
│   │
│   └── logging/                   # Incident logging
│       ├── incident_logger.py     # PostgreSQL incident record writer
│       └── schemas.py             # Incident log schema
│
├── dashboard/                     # Streamlit Command Dashboard
│   ├── app.py                     # Streamlit entrypoint
│   ├── components/
│   │   ├── gateway_view.py        # Visual 6-layer gateway status
│   │   ├── agent_graph_view.py    # Live agent node graph
│   │   ├── threat_gauge.py        # Sentinel threat score gauge
│   │   └── hitl_panel.py          # Y/N kill command interface
│   └── styles/
│
├── data/                          # Datasets
│   ├── hackaprompt/               # HackAPrompt dataset
│   ├── tensor_trust/              # Tensor Trust dataset
│   ├── jailbreakbench/            # JailbreakBench / JBB-Behaviors
│   └── military_corpus/           # Novel military injection corpus (to be created)
│
├── training/                      # Model fine-tuning scripts
│   └── finetune_deberta.py        # DeBERTa fine-tuning on adversarial datasets
│
├── tests/                         # Test suite
│   ├── test_gateway.py            # Gateway layer unit tests
│   ├── test_agents.py             # Worker and Sentinel agent tests
│   ├── test_orchestrator.py       # LangGraph state machine tests
│   ├── test_kill_controller.py    # FREEZE/DEVOUR/RESPAWN tests
│   └── test_scenarios.py          # End-to-end safe/attack/gray-zone scenarios
│
├── docs/                          # Project documentation (this folder)
├── docker-compose.yml             # Redis, PostgreSQL, sandbox container
├── requirements.txt
└── README.md
```

> See `07-architecture.md` for component responsibilities and data flow.
