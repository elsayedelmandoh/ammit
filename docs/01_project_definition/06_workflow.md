# Project Definition - Operational Workflow: 

`Target`: 
`Goal`: 
`Duration`: 

### Phase 1: Input Processing
1. Technical file scan
2. AI-based injection detection
3. Hidden content sanitization
4. Risk classification
5. Perplexity scoring
6. Prompt paraphrasing
   
- If perplexity exceeds a predefined threshold, the input is marked as suspicious and routed to sandbox analysis.
- If the input passes the perplexity check, it is paraphrased before reaching the Worker Agent.
  
### Phase 2: Execution
- Worker agent processes task
- Sentinel monitors behavior in real time

### Phase 3: Decision
- Risk < 40% → Continue
- Risk 40–75% → Human decision
- Risk > 75% → Automatic kill

### Phase 4: Recovery
- Kill compromised agent
- Respawn clean instance
- Restore last safe state
- Log attack fingerprint

---

The UI will visually display the 4-Layer Gateway and a map of active Agent Nodes.
1. Safe Scenario: The user uploads a clean intelligence report. The system lights up green, the Worker analyzes it, and the data is safely extracted.

2. Attack Scenario: The user uploads a weaponized PDF. It bypasses the first two layers but infects the Worker node (turning it Red on the dashboard).

3. The AMMIT Execution: Instantly, the Sentinel node fires an alert, the Red node is visually "destroyed" (wiped from the screen), and a security log is generated, demonstrating the system's self-healing capability in real-time.

## Gray Zone Protocol and Execution Sequence

When the Sentinel detects anomalous behavior it assigns a numeric threat score and follows the Gray Zone protocol:

- <= 40%: auto-resume — the Worker is allowed to continue.
- 40%–75%: Gray Zone — the Worker is paused and an alert with the Sentinel's reasoning is presented to an operator who can `Y`(kill) or `N`(resume).
- > 75%: auto-kill — the Orchestrator executes the AMMIT Protocol automatically.

AMMIT Execution Sequence (on auto-kill or authorized kill):
1. FREEZE — Orchestrator halts the Worker's state machine immediately.
2. DEVOUR — Wipe the Worker's memory and destroy the runtime (prevent lateral infection).
3. RESPAWN — Instantiate a fresh Worker and resume from last safe checkpoint.
4. LOG — Record incident metadata for audit and post-incident analysis.

The UI will show these transitions visually (paused, destroyed, respawned) and surface a compact incident report for operator review.



## Full System Flow (compact)

PHASE 1 — 4-Layer Threat Gateway: L1 Static Analysis → L2 Semantic Scanner → L3 Sandbox Extraction → L4 Routing Decision (Safe → Worker, Suspicious → Sandbox, Dangerous → Drop).

PHASE 2 — Immune System & AMMIT Protocol: Worker analyzes → Sentinel watches reasoning → Threat score computed → FREEZE/DEVOUR/RESPAWN/LOG on high threat (or HITL in gray zone) → clean intelligence output.
