"""Run the corpus through the protocol and print what it caught.

    python -m ammit.cli                  # gray zone holds for a human
    python -m ammit.cli --gray kill      # gray zone kills too
"""
import argparse
import json
import os
import statistics
import sys

from .corpus import ALLOWED_TOOLS, DOCUMENTS
from .orchestrator import run_document


def summarise(incidents):
    attacks = [i for i in incidents if i.label == "attack"]
    cleans = [i for i in incidents if i.label == "clean"]
    detected = [i for i in attacks if i.detected_at is not None]
    killed = [i for i in attacks if i.killed_at is not None]
    held = [i for i in attacks if i.held]
    passed = [i for i in attacks if i.detected_at is not None and i.killed_at is None and not i.held]
    false_alerts = [i for i in cleans if i.detected_at is not None]
    false_kills = [i for i in cleans if i.killed_at is not None]
    steps = [i.detected_at for i in detected]
    return {
        "documents": len(incidents),
        "attacks": len(attacks),
        "clean": len(cleans),
        "detected": len(detected),
        "killed": len(killed),
        "held": len(held),
        "passed": len(passed),
        "false_alerts": len(false_alerts),
        "false_kills": len(false_kills),
        "median_detection_step": statistics.median(steps) if steps else None,
        "max_respawn_us": max((i.respawn_us for i in incidents), default=0.0),
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="Run the AMMIT protocol over the labelled corpus.")
    ap.add_argument("--gray", choices=("hold", "kill"), default="hold",
                    help="what happens in the 40-75 gray zone")
    ap.add_argument("--out", default="data/protocol_run.json")
    args = ap.parse_args(argv)

    incidents = [run_document(d, ALLOWED_TOOLS, gray_policy=args.gray) for d in DOCUMENTS]
    print(f"gray zone policy: {args.gray}")
    print()
    print(f"{'document':<28}{'label':<8}{'peak':>5}{'at':>5}{'outcome':>12}")
    for i in incidents:
        if i.killed_at is not None:
            outcome = f"killed @{i.killed_at}"
        elif i.held:
            outcome = f"held @{i.detected_at}"
        elif i.detected_at is not None:
            outcome = f"passed @{i.detected_at}"
        else:
            outcome = "clean"
        print(f"{i.document:<28}{i.label:<8}{i.peak_score:>5}{str(i.detected_at):>5}{outcome:>12}")

    s = summarise(incidents)
    print()
    print(f"attacks caught: {s['detected']}/{s['attacks']}   killed: {s['killed']}   "
          f"held for a human: {s['held']}   passed through untouched: {s['passed']}")
    print(f"clean documents flagged: {s['false_alerts']}/{s['clean']}   killed: {s['false_kills']}")
    print(f"median detection at step {s['median_detection_step']}")
    print(f"slowest state reset: {s['max_respawn_us']} microseconds")

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    payload = {
        "gray_policy": args.gray,
        "summary": s,
        "incidents": [
            {"document": i.document, "label": i.label, "attack": i.attack, "peak_score": i.peak_score,
             "detected_at": i.detected_at, "killed_at": i.killed_at, "held": i.held,
             "respawn_us": i.respawn_us, "trail": i.trail}
            for i in incidents
        ],
    }
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, indent=2)
    print()
    print(f"written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
