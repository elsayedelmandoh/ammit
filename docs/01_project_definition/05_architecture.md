## # Project Definition - Architecture (how ammit works?)

AMMIT follows a **Zero Trust Architecture**:

> No agent trusts another agent.

### Core Components
- User
- Guardrail Gateway
- Orchestrator
- Worker Agent
- Sentinel Agent
- Kill Controller
- Logging System
- Human Oversight Interface

### Isolation Principles
- No shared memory between agents
- Worker cannot access Sentinel
- Sentinel cannot execute tools
- Only Orchestrator can terminate agents

---
