# Brief Ops

Expands the brief-writing and brief-scoring steps of [SKILL.md](SKILL.md)'s default workflow.

## When to use

The user provides a UGC brief and asks if it's good, asks for one to be written, or a campaign needs a brief generated as part of [CAMPAIGN_OPS.md](CAMPAIGN_OPS.md).

## Scoring

Score against [data/rubrics/brief-score-rubric.json](../../data/rubrics/brief-score-rubric.json) (10 weighted criteria, 0-100 total). The CLI version of this check is [scripts/brief_lint.py](../../scripts/brief_lint.py); the skill should reproduce the same checks when scoring inline so the two stay consistent:

- has target audience
- has one clear customer pain
- has deliverables
- has CTA
- has platform
- has do-not-say section
- has product proof
- has approval/revision rules
- has usage rights section
- has examples of hooks

## Output format

1. **Score** out of 100, with the rubric breakdown.
2. **Top problems** — the lowest-scoring criteria, in plain language.
3. **Rewritten brief** — using [templates/briefs/creator-brief.md](../../templates/briefs/creator-brief.md) as the structure.
4. **Better hooks** — 3-5 example hooks tied to the single customer pain.
5. **Do-not-say list** — compliance/brand-safety phrases to avoid.
6. **Missing information** — anything the user needs to supply before the brief can be finalized.

See [commands/brief.md](../../commands/brief.md) and [commands/brief-lint.md](../../commands/brief-lint.md). For a worked example, see [examples/before-after-brief/](../../examples/before-after-brief/).
