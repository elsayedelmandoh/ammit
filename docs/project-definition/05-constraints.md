# Project Definition — Constraints

---

## Operational Constraints

### Local / Offline Deployment
All LLM inference must run locally via Ollama. No external API calls are permitted during document processing. This ensures:
- No sensitive intelligence data leaves the air-gapped environment
- System functions in disconnected or degraded network conditions
- Eliminates dependency on third-party API availability or rate limits

### No External Services During Execution
The pipeline (gateway, agents, orchestrator) must operate without internet access. External services (cloud LLMs, remote APIs) are only permitted for offline fine-tuning and dataset preparation steps.

---

## Architectural Constraints (Zero-Trust)

These constraints are structural — enforced by the LangGraph graph topology, not by runtime checks:

- **Sentinel never receives the source document** — the Sentinel node is wired to receive only the Worker's reasoning output, never the raw document text
- **Worker cannot access Sentinel state** — no shared memory between agents; each has isolated context
- **Orchestrator-only kill authority** — only the Orchestrator node can execute a freeze/kill/respawn command; no agent can self-terminate or terminate another
- **No shared memory between agents** — each agent operates on its own isolated memory to prevent lateral infection if one is compromised

---

## Military Domain Constraints

- **Data sovereignty** — no cloud processing; all data remains on-premise
- **Audit trail required** — every incident must be logged with full metadata (timestamp, threat score, Sentinel reasoning, document hash, recovery time)
- **Human authority for ambiguous threats** — system must pause and escalate to a human operator for any threat score in the 40–75% gray zone; autonomous action is only permitted at the extremes (< 40% auto-resume, > 75% auto-kill)

---

## Hardware Constraints

- Local LLM inference (Llama 3, Mistral) requires GPU with sufficient VRAM for simultaneous Worker + Sentinel model loading
- DeBERTa fine-tuning requires a GPU environment (can be performed offline before deployment)
- Redis and PostgreSQL must be available locally for state persistence and incident logging
