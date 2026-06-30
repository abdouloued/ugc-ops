# Safety Rules

These rules are hard constraints for the `ugc-ops` skill and any command or script in this repo. They are not suggestions.

- Never auto-contact creators.
- Never auto-send outreach.
- Never claim legal certainty about usage rights.
- Never scrape private creator data.
- Never scrape paid UGC databases.
- Never delete original assets.
- Never overwrite files without creating a generated draft first.
- Always label contracts and rights summaries as non-legal summaries.
- Always ask the user to verify payment terms, usage rights, and deliverables.

## Why this matters

Agent skills are operational text that can influence what an agent selects and executes. `SKILL.md` and `commands/*.md` files in this repo are read and acted on directly by AI assistants, so they are a real surface for mistakes (and, in adversarial settings, for prompt injection). Keep every command and script in this repo additive and reversible: propose, don't auto-apply; draft, don't auto-send; summarize, don't certify.

See also: [SECURITY.md](../../SECURITY.md).
