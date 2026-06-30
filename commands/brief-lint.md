# /ugc brief-lint

Use when the user provides a UGC brief or asks whether a brief is good.

Score the brief from 0-100 across:
- single customer pain
- creator clarity
- product proof
- hook quality
- visual direction
- creator freedom
- CTA clarity
- compliance risks
- deliverables clarity
- performance testability

Output:
- score
- top problems
- rewritten brief
- better hooks
- do-not-say list
- missing information

CLI equivalent: `python scripts/brief_lint.py <path-to-brief.md>`. See skills/ugc-ops/BRIEF_OPS.md and data/rubrics/brief-score-rubric.json for the scoring rubric, and examples/before-after-brief/ for a worked example.
