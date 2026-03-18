# Results — Performance Comparison

## AMMIT vs Existing State-of-the-Art Systems

| Dimension | Existing System | Existing Approach | AMMIT's Approach |
|-----------|----------------|-------------------|-----------------|
| Input defense | Rebuff, NeMo-Guardrails | Static prompt injection filters — pre-execution only | Reactive immune response — detect, kill, and self-heal in a live running graph |
| Runtime monitoring | LLM-as-judge | Evaluates final output after the fact | Real-time Sentinel watches live agent reasoning mid-execution |
| Agent trust model | AutoGen, CrewAI | Agents trust each other by default | Zero-trust MAS topology — security baked into LangGraph architecture, not bolted on |
| Adversarial datasets | HackAPrompt, Tensor Trust | General-purpose attack corpus | Military/intelligence-domain injection corpus (novel — does not exist publicly) |
| Human-in-the-loop | Standard AI HITL | Approve or review AI outputs before delivery | Authorize kill command against a live agent in real time |

---

## What Existing Systems Cannot Do

- **No existing system kills a live agent mid-task and reinstantiates a clean replacement automatically.**
- **No existing system monitors live agent reasoning in real-time** — only outputs, and only after the fact.
- **No existing framework makes zero-trust a structural property** — all add security as a runtime wrapper.
- **No existing HITL interface gives operators kill authority over a live agent** — only output approval.

---

## Experimental Results

*(To be filled after evaluation runs — see `01-evaluation.md` for methodology.)*

| Metric | Target | Measured |
|--------|--------|---------|
| Detection accuracy (gateway) | > 90% | — |
| False positive rate | < 5% | — |
| Respawn latency | < 5s | — |
| Sentinel true positive rate | > 85% | — |
| Gray zone classification rate | — | — |
