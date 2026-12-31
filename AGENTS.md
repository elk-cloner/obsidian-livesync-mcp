# Working on obsidian-livesync-mcp

- This repository contains the MCP backend, vault templates and client skills.
  Keep live vault content, credentials and host configuration out of Git.
- Use `vault/template/AGENTS.md` for the vault schema. Apply its writing rules
  to templates and skills. Keep examples consistent with the templates.
- Read `AGENTS.md` first in each vault folder. Support `CLAUDE.md` when the
  preferred file is absent. Test mixed vaults as well as fresh installs.
- Edit shared skill rules in `skills/_shared/access.md` and plugin metadata in
  `skills/.claude-plugin/plugin.json`. Run `python3 skills/tools/build.py sync`
  to refresh the copies and the Codex manifest.
- Run `python3 skills/tools/build.py check`, then `python3 skills/tools/build.py package`
  and both `python3 skills/tools/test_packages.py` and `python3 skills/tools/test_vault.py` (require PyYAML).
- Regenerate blueprint SVGs with `python3 docs/tools/blueprints/blueprints.py`.
  Test scripts against temporary vaults. Seeding a connected vault syncs to devices.
