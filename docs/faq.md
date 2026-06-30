# FAQ

**Does this send messages to creators for me?**
No. Every outreach template is a draft for you to review and send manually. See [skills/ugc-ops/SAFETY_RULES.md](../skills/ugc-ops/SAFETY_RULES.md).

**Is the rights-tracking legal advice?**
No. `rights.csv` and the rights templates are a tracking aid for terms you already have in a signed agreement — always verify against that agreement. See [skills/ugc-ops/RIGHTS_OPS.md](../skills/ugc-ops/RIGHTS_OPS.md).

**Does `normalize_assets.py` rename my files?**
No. It only writes a proposed rename plan to `workspace/assets/asset-rename-plan.csv`. You apply renames yourself.

**Do I need an API key or account?**
No. This is local-first — see [docs/local-first-workflow.md](local-first-workflow.md). The scripts in `scripts/` are stdlib-only Python.

**Can I use this outside Claude Code?**
Yes — see [AGENTS.md](../AGENTS.md) and [docs/installation.md](installation.md). The skill and commands are plain markdown, not Claude-Code-specific.

**What's not built yet?**
See [docs/roadmap.md](roadmap.md) for the planned creator-CRM, asset-quality, and JSON-schema expansions beyond the current MVP-plus scope.
