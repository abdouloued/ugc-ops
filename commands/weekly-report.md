# /ugc weekly-report

Use when the user wants a standing weekly summary of an active campaign, combining creator status, deliverables, and performance.

Inputs:
- workspace/campaigns/<campaign-name>/{creators,deliverables,rights,performance}.csv

Output:
- workspace/campaigns/<campaign-name>/weekly-report.md, based on templates/reports/weekly-ugc-report.md, with:
  - summary
  - top creators
  - top hooks
  - top angles
  - worst performers
  - rights risks
  - next tests

CLI equivalent: `python scripts/generate_campaign_report.py <performance.csv>`. See skills/ugc-ops/PERFORMANCE_OPS.md.
