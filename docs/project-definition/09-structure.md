# Project Definition - Project Structure (Where is the code?)

## Directory Structure
```text
User
  ↓
Guardrail Gateway
  ↓
Perplexity Filter
  ↓
Prompt Paraphraser
  ↓
Orchestrator
  ↓
Worker Agent  ← monitored by → Sentinel Agent
  ↓
Tool Layer
