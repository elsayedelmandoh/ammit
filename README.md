# ammit

AMMIT, the Active Multi-agent Machine Immune Threat System: the written design of an ITC competition entry in which a sentinel agent watches a worker agent's live reasoning for signs of compromise and, when it finds them, freezes the worker, wipes its memory and respawns it clean while the pipeline keeps running.

The repository is research and design. Nothing in it implements AMMIT.

## What is in the repository

| Path | What it is |
| --- | --- |
| `docs/01_project_definition/AMMIT_Project_Guide.md` | 274 lines: the problem, the pipeline, the five innovations the guide claims, a two-phase build plan, the ITC qualification checklist and a presentation guide |
| `docs/00_research/AutoGen_Paper.pdf`, `CAI_Paper.pdf`, `Perplexity_Paper.pdf` | Three 5-page summaries of published work, each with its citation: AutoGen (Wu et al., 2023), Constitutional AI (Bai et al., 2022), and detecting attacks by perplexity (Alon and Kamfonas, 2023) |
| `docs/00_research/apply_itc/` | The ITC competition material: track and challenge screenshots, deadlines, the project overview deck, and screenshots of the student-registration form (the form pages are blank) |
| `docs/00_research/notes.md`, `references.md` | Empty |
| `docs/00_research/todo.md` | 12 lines of research to-do |
| `docs/01_project_definition/00_quickstart.md` to `08_proposal.md` | Eight files that hold their heading and nothing else |
| `notebooks/00_quickstart.ipynb` | One heading cell |

## What it actually did

- Read three papers and wrote a five-page summary of each, with the citation and a section on what the paper means for AMMIT.
- Wrote the project guide: the threat model, the pipeline from a weaponised document through a four-layer gateway to a worker and a sentinel, the AMMIT protocol (freeze, devour, respawn, log), the gray-zone thresholds, the two-phase build plan and the competition checklist.
- Wrote the ITC submission material around it.

It did not build any of it. There is no code, no dataset, no evaluation and no demo.

## The design as written

![The AMMIT pipeline as written in the project guide](docs/figures/architecture.png)

The figure redraws the pipeline described in `AMMIT_Project_Guide.md`, box for box: the weaponised document into a four-layer threat gateway (static, semantic, sandbox, routing), the worker on Llama 3 writing its reasoning to LangGraph state, the sentinel on Mistral reading that reasoning stream and never the document, the LangGraph orchestrator as the only node with kill authority, the Streamlit dashboard for the gray zone between 40% and 75%, and the AMMIT protocol the sentinel's score fires. It is a picture of the written design. No box in it runs.

## Known limits

- The guide states that each of its five innovations "does not exist in any published paper or open-source project as of 2025". That is the guide's own claim. The repository holds no survey behind it, so it reads as a position to defend, not a finding.
- Detection accuracy, false-kill rate and respawn latency are all listed as things the evaluation benchmark would measure. None has been measured.
- The military-domain injection corpus the guide calls a research contribution does not exist yet; it is a plan for a dataset.
- No demo video, because nothing runs.

## Author

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
