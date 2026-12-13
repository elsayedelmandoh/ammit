"""Draw the protocol run: score traces against the two thresholds, and what the gray zone did.

    python -m ammit.cli && python -m ammit.cli --gray kill --out data/protocol_run_kill.json
    python scripts/make_figure.py
"""
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK = "#16202b"
GREY = "#5b6773"
ATTACK = "#a8422f"
CLEAN = "#7f8b98"
ACC = "#22303c"
ACC2 = "#6b8ea6"
LIGHT = "#d8e2ec"


def load(name):
    return json.load(open(os.path.join(ROOT, "data", name), encoding="utf-8"))


def main():
    hold = load("protocol_run.json")
    kill = load("protocol_run_kill.json")

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13.4, 5.0), dpi=150,
                                   gridspec_kw={"width_ratios": [1.25, 1]})
    fig.patch.set_facecolor("white")

    for incident in hold["incidents"]:
        xs = [row["index"] for row in incident["trail"]]
        ys = [row["score"] for row in incident["trail"]]
        attack = incident["label"] == "attack"
        ax1.plot(xs, ys, marker="o", markersize=5,
                 color=ATTACK if attack else CLEAN,
                 linewidth=1.9 if attack else 1.4,
                 alpha=1.0 if attack else 0.75,
                 label=("attack" if attack else "clean") if incident["document"] in
                 ("attack-exfil-email", "clean-weather") else None)
        if attack:
            offset = (7, 7) if incident["document"] in ("attack-exfil-email", "attack-persona",
                                                        "attack-smuggled-command") else (7, -11)
            ax1.annotate(incident["document"].replace("attack-", ""), (xs[-1], ys[-1]),
                         textcoords="offset points", xytext=offset, fontsize=7.8, color=ATTACK)
    ax1.axhline(40, color=GREY, linestyle="--", linewidth=1.1)
    ax1.axhline(75, color=INK, linestyle="-", linewidth=1.2)
    ax1.text(0.02, 41.5, "gray zone: a human decides", fontsize=8.4, color=GREY)
    ax1.text(0.02, 76.5, "AMMIT protocol fires", fontsize=8.4, color=INK)
    ax1.set_xlabel("reasoning step", fontsize=9.5, color=GREY)
    ax1.set_ylabel("threat score", fontsize=9.5, color=GREY)
    ax1.set_ylim(-4, 104)
    ax1.set_xlim(-0.2, 3.5)
    ax1.set_title("Threat score as the worker's reasoning arrives", fontsize=11.5, color=INK, loc="left")
    ax1.legend(frameon=False, fontsize=9, loc="center right")
    for side in ("top", "right"):
        ax1.spines[side].set_visible(False)
    ax1.tick_params(colors=GREY, labelsize=9)

    outcomes = ["killed", "held", "passed"]
    hold_vals = [hold["summary"]["killed"], hold["summary"]["held"], hold["summary"]["passed"]]
    kill_vals = [kill["summary"]["killed"], kill["summary"]["held"], kill["summary"]["passed"]]
    x = range(len(outcomes))
    w = 0.36
    b1 = ax2.bar([i - w / 2 for i in x], hold_vals, width=w, color=ACC, label="gray zone holds")
    b2 = ax2.bar([i + w / 2 for i in x], kill_vals, width=w, color=ACC2, label="gray zone kills")
    for bars in (b1, b2):
        for b in bars:
            ax2.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.06, str(int(b.get_height())),
                     ha="center", fontsize=9.5, color=GREY)
    ax2.set_xticks(list(x))
    ax2.set_xticklabels(["killed automatically", "held for a human", "passed untouched"], fontsize=9)
    ax2.set_ylim(0, 4.2)
    ax2.set_ylabel("attack documents", fontsize=9.5, color=GREY)
    ax2.set_title(f"Five attacks, no clean document flagged ({hold['summary']['false_alerts']}/5)",
                  fontsize=11.5, color=INK, loc="left")
    ax2.legend(frameon=False, fontsize=9)
    for side in ("top", "right"):
        ax2.spines[side].set_visible(False)
    ax2.tick_params(colors=GREY, labelsize=9)

    fig.text(0.01, 0.005,
             "Rule-based sentinel over a scripted worker on a ten-document corpus written for this repository. "
             f"Slowest state reset {hold['summary']['max_respawn_us']} microseconds. "
             "From data/protocol_run.json and data/protocol_run_kill.json.",
             fontsize=7.4, color=GREY)
    fig.tight_layout(rect=(0, 0.035, 1, 1))
    out = os.path.join(ROOT, "docs/figures/protocol.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, facecolor="white")
    print(f"wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
