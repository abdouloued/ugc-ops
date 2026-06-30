# UGC Ops

Turn Claude Code, Codex, Gemini CLI, Cursor, or any AI assistant into a UGC campaign operator.

UGC Ops helps startups plan creator campaigns, write better briefs, manage creator pipelines, track deliverables, organize usage rights, review scripts, generate content variations, and turn performance data into the next batch of creative tests.

Stop managing UGC in spreadsheets, DMs, and random Google Drive folders.

![UGC Ops brief linter demo](assets/demo.gif)

## Quick demo: brief linting

A vague brief:

> Hey! We want creators to make a video about our app. Please talk about: how it transcribes lectures, the flashcard feature, the search feature, the offline mode, the pricing plans, how easy it is to use... ([full brief](examples/before-after-brief/bad-brief.md))

```
$ python3 scripts/brief_lint.py examples/before-after-brief/bad-brief.md

Brief Score: 0/100

Missing / weak:
  - Single customer pain (15 pts)
  - Hook quality (example hooks present) (10 pts)
  - Compliance risks (do-not-say list) (10 pts)
  - Deliverables clarity (count/format/deadline) (10 pts)
  ...
```

Same product, rewritten around one customer pain, one product moment, three hooks, and a do-not-say list ([full brief](examples/before-after-brief/improved-brief.md)):

```
$ python3 scripts/brief_lint.py examples/before-after-brief/improved-brief.md

Brief Score: 100/100
All rubric criteria satisfied.
```

![Brief lint terminal output](assets/demo.png)

Full before/after: [examples/before-after-brief/](examples/before-after-brief/).

## What's in here

| | |
|---|---|
| [`/ugc campaign`](commands/campaign.md) | Plan a campaign: positioning, audience, creative angles, brief, creator pipeline, trackers |
| [`/ugc brief-lint`](commands/brief-lint.md) | Score and rewrite a creator brief |
| [`/ugc creator-score`](commands/creator-score.md) | Rank candidate creators by fit |
| [`/ugc asset-ingest`](commands/asset-ingest.md) | Propose clean names/tags for raw UGC files (never renames in place) |
| [`/ugc rights-check`](commands/rights-check.md) | Track usage rights per asset (not legal advice) |
| [`/ugc performance-review`](commands/performance-review.md) | Turn ad metrics into a weekly report and next creative tests |

Full list: [docs/command-reference.md](docs/command-reference.md).

## Install

```bash
mkdir -p .claude/skills
cp -r skills/ugc-ops .claude/skills/ugc-ops
```

For other assistants (Codex, Cursor, Gemini CLI), see [AGENTS.md](AGENTS.md). Full install instructions: [docs/installation.md](docs/installation.md).

## How it works

Everything is plain markdown/CSV/JSON in your own project — no database, no account, no vendor lock-in. Campaign state lives in `workspace/campaigns/<campaign-name>/`; see a populated example at [workspace/campaigns/sample-campaign/](workspace/campaigns/sample-campaign/). See [docs/local-first-workflow.md](docs/local-first-workflow.md).

Every command is additive: outreach is drafted, never sent; renames are proposed, never applied; rights summaries are labeled non-legal, never certified. See [skills/ugc-ops/SAFETY_RULES.md](skills/ugc-ops/SAFETY_RULES.md).

## Docs

- [docs/usage.md](docs/usage.md) — walkthrough of the full campaign lifecycle
- [docs/command-reference.md](docs/command-reference.md) — every command
- [docs/data-model.md](docs/data-model.md) — schemas and file layout
- [docs/faq.md](docs/faq.md)
- [docs/roadmap.md](docs/roadmap.md) — what's not built yet

## License

[MIT](LICENSE)
