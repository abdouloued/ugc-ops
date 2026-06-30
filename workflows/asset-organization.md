# Workflow: Asset Organization

1. Drop approved raw files into `workspace/assets/raw/`.
2. Run `/ugc asset-ingest` to propose clean filenames (never renames in place — see skills/ugc-ops/ASSET_OPS.md).
3. Run `/ugc asset-tags` to tag each asset with hook, product moment, objection, CTA, and format.
4. Confirm each asset has a corresponding row in `rights.csv` before it's used for paid spend (skills/ugc-ops/RIGHTS_OPS.md).
5. Once assets go live, proceed to [performance-loop.md](performance-loop.md).
