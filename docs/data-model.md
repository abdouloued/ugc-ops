# Data Model

All campaign data is plain CSV/JSON, schemas defined in `data/schemas/`:

| File | Schema | Notes |
|---|---|---|
| `campaign.md` / `campaign.example.json` | [campaign.schema.json](../data/schemas/campaign.schema.json) | One per campaign |
| `creators.csv` | [creator.schema.json](../data/schemas/creator.schema.json) | Per-campaign confirmed creators; `workspace/creators/creator-pipeline.csv` is the cross-campaign version |
| `deliverables.csv` | [deliverable.schema.json](../data/schemas/deliverable.schema.json) | One row per deliverable per creator |
| `rights.csv` | [rights.schema.json](../data/schemas/rights.schema.json) | One row per asset, joinable on `asset_id` |
| `performance.csv` | [performance.schema.json](../data/schemas/performance.schema.json) | One row per asset, joinable on `asset_id` |
| `assets.csv` | (no formal schema yet — see [docs/roadmap.md](roadmap.md)) | Tag table: hook, product moment, objection, CTA, format, file path |

Scoring rubrics (weights/criteria, not data) live in `data/rubrics/`:

- [brief-score-rubric.json](../data/rubrics/brief-score-rubric.json) — used by `scripts/brief_lint.py`
- [creator-fit-rubric.json](../data/rubrics/creator-fit-rubric.json) — reference for `/ugc creator-score`; `scripts/creator_score.py` implements a CSV-only subset
- [asset-quality-rubric.json](../data/rubrics/asset-quality-rubric.json) — reference for `/ugc asset-tags`
- [performance-analysis-rubric.json](../data/rubrics/performance-analysis-rubric.json) — used by `scripts/generate_campaign_report.py` and `scripts/generate_next_tests.py` to classify winners/losers

`asset_id` is the join key across `assets.csv`, `rights.csv`, and `performance.csv` — keep it consistent when filling these in by hand.

Validate any CSV against its schema with:

```bash
python3 scripts/validate_csv.py
```
