# Usage

## Starting a new campaign

Ask your assistant: `/ugc campaign` — or just describe the campaign in plain language ("plan a UGC campaign for our app launch targeting college students"). The skill walks through [skills/ugc-ops/CAMPAIGN_OPS.md](../skills/ugc-ops/CAMPAIGN_OPS.md) and creates `workspace/campaigns/<campaign-name>/` with a campaign plan, brief, creator pipeline, deliverables/rights/performance trackers, and a next-tests placeholder.

See [examples/campaign-demo/](../examples/campaign-demo/) and [workspace/campaigns/sample-campaign/](../workspace/campaigns/sample-campaign/) for what this looks like populated.

## Auditing a brief

Paste a brief and ask for it to be reviewed, or run:

```bash
python3 scripts/brief_lint.py path/to/brief.md
```

See the before/after demo in [examples/before-after-brief/](../examples/before-after-brief/) — a vague brief scores 0/100, the rewritten version scores 100/100.

## Scoring creators

```bash
python3 scripts/creator_score.py workspace/creators/creator-pipeline.csv
```

Writes `creator-pipeline.scored.csv` alongside the input, ranked by fit. For nuanced judgment (hook quality, brand safety) ask your assistant to review individual creators directly — the script only scores what's derivable from the sheet.

## Organizing assets

```bash
python3 scripts/normalize_assets.py --campaign <campaign-slug>
```

Proposes renames into `workspace/assets/asset-rename-plan.csv` — review and apply manually, originals are never touched.

## Reviewing performance

```bash
python3 scripts/generate_campaign_report.py workspace/campaigns/<campaign>/performance.csv
python3 scripts/generate_next_tests.py workspace/campaigns/<campaign>/performance.csv
```

Full command list: [command-reference.md](command-reference.md).
