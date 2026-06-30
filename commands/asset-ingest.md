# /ugc asset-ingest

Use when the user has raw UGC files, transcripts, clips, or creator deliverables.

Create:
- clean file names
- metadata rows
- tags
- hook labels
- product moment labels
- objection labels
- CTA labels
- rights status

Never delete original files.
Generated renamed files should be proposed first.

CLI equivalent: `python scripts/normalize_assets.py` (writes a rename proposal, does not rename in place). See skills/ugc-ops/ASSET_OPS.md.
