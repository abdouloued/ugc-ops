# Rights Ops

**Not legal advice.** This module helps the user track and summarize usage-rights terms they already have — it does not generate, interpret, or guarantee the legal validity of any agreement.

## When to use

The user wants to track which assets can be used where, for how long, or wants a plain-language summary of a contract they paste in.

## Steps

1. **Checklist.** Walk through [templates/rights/usage-rights-checklist.md](../../templates/rights/usage-rights-checklist.md) for each creator agreement: organic use, paid use, whitelisting/Spark Ads, platforms, term length, exclusivity.
2. **Tracker.** Record terms in `rights.csv` (schema: [data/schemas/rights.schema.json](../../data/schemas/rights.schema.json)) — one row per asset, joinable with `assets.csv` and `performance.csv` on `asset_id`.
3. **Summary.** If the user pastes contract text, produce a plain-language, clearly-labeled-as-non-legal summary using [templates/rights/content-license-summary.md](../../templates/rights/content-license-summary.md). Flag ambiguous terms instead of guessing.
4. **Renewals.** Flag assets with `term_end` approaching using [templates/rights/renewal-reminder.md](../../templates/rights/renewal-reminder.md).
5. **Risk notes.** Use [templates/rights/rights-risk-notes.md](../../templates/rights/rights-risk-notes.md) to flag any asset being used outside its recorded terms (e.g. paid spend on an organic-only asset).

## Output

- `rights.csv` for the campaign
- Plain-language contract summaries, always labeled "not legal advice"
- A renewal/expiration list

See [commands/rights-check.md](../../commands/rights-check.md). Always tell the user to verify usage rights with the actual signed agreement — see [SAFETY_RULES.md](SAFETY_RULES.md).
