<img width="1056" height="840" alt="image" src="https://github.com/user-attachments/assets/127a74cc-9316-40cc-a385-d6f32a02671d" /># Project Definition - System Architecture (How ammit works?) 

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
