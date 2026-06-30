# /ugc rights-check

Use when the user wants to confirm what an asset can be used for, summarize a contract, or check for expiring usage rights.

Inputs:
- asset_id or creator_handle
- rights.csv for the campaign
- raw contract text (optional, for summarization)

Output:
- usage rights checklist result (organic, paid, whitelisting, platforms, term)
- a plain-language contract summary if contract text was provided, clearly labeled "not legal advice"
- a list of assets with term_end approaching

This command never asserts legal certainty. See skills/ugc-ops/RIGHTS_OPS.md and skills/ugc-ops/SAFETY_RULES.md.
