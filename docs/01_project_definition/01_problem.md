# Project Definition - Problem
Modern AI applications increasingly rely on **multi-agent architectures**, where several LLM-based agents collaborate to solve tasks.

These systems face critical threats:

- **Prompt Injection**: Malicious instructions hidden inside external data (PDFs, webpages, resumes, logs).
- **Jailbreak Attacks**: Attempts to force the model to ignore safety rules, escalate privileges, or leak internal logic.

### Limitations of Existing Guardrails

Traditional guardrails:
- Operate **before execution**
- Rely on filters, templates, or prompt engineering
- Fail silently if an attack bypasses them

Once compromised, the system has **no recovery mechanism**.

---
