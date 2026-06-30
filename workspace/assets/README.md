# workspace/assets/

Local UGC asset storage, organized by stage:

- `raw/` — unedited footage as received from creators
- `edited/` — final edited cuts ready for posting/paid spend
- `transcripts/` — transcripts used for tagging and compliance review
- `thumbnails/` — extracted thumbnails for quick scanning

Original files are never renamed or deleted in place — `python scripts/normalize_assets.py` only proposes a rename plan to `asset-rename-plan.csv`. See [skills/ugc-ops/ASSET_OPS.md](../../skills/ugc-ops/ASSET_OPS.md).
