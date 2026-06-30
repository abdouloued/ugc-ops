# Local-First Workflow

UGC Ops deliberately avoids being a hosted platform. Everything lives in plain files in your own repo or project folder:

- **No database, no account.** Campaign state is markdown/CSV/JSON in `workspace/`.
- **No vendor lock-in.** You can read, diff, and version-control every campaign artifact with normal git.
- **No auto-actions.** Outreach, renames, and edits are always proposed as new files for you to review — see [skills/ugc-ops/SAFETY_RULES.md](../skills/ugc-ops/SAFETY_RULES.md).
- **Portable across assistants.** The same `skills/ugc-ops/SKILL.md` and `commands/*.md` work whether you're using Claude Code, Codex, Cursor, or Gemini CLI — see [AGENTS.md](../AGENTS.md).

This means your UGC campaign history is just... files. You can `grep` your old briefs, diff two versions of a creator pipeline, or `git blame` a rights tracker to see when a term changed.

The tradeoff: there's no built-in scheduling, payments, or creator-facing portal. UGC Ops is an operator's toolkit for the person running campaigns, not a marketplace.
