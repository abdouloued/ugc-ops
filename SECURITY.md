# Security

This repo is an "agent skill" — `skills/ugc-ops/SKILL.md` and `commands/*.md` are operational text that AI assistants read and act on directly. That makes them a real surface for mistakes, and in adversarial settings, for prompt injection.

## Hard constraints

These are enforced as written instructions throughout `skills/ugc-ops/` and `commands/`, not as code-level guardrails — they rely on the assistant honoring them:

- Never auto-contact creators.
- Never auto-send outreach.
- Never claim legal certainty about usage rights.
- Never scrape private creator data.
- Never scrape paid UGC databases.
- Never delete original assets.
- Never overwrite files without creating a generated draft first.
- Always label contracts and rights summaries as non-legal summaries.
- Always ask the user to verify payment terms, usage rights, and deliverables.

See [skills/ugc-ops/SAFETY_RULES.md](skills/ugc-ops/SAFETY_RULES.md) for the canonical copy.

## Reporting a vulnerability

If you find a way for this skill's instructions or scripts to be manipulated into taking an unsafe action (auto-sending a message, deleting files, exfiltrating data), please open an issue describing the scenario. Avoid filing issues with real creator PII or contract text.

## Scripts

All scripts in `scripts/` are stdlib-only Python, read-only with respect to source files (campaigns, raw assets), and only ever write new output files.
