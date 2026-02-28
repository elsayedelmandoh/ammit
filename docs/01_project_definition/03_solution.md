# Project Definition - Solution
AMMIT consists of three integrated layers:

### 3.1 Guardrails (Prevention Layer)

Used to reduce attack surface:
- Multi-layer input scanning
- Prompt injection pattern detection
- Macro and script analysis
- Hidden content removal
- Risk classification (Safe / Sandbox / Drop)

### 3.2 Sentinel Agent (Detection Layer)

A dedicated AI agent that:
- Does NOT read user input
- Does NOT access original data
- Monitors **behavior and reasoning patterns** of the worker agent

The Sentinel detects:
- Sudden goal changes
- Abnormal reasoning trajectories
- Unauthorized tool usage
- Capability escalation attempts

### 3.3 Kill & Respawn (Recovery Layer)

When malicious behavior is detected:

1. **FREEZE** – Stop the worker agent
2. **DEVOUR** – Wipe its memory and context
3. **RESPAWN** – Create a clean agent instance
4. **LOG** – Record incident details

The system continues operating without collapse.

---

