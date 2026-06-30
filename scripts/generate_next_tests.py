#!/usr/bin/env python3
"""Generate a next-tests.md from a performance.csv file.

Recommends repeating winning hook/angle patterns and dropping/reworking losing ones,
using the same classification thresholds as generate_campaign_report.py
(data/rubrics/performance-analysis-rubric.json).

Usage:
    python scripts/generate_next_tests.py <performance.csv> [--out <path>] [--campaign <name>]
"""
import argparse
import json
from pathlib import Path

from generate_campaign_report import classify, load_rows

REPO_ROOT = Path(__file__).resolve().parent.parent
RUBRIC_PATH = REPO_ROOT / "data" / "rubrics" / "performance-analysis-rubric.json"


def render_next_tests(campaign_name, rows):
    winners = sorted([r for r in rows if r["_label"] == "winner"], key=lambda r: r["ctr"], reverse=True)
    losers = sorted([r for r in rows if r["_label"] == "loser"], key=lambda r: r["ctr"])

    hypotheses = []
    for i, w in enumerate(winners[:3], start=1):
        hypotheses.append(
            f"## Hypothesis {i}: Double down on \"{w['hook']}\"\n\n"
            f"- Test: a new asset using the same hook style and angle (\"{w['angle']}\") with a different creator.\n"
            f"- Keep constant: hook style, angle, CTA.\n"
            f"- Measure: CTR, CPA vs. this asset's CTR {w['ctr']} / CPA ${w['cpa']:.2f}."
        )

    backlog = [f"- Rework or retire angle \"{l['angle']}\" (hook: \"{l['hook']}\")" for l in losers]

    body = "\n\n".join(hypotheses) if hypotheses else "No winners yet — re-run after the first performance review."
    backlog_section = "\n".join(backlog) if backlog else "- No clear losers to retire yet."

    return f"""# Next Creative Tests: {campaign_name}

{body}

## Backlog (not yet briefed)

{backlog_section}
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("performance_csv")
    parser.add_argument("--campaign", default=None)
    parser.add_argument("--out", default=None)
    args = parser.parse_args()

    perf_path = Path(args.performance_csv)
    if not perf_path.exists():
        print(f"File not found: {perf_path}")
        raise SystemExit(1)

    with open(RUBRIC_PATH) as f:
        rubric = json.load(f)

    rows = load_rows(perf_path)
    if not rows:
        print("No rows in performance CSV.")
        raise SystemExit(1)

    classified, _ = classify(rows, rubric)
    campaign_name = args.campaign or perf_path.parent.name
    content = render_next_tests(campaign_name, classified)

    out_path = Path(args.out) if args.out else perf_path.with_name("next-tests.generated.md")
    out_path.write_text(content)
    print(f"Wrote next tests -> {out_path}")


if __name__ == "__main__":
    main()
