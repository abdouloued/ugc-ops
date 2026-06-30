# Roadmap

This repo currently implements the full module set (campaign, brief, creator, asset, rights, performance ops) end-to-end with worked examples. A few things are intentionally left for later:

- **`asset.schema.json`** — `assets.csv` currently has an informal column set (see [docs/data-model.md](data-model.md)); a formal schema + `validate_csv.py` coverage is next.
- **Creator CRM beyond CSV** — `workspace/creators/creator-pipeline.csv` is a flat file; a richer cross-campaign view (history, repeat-creator performance trends) is future work.
- **Asset-quality scoring automation** — `data/rubrics/asset-quality-rubric.json` exists but there's no script yet that scores an asset file against it (requires watching video/audio, out of scope for stdlib Python).
- **Contract parsing** — `/ugc rights-check` summarizes pasted contract text via the assistant; a standalone script for structured contract parsing isn't built.
- **Hosted/multi-user version** — this repo is deliberately local-first (see [docs/local-first-workflow.md](local-first-workflow.md)); a hosted version with a creator-facing portal is out of scope for this repo.

## Suggested version sequence

```
v0.1: brief linter + rubric (shipped)
v0.2: creator pipeline + outreach templates (shipped)
v0.3: campaign scaffolding + workspace layout (shipped)
v0.4: asset ingestion + tagging (shipped, asset.schema.json pending)
v0.5: rights tracking (shipped, contract parsing pending)
v0.6: performance loop + next-tests generation (shipped)
v1.0: formal asset schema, creator CRM history, hosted option
```
