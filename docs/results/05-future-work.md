# Results — Future Work

---

## 1. Military Injection Corpus — Expansion and Public Release
The military/intelligence-domain injection corpus created for this project is the first of its kind. Future work includes:
- Expanding the corpus with more attack styles (privilege escalation, data exfiltration patterns, multi-turn injection)
- Working with domain experts to validate realism of attack scenarios
- Potential public release to enable community benchmarking of domain-specific injection defenses

## 2. Sentinel Fine-Tuning on Behavioral Data
The current Sentinel (Mistral via Ollama) uses zero-shot behavioral monitoring. Future work:
- Collect behavioral traces from Worker agents across clean and adversarial runs
- Fine-tune the Sentinel on this behavioral dataset to improve detection accuracy and reduce gray zone false positives
- Explore smaller, faster behavioral monitoring models (distilled from Mistral)

## 3. Multi-Agent Graph Scaling
The current architecture assumes one Worker and one Sentinel. Future work:
- Multiple Worker agents processing documents in parallel (higher throughput)
- Multiple Sentinel agents — one per Worker — with cross-Sentinel consensus for kill decisions
- Sentinel-of-Sentinels: a meta-monitoring layer for Sentinel compromise detection

## 4. Red Team Evaluation Against Adaptive Adversaries
Current evaluation uses fixed adversarial datasets. Future work:
- Engage human red teamers to attempt to bypass AMMIT with novel, adaptive attack strategies
- Measure AMMIT's resilience against adversaries who know the system architecture
- Evaluate the zero-trust structural enforcement under adversarial conditions

## 5. Formal Academic Publication
- Write and submit a research paper documenting the AMMIT architecture, evaluation methodology, and results
- Target venues: security-focused ML venues (IEEE S&P, USENIX Security, ACL workshops on LLM safety)
- Contribution: first published description of a reactive immune architecture for multi-agent LLM systems
