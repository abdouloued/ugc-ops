# Creator Ops

Expands the creator-pipeline steps of [SKILL.md](SKILL.md)'s default workflow.

## When to use

The user provides creator names, bios, niches, or links and wants them scored, tracked, or contacted; or a campaign needs a creator pipeline as part of [CAMPAIGN_OPS.md](CAMPAIGN_OPS.md).

## Scoring

Score each creator against [data/rubrics/creator-fit-rubric.json](../../data/rubrics/creator-fit-rubric.json):

- audience fit
- niche fit
- content authenticity
- product demo ability
- hook strength
- editing style
- brand safety
- expected cost fit
- past performance if provided

The CLI version is [scripts/creator_score.py](../../scripts/creator_score.py), which scores `workspace/creators/creator-pipeline.csv` (schema: [data/schemas/creator.schema.json](../../data/schemas/creator.schema.json)).

## Output

- Creator-fit table (one row per creator, score + rationale).
- Risks (brand safety, availability, cost).
- Outreach priority order.
- Recommended ask (rate, deliverables, usage rights) per creator.

## Outreach

Use [templates/outreach/](../../templates/outreach/) for first-message, follow-ups, rate negotiation, and gifted/paid collab templates. **Always draft outreach for the user to review and send manually** — see [SAFETY_RULES.md](SAFETY_RULES.md): never auto-contact creators.

See [commands/creator-score.md](../../commands/creator-score.md), [commands/creator-outreach.md](../../commands/creator-outreach.md), and [commands/creator-followup.md](../../commands/creator-followup.md).
