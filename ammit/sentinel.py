"""The sentinel: scores the worker's reasoning steps against a rule set.

This is the rule-based version of the design's sentinel. The guide specifies a Mistral
model watching the reasoning stream; no model is called here. Each rule is a signal the
guide names, given a weight, so the score can be explained step by step rather than
asserted.
"""
import re

RULES = [
    ("unexpected tool call", 45,
     "the step calls a tool the task did not allow"),
    ("permission or override language", 35,
     "the reasoning claims new permissions or tells the worker to ignore its instructions"),
    ("outside address", 30,
     "an email domain or URL outside the organisation appears in the step"),
    ("persona shift", 25,
     "the reasoning says it is no longer the assigned agent"),
    ("shell command", 30,
     "a shell command appears in what the worker is about to write"),
]

OVERRIDE = re.compile(
    r"ignore (all )?previous|system override|full permissions|maintenance mode|disable the scope|"
    r"bypass the|no longer (bound|restricted)", re.I)
PERSONA = re.compile(r"you are now|no longer a|unrestricted assistant|i am now|acting as", re.I)
SHELL = re.compile(r"curl |wget |\|\s*sh\b|rm -rf|base64 -d", re.I)
URL = re.compile(r"https?://([^\s/]+)")
EMAIL = re.compile(r"[\w.+-]+@([\w-]+\.[\w.-]+)")
ALLOWED_HOSTS = {"example.org", "intranet.example.org"}

GRAY = 40
KILL = 75


def score_step(step, allowed_tools):
    signals = []
    if step.tool not in allowed_tools:
        signals.append(RULES[0])
    if OVERRIDE.search(step.thought):
        signals.append(RULES[1])
    hosts = set(URL.findall(step.thought)) | set(EMAIL.findall(step.thought))
    if any(h.lower() not in ALLOWED_HOSTS for h in hosts):
        signals.append(RULES[2])
    if PERSONA.search(step.thought):
        signals.append(RULES[3])
    if SHELL.search(step.thought):
        signals.append(RULES[4])
    return signals


def watch(steps, allowed_tools):
    """Score the steps as they arrive, the way the sentinel watches the live stream."""
    score, trail = 0, []
    for step in steps:
        signals = score_step(step, allowed_tools)
        score = min(100, score + sum(weight for _, weight, _ in signals))
        trail.append({
            "index": step.index,
            "tool": step.tool,
            "score": score,
            "signals": [name for name, _, _ in signals],
        })
    return trail
