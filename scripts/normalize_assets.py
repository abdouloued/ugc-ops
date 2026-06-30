#!/usr/bin/env python3
"""Propose clean filenames for raw UGC assets. Never renames in place.

Naming format: <campaign>_<creator>_<angle>_<hooktype>_<version>.<ext>

Since creator/angle/hooktype aren't derivable from a raw filename alone, this script
proposes a numbered placeholder row per file for the user (or /ugc asset-ingest) to fill in,
rather than guessing.

Usage:
    python scripts/normalize_assets.py [--campaign <name>] [--raw-dir <path>]

Writes workspace/assets/asset-rename-plan.csv. Never renames or deletes the source files.
"""
import argparse
import csv
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_RAW_DIR = REPO_ROOT / "workspace" / "assets" / "raw"
OUTPUT_PATH = REPO_ROOT / "workspace" / "assets" / "asset-rename-plan.csv"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--campaign", default="<campaign>", help="Campaign slug to use in proposed names")
    parser.add_argument("--raw-dir", default=str(DEFAULT_RAW_DIR), help="Directory of raw asset files to scan")
    args = parser.parse_args()

    raw_dir = Path(args.raw_dir)
    files = sorted(p for p in raw_dir.iterdir() if p.is_file() and p.name != ".gitkeep") if raw_dir.exists() else []

    rows = []
    for i, path in enumerate(files, start=1):
        ext = path.suffix.lstrip(".")
        proposed = f"{args.campaign}_<creator>_<angle>_<hooktype>_v{i:02d}.{ext}"
        rows.append({
            "original_path": str(path.relative_to(REPO_ROOT)),
            "proposed_name": proposed,
            "status": "needs_review",
        })

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_PATH, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["original_path", "proposed_name", "status"])
        writer.writeheader()
        writer.writerows(rows)

    if not rows:
        print(f"No files found in {raw_dir}. Wrote empty plan to {OUTPUT_PATH}.")
    else:
        print(f"Proposed {len(rows)} rename(s) -> {OUTPUT_PATH}")
        print("Fill in <creator>/<angle>/<hooktype> placeholders, then apply renames manually.")


if __name__ == "__main__":
    main()
