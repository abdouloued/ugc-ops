#!/usr/bin/env python3
"""Validate CSV files in data/examples/ and workspace/ against data/schemas/*.schema.json.

For each CSV found, picks the schema whose required columns overlap most with the CSV's
header, then checks every schema column is present (extra columns, e.g. a computed
fit_score, are allowed).

Usage:
    python scripts/validate_csv.py
"""
import csv
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMAS_DIR = REPO_ROOT / "data" / "schemas"
SEARCH_DIRS = [REPO_ROOT / "data" / "examples", REPO_ROOT / "workspace"]


def load_schemas():
    schemas = {}
    for path in SCHEMAS_DIR.glob("*.schema.json"):
        with open(path) as f:
            data = json.load(f)
        # Schema files are flat dicts of column -> type description; ignore non-dict (e.g. rubric-style) files.
        if isinstance(data, dict) and all(isinstance(v, (str, list)) for v in data.values()):
            schemas[path.stem.replace(".schema", "")] = set(data.keys())
    return schemas


MIN_OVERLAP_RATIO = 0.7


def best_match(header: set, schemas: dict):
    """Pick the schema with the most overlapping columns, but only if most of this
    file's own columns are explained by that schema — otherwise this file likely has
    no formal schema yet (e.g. assets.csv, asset-rename-plan.csv) and should be skipped
    rather than scored against an unrelated schema."""
    best_name, best_overlap = None, 0
    for name, columns in schemas.items():
        overlap = len(header & columns)
        if overlap > best_overlap:
            best_name, best_overlap = name, overlap
    if best_name is None or not header or (best_overlap / len(header)) < MIN_OVERLAP_RATIO:
        return None
    return best_name


def validate_csv(path: Path, schemas: dict):
    with open(path, newline="") as f:
        reader = csv.DictReader(f)
        header = set(reader.fieldnames or [])

    if not header:
        return f"SKIP {path}: empty or unreadable header"

    schema_name = best_match(header, schemas)
    if schema_name is None:
        return f"SKIP {path}: no matching schema"

    missing = schemas[schema_name] - header
    if missing:
        return f"FAIL {path} (schema: {schema_name}): missing columns {sorted(missing)}"
    return f"PASS {path} (schema: {schema_name})"


def main():
    schemas = load_schemas()
    results = []
    for search_dir in SEARCH_DIRS:
        if not search_dir.exists():
            continue
        for path in sorted(search_dir.rglob("*.csv")):
            results.append(validate_csv(path, schemas))

    for r in results:
        print(r)

    failures = [r for r in results if r.startswith("FAIL")]
    if failures:
        print(f"\n{len(failures)} validation failure(s).")
        sys.exit(1)
    print(f"\nAll {len([r for r in results if r.startswith('PASS')])} CSV file(s) valid.")


if __name__ == "__main__":
    main()
