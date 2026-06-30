#!/usr/bin/env python3
"""Generate a weekly UGC report from a performance.csv file.

Classifies rows as winner/loser/middling using the thresholds in
data/rubrics/performance-analysis-rubric.json, then writes a report with
summary, top creators, top hooks, top angles, worst performers, rights risks,
and next tests sections (template: templates/reports/weekly-ugc-report.md).

Usage:
    python scripts/generate_campaign_report.py <performance.csv> [--out <path>] [--rights <rights.csv>]
"""
import argparse
import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RUBRIC_PATH = REPO_ROOT / "data" / "rubrics" / "performance-analysis-rubric.json"


def load_rows(path: Path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def to_float(value, default=0.0):
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


def classify(rows, rubric):
    cpas = [to_float(r["cpa"]) for r in rows if to_float(r["cpa"]) > 0]
    median_cpa = statistics.median(cpas) if cpas else 0
    winner_cfg = rubric["winner_thresholds"]
    loser_cfg = rubric["loser_thresholds"]

    classified = []
    for r in rows:
        ctr = to_float(r["ctr"])
        cpa = to_float(r["cpa"])
        is_winner = ctr >= winner_cfg["ctr_min_percent"] and (
            median_cpa == 0 or cpa <= median_cpa * winner_cfg["cpa_max_relative_to_median"]
        )
        is_loser = ctr <= loser_cfg["ctr_max_percent"] or (
            median_cpa > 0 and cpa >= median_cpa * loser_cfg["cpa_min_relative_to_median"]
        )
        label = "winner" if is_winner else ("loser" if is_loser else "middling")
        classified.append({**r, "_label": label, "ctr": ctr, "cpa": cpa})
    return classified, median_cpa


def group_avg(rows, key):
    groups = defaultdict(list)
    for r in rows:
        groups[r[key]].append(r)
    out = []
    for name, group in groups.items():
        avg_ctr = round(statistics.mean(r["ctr"] for r in group), 2)
        avg_cpa = round(statistics.mean(r["cpa"] for r in group), 2)
        out.append((name, avg_ctr, avg_cpa, len(group)))
    return sorted(out, key=lambda x: x[1], reverse=True)


def render_table(rows, headers):
    lines = ["| " + " | ".join(headers) + " |", "|" + "---|" * len(headers)]
    for row in rows:
        lines.append("| " + " | ".join(str(v) for v in row) + " |")
    return "\n".join(lines)


def render_report(campaign_name, rows, median_cpa, rights_risks):
    winners = [r for r in rows if r["_label"] == "winner"]
    losers = [r for r in rows if r["_label"] == "loser"]

    summary = (
        f"{len(rows)} asset(s) analyzed. Median CPA: ${median_cpa:.2f}. "
        f"{len(winners)} winner(s), {len(losers)} loser(s)."
    )

    creator_table = render_table(
        [(name, count, ctr, f"${cpa:.2f}") for name, ctr, cpa, count in group_avg(rows, "creator_handle")],
        ["Creator", "Assets", "Avg CTR", "Avg CPA"],
    )
    hook_table = render_table(
        [(name, ctr, f"${cpa:.2f}") for name, ctr, cpa, _ in group_avg(rows, "hook")],
        ["Hook", "CTR", "CPA"],
    )
    angle_table = render_table(
        [(name, ctr, f"${cpa:.2f}") for name, ctr, cpa, _ in group_avg(rows, "angle")],
        ["Angle", "CTR", "CPA"],
    )
    worst_table = render_table(
        [(r["asset_id"], r.get("notes", ""), f"CTR {r['ctr']} / CPA ${r['cpa']:.2f}") for r in losers],
        ["Asset", "Issue", "Notes"],
    ) if losers else "No losers in this period."

    rights_section = rights_risks if rights_risks else "No rights data provided — run /ugc rights-check to populate this section."

    next_tests = []
    if winners:
        top = sorted(winners, key=lambda r: r["ctr"], reverse=True)[0]
        next_tests.append(f"- Repeat the winning hook style: \"{top['hook']}\" (angle: {top['angle']}).")
    if losers:
        worst = sorted(losers, key=lambda r: r["ctr"])[0]
        next_tests.append(f"- Drop or rework the angle: \"{worst['angle']}\" (hook: \"{worst['hook']}\").")
    next_tests.append("- Run /ugc next-tests for a full next batch of creative tests.")

    return f"""# Weekly UGC Report: {campaign_name}

## Summary

{summary}

## Top creators

{creator_table}

## Top hooks

{hook_table}

## Top angles

{angle_table}

## Worst performers

{worst_table}

## Rights risks

{rights_section}

## Next tests

{chr(10).join(next_tests)}
"""


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("performance_csv")
    parser.add_argument("--campaign", default=None, help="Campaign name for the report header")
    parser.add_argument("--out", default=None, help="Output path (default: <dir of input>/weekly-report.generated.md)")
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

    classified, median_cpa = classify(rows, rubric)
    campaign_name = args.campaign or perf_path.parent.name
    report = render_report(campaign_name, classified, median_cpa, rights_risks=None)

    out_path = Path(args.out) if args.out else perf_path.with_name("weekly-report.generated.md")
    out_path.write_text(report)
    print(f"Wrote report -> {out_path}")


if __name__ == "__main__":
    main()
