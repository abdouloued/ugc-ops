# Agents Guide

This repo is built to work with any AI coding assistant, not just Claude Code.

## Source of truth

- [skills/ugc-ops/SKILL.md](skills/ugc-ops/SKILL.md) — when to use this skill and the default workflow.
- [commands/](commands/) — one file per `/ugc <command>`, each documenting inputs and output files.
- [skills/ugc-ops/SAFETY_RULES.md](skills/ugc-ops/SAFETY_RULES.md) — hard constraints (no auto-send, no auto-delete, no legal claims). Treat these as non-negotiable regardless of which assistant is running.

If your assistant supports a skills/plugins mechanism (e.g. Claude Code's `.claude/skills/`), point it at `skills/ugc-ops/`. Otherwise, load `skills/ugc-ops/SKILL.md` and the relevant `commands/*.md` file into context directly when the user's request matches.

## File conventions

- Campaign state lives in `workspace/campaigns/<campaign-name>/` — see [skills/ugc-ops/SKILL.md](skills/ugc-ops/SKILL.md#file-layout-this-skill-expects) for the exact layout.
- Schemas for every CSV/JSON file are in [data/schemas/](data/schemas/); worked examples are in [data/examples/](data/examples/) and [examples/](examples/).
- Scripts in [scripts/](scripts/) are stdlib-only Python and can be invoked directly (`python3 scripts/<name>.py ...`) by any assistant with shell access, independent of which agent framework is running them.

## Boundaries

Never auto-send creator outreach, never auto-rename/delete asset files, never assert legal certainty about usage rights. Always propose changes as new files and let the user apply them.
