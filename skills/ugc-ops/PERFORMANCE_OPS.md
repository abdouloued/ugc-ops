# Performance Ops

Expands the performance-analysis steps of [SKILL.md](SKILL.md)'s default workflow.

## When to use

The user provides campaign metrics (ad platform export, or a filled-in `performance.csv`) and wants to know what worked.

## Steps

1. **Classify.** Using [data/rubrics/performance-analysis-rubric.json](../../data/rubrics/performance-analysis-rubric.json), classify each row as winner / loser / middling based on CTR and CPA relative to the campaign median.
2. **Hook performance.** Group by `hook`, compare CTR/CPA.
3. **Angle performance.** Group by `angle`, compare CTR/CPA.
4. **Creator performance.** Group by `creator_handle` — try to separate creator effect from concept effect (e.g. does the same creator's other assets also under/over-perform?).
5. **Rights risk check.** Cross-reference winning assets against `rights.csv` — flag any winner whose paid usage rights are expiring soon, since that's the asset most worth renewing. See [RIGHTS_OPS.md](RIGHTS_OPS.md).
6. **Next tests.** Recommend the next batch of creative tests: which winning patterns to repeat, which losing patterns to drop, and 1-2 new hypotheses to try.

The CLI versions are [scripts/generate_campaign_report.py](../../scripts/generate_campaign_report.py) (full report) and [scripts/generate_next_tests.py](../../scripts/generate_next_tests.py) (next-tests only).

## Output

- `weekly-report.md` — summary, top creators, top hooks, top angles, worst performers, rights risks, next tests
- `next-tests.md` — the next batch of creative tests to brief and shoot

See [commands/performance-review.md](../../commands/performance-review.md), [commands/next-tests.md](../../commands/next-tests.md), and [commands/weekly-report.md](../../commands/weekly-report.md).
