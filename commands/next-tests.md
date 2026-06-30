# /ugc next-tests

Use when the user wants the next batch of creative tests recommended, separate from a full performance write-up (see `/ugc performance-review` for that).

Inputs:
- performance.csv (or a summary of which hooks/angles won and lost)

Output:
- a ranked list of the next 5-10 creative tests, each with:
  - hypothesis
  - what's being tested (hook, angle, format, CTA)
  - what stays constant
  - what to measure

CLI equivalent: `python scripts/generate_next_tests.py <performance.csv>`. See skills/ugc-ops/PERFORMANCE_OPS.md.
