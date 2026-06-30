# /ugc asset-tags

Use when assets are already ingested (see `/ugc asset-ingest`) and the user wants them tagged for performance analysis.

Inputs:
- asset list or `assets.csv`
- transcripts or descriptions, if available

For each asset, tag:
- hook
- product moment
- objection addressed
- CTA
- format (e.g. talking head + screen recording)

Output:
- updated assets.csv with tag columns filled in, joinable with performance.csv on asset_id

See skills/ugc-ops/ASSET_OPS.md.
