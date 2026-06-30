# Installation

## Claude Code

Copy the skill into your project (or globally) so it's auto-loaded:

```bash
mkdir -p .claude/skills
cp -r skills/ugc-ops .claude/skills/ugc-ops
```

Or clone this repo directly into a project and reference `skills/ugc-ops/SKILL.md` from your own `.claude/skills/` via a symlink.

## Other AI coding assistants (Codex, Cursor, Gemini CLI)

These tools read [AGENTS.md](../AGENTS.md) at the repo root. Point it (or your assistant's equivalent config) at `skills/ugc-ops/SKILL.md` and `commands/*.md` as the source of truth — see AGENTS.md for the exact pointer.

## Scripts

All scripts in `scripts/` are stdlib-only Python (3.8+), no installation required:

```bash
python3 scripts/brief_lint.py <brief.md>
```

No `requirements.txt`, no virtualenv needed.
