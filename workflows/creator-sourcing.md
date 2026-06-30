# Workflow: Creator Sourcing

1. Add candidate creators to `workspace/creators/creator-pipeline.csv` (schema: data/schemas/creator.schema.json).
2. Run `/ugc creator-score` to rank by fit (skills/ugc-ops/CREATOR_OPS.md).
3. Draft outreach with `/ugc creator-outreach` for the top-ranked creators — review and send manually (see skills/ugc-ops/SAFETY_RULES.md).
4. Track replies by updating `status` in creator-pipeline.csv; use `/ugc creator-followup` for non-responders after 4-7 days.
5. Once confirmed, move the creator's row into the campaign's `creators.csv` and proceed to [brief-review.md](brief-review.md).
