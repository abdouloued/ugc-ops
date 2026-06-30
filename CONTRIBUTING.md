# Contributing

Issues and PRs welcome.

## Adding a command or template

1. Add the `.md` file under `commands/` or `templates/` following the format of existing files in that directory (short "use when" line, inputs, outputs).
2. If it's a new module, add a reference doc under `skills/ugc-ops/` and link it from `skills/ugc-ops/SKILL.md`.
3. Update `docs/command-reference.md` if you added a command.

## Adding or changing a schema

Keep `data/schemas/*.schema.json` in sync with the example CSVs in `data/examples/` and the populated examples in `workspace/campaigns/sample-campaign/` and `examples/campaign-demo/` — `python3 scripts/validate_csv.py` checks this.

## Scripts

Keep `scripts/*.py` stdlib-only (no new dependencies) unless there's a strong reason — this repo intentionally has zero install step. Scripts must never modify or delete source files in place; always write new output files (see `skills/ugc-ops/SAFETY_RULES.md`).

## Before opening a PR

```bash
python3 scripts/validate_csv.py
python3 scripts/brief_lint.py examples/before-after-brief/improved-brief.md
```
