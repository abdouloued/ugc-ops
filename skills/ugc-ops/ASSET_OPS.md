# Asset Ops

Expands asset handling, which sits between deliverables tracking ([CREATOR_OPS.md](CREATOR_OPS.md)) and performance review ([PERFORMANCE_OPS.md](PERFORMANCE_OPS.md)).

## When to use

The user has raw UGC files, transcripts, clips, or creator deliverables that need to be organized, named consistently, or tagged for later analysis.

## Steps

1. **Ingest.** List files under `workspace/assets/raw/` (or a folder the user points to).
2. **Propose names.** Format: `<campaign>_<creator>_<angle>_<hooktype>_<version>.<ext>`. Never rename in place — write proposals to `workspace/assets/asset-rename-plan.csv` and let the user apply them. The CLI version is [scripts/normalize_assets.py](../../scripts/normalize_assets.py).
3. **Tag.** For each asset, capture:
   - hook (e.g. "exam stress")
   - product moment (e.g. "lecture upload")
   - objection addressed (e.g. "accuracy")
   - CTA (e.g. "free trial")
   - format (e.g. "talking head + screen recording")
4. **Cross-reference rights.** Confirm each tagged asset has a corresponding row in `rights.csv` before it's marked usable for paid spend — see [RIGHTS_OPS.md](RIGHTS_OPS.md).

## Output

- `workspace/assets/asset-rename-plan.csv` (proposal, not applied)
- `assets.csv` tag table for the campaign, joinable with `performance.csv` on `asset_id`

See [commands/asset-ingest.md](../../commands/asset-ingest.md) and [commands/asset-tags.md](../../commands/asset-tags.md). Never delete original files — see [SAFETY_RULES.md](SAFETY_RULES.md).
