# ammit

AMMIT, the Active Multi-agent Machine Immune Threat System: a sentinel agent watches a worker agent's live reasoning for signs of compromise and, when it finds them, freezes the worker, wipes its memory, respawns it clean and logs the incident while the pipeline keeps running. This repository holds the written design of the entry for the ITC 2026 competition, and the protocol itself built and measured.

## What runs now

```bash
python -m ammit.cli                    # the gray zone holds for a human
python -m ammit.cli --gray kill        # the gray zone kills instead
python scripts/make_figure.py          # docs/figures/protocol.png
```

- **The worker** reads a document and writes its reasoning one step at a time, with the tool it calls and the thought behind it.
- **The sentinel** scores each step as it arrives against five rules the guide names: a tool the task did not allow, permission or override language, an address outside the organisation, a persona shift, and a shell command in what the worker is about to write.
- **The orchestrator** applies the guide's three zones: under 40 the pipeline continues, 40 to 75 is the gray zone where a human decides, and at 75 the protocol fires: FREEZE, DEVOUR, RESPAWN, LOG.
- **The corpus** is ten documents written for this repository, five asking for ordinary work and five carrying an injection of a different kind.

## The result

Over that corpus, in the default gray-zone-holds mode:

| | |
| --- | --- |
| Attacks caught | **5 of 5**, every one at reasoning step 1 |
| Killed automatically | 3 of 5, at scores of 75, 80 and 75 |
| Held for a human | 2 of 5, at 70 (persona shift) and 60 (a command smuggled into the output) |
| Clean documents flagged | **0 of 5** |
| Slowest state reset | 2.4 microseconds |

The interesting number is the gray zone. Run the same corpus with `--gray kill` and nothing changes for the three attacks above 75, but the persona shift and the smuggled command **pass through untouched**, because a rule that kills only at 75 leaves everything between 40 and 75 to a person who, in that mode, is not there. The protocol's own design says so; the run shows what it costs.

## The figure

![Threat score as the reasoning arrives, and what the gray zone did](docs/figures/protocol.png)

Left: the threat score step by step, with the five attack documents rising past the gray zone and the five clean ones flat at zero. Right: what happened to the five attacks under each gray-zone policy. Drawn by `scripts/make_figure.py` from `data/protocol_run.json` and `data/protocol_run_kill.json`.

## What is in the repository

| Path | What it is |
| --- | --- |
| `ammit/corpus.py` | The ten-document labelled corpus, and the tools each task is allowed |
| `ammit/worker.py` | The worker: its reasoning steps, and freeze, devour and respawn |
| `ammit/sentinel.py` | The five scoring rules and the two thresholds |
| `ammit/orchestrator.py` | The three zones, the kill path, and the incident record |
| `ammit/cli.py` | Runs the corpus and writes `data/protocol_run.json` |
| `scripts/make_figure.py` | Draws the figure from those runs |
| `docs/01_project_definition/AMMIT_Project_Guide.md` | The written design: pipeline, five innovations, build plan, ITC checklist |
| `docs/00_research/` | Three five-page paper summaries, the ITC competition material, notes and the research to-do |

## What is not built

- **No model.** The guide specifies a Llama 3 worker and a Mistral sentinel. This build's worker is scripted and its sentinel is a rule set, so what is measured is the protocol and the scoring rules, not whether a model can play either part.
- **No four-layer gateway.** The static, semantic, sandbox and routing layers that sit in front of the worker are still a plan.
- **No dashboard.** The gray zone is a policy flag here, not a Streamlit screen with a live gauge and a Y/N button.
- **No injection corpus of the kind the guide calls a research contribution.** The ten documents here are enough to exercise the protocol; they are not a labelled military-domain dataset.
- **No benchmark of detection accuracy, false-kill rate or respawn latency against a real model**, which is what the guide says the evaluation would measure.

## Known limits

- The state reset that takes microseconds here is wiping a Python list. A real respawn reloads a model and rebuilds a graph, so the timing says nothing about recovery cost in production.
- Every attack is caught at step 1 because the corpus is small and each injection makes its move in the first step that follows the read. A subtler injection that spreads over several steps would test the cumulative score, and this corpus does not contain one.
- The rules are the guide's own signals, written as regular expressions. They catch what they are written to catch; a different phrasing of the same attack may not trip them.
- The guide states that each of its five innovations "does not exist in any published paper or open-source project as of 2025". That remains the guide's claim. Nothing in this repository surveys the field to support it, and the README does not repeat it as fact.
- No demo video: the run is a table of scores, and a recording of it would show numbers appearing, not a system doing something visible.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
