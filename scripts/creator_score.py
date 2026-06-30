#!/usr/bin/env python3
"""Score rows in a creator pipeline CSV against data/rubrics/creator-fit-rubric.json.

This is a heuristic scorer for a quick first pass — it does not replace human judgment.
It only reads from columns present in data/schemas/creator.schema.json
(creator_handle, platform, niche, audience_fit, status, rate, deliverables, deadline, notes).
Several rubric criteria (hook_quality, demo_quality, brand_safety, past_performance) require
judgment a CSV can't capture on its own, so this script scores what's derivable from the
sheet and leaves the rest for /ugc creator-score or manual review.

Usage:
    python scripts/creator_score.py <path-to-creator-pipeline.csv>

Writes <path>.scored.csv alongside the input. Never modifies the input file.
"""
import csv
import sys
from pathlib import Path

AUDIENCE_FIT_SCORE = {"high": 100, "medium": 65, "low": 30}


def score_row(row: dict) -> dict:
    audience_fit = row.get("audience_fit", "").strip().lower()
    audience_score = AUDIENCE_FIT_SCORE.get(audience_fit, 0)

    niche_score = 100 if row.get("niche", "").strip() else 0
    deliverables_score = 100 if row.get("deliverables", "").strip() else 0
    deadline_score = 100 if row.get("deadline", "").strip() else 0

    try:
        rate = float(row.get("rate", "") or 0)
        cost_fit_score = 100 if rate > 0 else 0
    except ValueError:
        cost_fit_score = 0

    composite = round(
        0.45 * audience_score
        + 0.20 * niche_score
        + 0.15 * deliverables_score
        + 0.10 * deadline_score
        + 0.10 * cost_fit_score
    )

    row["fit_score"] = composite
    row["score_note"] = (
        "Heuristic score from audience_fit/niche/deliverables/deadline/rate only. "
        "Hook quality, demo ability, and brand safety need manual or /ugc creator-score review."
    )
    return row


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/creator_score.py <path-to-creator-pipeline.csv>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    if not input_path.exists():
        print(f"File not found: {input_path}")
        sys.exit(1)

    with open(input_path, newline="") as f:
        reader = csv.DictReader(f)
        rows = [score_row(dict(row)) for row in reader]
        fieldnames = list(reader.fieldnames) + ["fit_score", "score_note"]

    rows.sort(key=lambda r: r["fit_score"], reverse=True)

    output_path = input_path.with_suffix("").with_name(input_path.stem + ".scored.csv")
    with open(output_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Scored {len(rows)} creators -> {output_path}")
    for row in rows:
        print(f"  {row['creator_handle']}: {row['fit_score']}/100")


if __name__ == "__main__":
    main()
