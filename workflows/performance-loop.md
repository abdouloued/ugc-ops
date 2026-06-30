# Workflow: Performance Loop

1. Export ad platform metrics into `performance.csv` (schema: data/schemas/performance.schema.json).
2. Run `/ugc performance-review` (or `python scripts/generate_campaign_report.py performance.csv`) to generate `weekly-report.md`.
3. Run `/ugc next-tests` to generate the next batch of creative tests.
4. Feed winning hooks back into [templates/scripts/hook-bank.md](../templates/scripts/hook-bank.md).
5. Brief the next batch — return to [brief-review.md](brief-review.md) with the new hooks/angles.
6. At campaign close, fill out [templates/reports/campaign-retrospective.md](../templates/reports/campaign-retrospective.md).
