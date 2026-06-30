#!/usr/bin/env python3
"""Score a UGC creator brief against data/rubrics/brief-score-rubric.json.

Usage:
    python scripts/brief_lint.py <path-to-brief.md>
"""
import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
RUBRIC_PATH = REPO_ROOT / "data" / "rubrics" / "brief-score-rubric.json"

# Each check returns True if the brief satisfies that rubric criterion.
# Keyed by rubric criterion id.
CHECKS = {
    "single_customer_pain": lambda text: bool(
        re.search(r"##\s*the one problem|##\s*problem|single customer pain", text, re.I)
    ),
    "creator_clarity": lambda text: bool(
        re.search(r"##\s*talking points|##\s*creator clarity", text, re.I)
    ),
    "product_proof": lambda text: bool(
        re.search(r"##\s*the product moment|product moment", text, re.I)
    ),
    "hook_quality": lambda text: len(re.findall(r"^\s*\d+\.\s+.+", text, re.M)) >= 2
    and bool(re.search(r"hook", text, re.I)),
    "visual_direction": lambda text: bool(
        re.search(r"shot list|filming|visual|screen recording|talking head", text, re.I)
    ),
    "creator_freedom": lambda text: bool(
        re.search(r"creative freedom|your own words|your own story|your own style", text, re.I)
    ),
    "cta_clarity": lambda text: bool(re.search(r"##\s*cta|call to action", text, re.I)),
    "compliance_risks": lambda text: bool(
        re.search(r"do.?not.?say|compliance", text, re.I)
    ),
    "deliverables_clarity": lambda text: bool(
        re.search(r"##\s*deliverables", text, re.I)
        and re.search(r"deadline|due|YYYY-MM-DD|\d{4}-\d{2}-\d{2}", text, re.I)
    ),
    "performance_testability": lambda text: bool(
        re.search(r"hook|angle", text, re.I) and re.search(r"\d+\.\s+.+", text)
    ),
}

LABELS = {
    "single_customer_pain": "Single customer pain",
    "creator_clarity": "Creator clarity (talking points)",
    "product_proof": "Product proof (product moment)",
    "hook_quality": "Hook quality (example hooks present)",
    "visual_direction": "Visual direction",
    "creator_freedom": "Creator freedom",
    "cta_clarity": "CTA clarity",
    "compliance_risks": "Compliance risks (do-not-say list)",
    "deliverables_clarity": "Deliverables clarity (count/format/deadline)",
    "performance_testability": "Performance testability (hooks/angles enumerated)",
}


def load_rubric():
    with open(RUBRIC_PATH) as f:
        return json.load(f)


def lint(text: str, rubric: dict):
    results = []
    score = 0
    for criterion in rubric["criteria"]:
        cid = criterion["id"]
        weight = criterion["weight"]
        passed = CHECKS[cid](text)
        if passed:
            score += weight
        results.append((cid, LABELS.get(cid, cid), weight, passed))
    return score, results


def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/brief_lint.py <path-to-brief.md>")
        sys.exit(1)

    brief_path = Path(sys.argv[1])
    if not brief_path.exists():
        print(f"File not found: {brief_path}")
        sys.exit(1)

    text = brief_path.read_text()
    rubric = load_rubric()
    score, results = lint(text, rubric)

    print(f"Brief Score: {score}/{rubric['max_score']}")
    print()
    failed = [r for r in results if not r[3]]
    if failed:
        print("Missing / weak:")
        for cid, label, weight, passed in failed:
            print(f"  - {label} ({weight} pts)")
    else:
        print("All rubric criteria satisfied.")
    print()
    print("Full breakdown:")
    for cid, label, weight, passed in results:
        mark = "PASS" if passed else "FAIL"
        print(f"  [{mark}] {label} ({weight} pts)")


if __name__ == "__main__":
    main()
