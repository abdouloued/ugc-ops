# Campaign Ops

Expands the campaign-planning step of [SKILL.md](SKILL.md)'s default workflow.

## When to use

The user wants to start a new UGC campaign, or asks to plan creator content around a product, launch, or offer.

## Steps

1. **Positioning.** One sentence: what is the product, and what single customer pain does this campaign address?
2. **Audience.** List 3-5 specific audience segments (not "everyone") — e.g. niches, platforms, life stage.
3. **Creative angles.** Generate 5-10 distinct angles (different problems/emotions, not different phrasing of the same angle).
4. **Brief.** Hand off to [BRIEF_OPS.md](BRIEF_OPS.md) using [templates/briefs/creator-brief.md](../../templates/briefs/creator-brief.md).
5. **Creator pipeline.** Hand off to [CREATOR_OPS.md](CREATOR_OPS.md).
6. **Deliverables tracker.** Initialize `workspace/campaigns/<campaign>/deliverables.csv` from [data/schemas/deliverable.schema.json](../../data/schemas/deliverable.schema.json).
7. **Rights tracker.** Hand off to [RIGHTS_OPS.md](RIGHTS_OPS.md).
8. **Performance template.** Initialize `workspace/campaigns/<campaign>/performance.csv` from [data/schemas/performance.schema.json](../../data/schemas/performance.schema.json).
9. **Next tests placeholder.** Create `next-tests.md` noting this will be filled in after the first performance review.

## Output

A populated `workspace/campaigns/<campaign-name>/` directory matching the layout in [SKILL.md](SKILL.md#file-layout-this-skill-expects). Driven by `/ugc campaign` — see [commands/campaign.md](../../commands/campaign.md).
