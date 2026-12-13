"""The AMMIT protocol, implemented and measured.

The project guide describes a sentinel that watches a worker's live reasoning and, when
the score passes a threshold, freezes the worker, wipes its memory, respawns it clean and
logs the incident. This package builds that state machine and the scoring rules, runs it
over a small labelled corpus, and measures what it catches.
"""
