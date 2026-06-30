# workspace/creators/

`creator-pipeline.csv` is the cross-campaign creator CRM — every creator you've sourced, contacted, or worked with, regardless of which campaign they're currently attached to.

Per-campaign creator lists (e.g. `workspace/campaigns/<campaign>/creators.csv`) are a filtered view of confirmed creators for that specific campaign.

Schema: [data/schemas/creator.schema.json](../../data/schemas/creator.schema.json). Score with `python scripts/creator_score.py workspace/creators/creator-pipeline.csv`.
