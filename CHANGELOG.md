# Changelog

All notable changes to this project are documented here. Format loosely follows [Keep a Changelog](https://keepachangelog.com/).

## [0.1.0] - 2026-06-30

### Added

- `skills/ugc-ops/` — SKILL.md plus module docs (campaign, brief, creator, asset, rights, performance ops) and safety rules.
- `commands/` — 12 command specs (`/ugc campaign`, `/ugc brief-lint`, `/ugc creator-score`, `/ugc performance-review`, etc.).
- `data/` — rubrics, JSON schemas, and worked example CSV/JSON for campaign, creator, deliverable, rights, and performance data.
- `templates/` — creator brief variants, outreach messages, script formats, reports, and rights documents.
- `workflows/` — end-to-end checklists tying commands and templates together by campaign stage.
- `scripts/` — stdlib-only Python: `brief_lint.py`, `creator_score.py`, `normalize_assets.py`, `validate_csv.py`, `generate_campaign_report.py`, `generate_next_tests.py`.
- `workspace/` and `examples/` — a populated sample campaign and before/after brief demo.
- `docs/` — installation, usage, command reference, data model, local-first workflow, FAQ, and roadmap.
