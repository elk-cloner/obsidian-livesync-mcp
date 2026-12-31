# Obsidian knowledge vault: self-hosted sync, schema and native plugins

Use ChatGPT, Codex and Claude with the same self-hosted Obsidian vault.
The **plugin** supplies 13 workflows. The **MCP connection** lets the
assistant read and write your notes. Set up both.

- **Already using Claude with this server?** Start below. Keep your existing
  vault, Google OAuth client and Claude connection. No server rebuild is needed.
- **New server?** Follow the [quick start](docs/quickstart.md) from step 1.
- **Local vault only?** Follow the [filesystem setup](vault/README.md).

## Add ChatGPT to an existing vault

### 1. Install the skills

**Testing an unreleased checkout?** Use the local folder or build the ZIP
from this checkout. GitHub's `main` branch and latest release might still
contain the previous version.

**Desktop:** Open **Plugins → Add → Add plugin marketplace**.
Choose one source:

| Field | Local checkout | Published GitHub version |
|---|---|---|
| Source | Absolute path printed by `pwd` at the repository root | `elk-cloner/obsidian-livesync-mcp` |
| Git ref | Leave blank | `main` or a published release tag |
| Sparse paths | Leave blank | Leave blank |

Select **Add marketplace**, then install **vault**. Use the repository root,
not the `skills/` folder. For the CLI or IDE, see [Codex setup](skills/README.md#chatgpt-desktop-and-codex).

**Web:** Download `obsidian-openai.zip` from the
[release assets](https://github.com/elk-cloner/obsidian-livesync-mcp/releases/latest)
or run these commands at the repository root with Python 3:

```bash
python3 skills/tools/build.py package
ls dist/obsidian-openai.zip
```

In [ChatGPT Plugins](https://chatgpt.com/plugins), choose **Add ZIP file**
or **Upload plugin archive**, where available. Select `dist/obsidian-openai.zip`
without extracting it. Skip this if the same skills are already available.
If uploads are disabled, check [plugin permissions](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

### 2. Connect the vault

On ChatGPT web, open **Plugins → Add → Add custom MCP server**.
For Desktop or Codex with local MCP settings, use
[Streamable HTTP](skills/README.md#chatgpt-desktop-and-codex) with the same URL.

| Field | Value |
|---|---|
| Name | Obsidian Vaults |
| Connection | Server URL |
| Server URL | Copy the exact URL from Claude, e.g. `https://mcp.example.com/mcp` |
| Authentication | OAuth |
| Advanced OAuth settings | Leave on automatic discovery |

Use the MCP URL, **not** the CouchDB address. Review the warning, select
**Create as a plugin** and sign in with the Google account allowed by the
server. Do not enter the server's Google client secret. Review the discovered
tools, including `list_vaults`, `read_note`, `vault_now` and `write_note`.

### 3. Check access before writing

Start a new chat with the skills and vault tools enabled. Try:

> List my Obsidian vaults. If there is more than one, ask me which to use.
> Read the root AGENTS.md (or CLAUDE.md if absent) and report its schema version. Do not write anything.

Expect your vault name and **schema version 3**. Existing vaults can keep
`CLAUDE.md`. The skills prefer `AGENTS.md` in each folder. Then test the workflow:

> Use vault-where to classify “We chose SQLite for the prototype.”
> Tell me the note type and why. Do not save it.

Expect a **decision**. If tools work but the skill is missing, check the
plugin source and version. If the skill loads but cannot list vaults, check
the MCP URL and Google sign-in. See the [MCP runbook](backend/docs/runbook.md).

On **iOS and Android**, check access again. A visible skill does not prove
the client can reach your vault. If tools are missing, keep the draft unsaved
and use a connected client to save it.

### Updates and other clients

For Git installs, refresh the marketplace and check the installed version.
For uploads, replace the archive. Start a new chat after updating.
See [installation, updates and rollback](skills/README.md#install-the-plugins)
for each client. For Claude, use `obsidian-claude.zip` **or** the individual
`vault-*.zip` skills, not both.

## Repository overview

<img src="docs/blueprints/01-system.svg" alt="Sheet 1, system overview: devices sync encrypted notes through Caddy to CouchDB. The bridge copies them to the mirror. The MCP server gives Claude access to the mirror. Timers make the history, the backup and the staleness check." width="100%">

| Part | What it is | Start here |
|---|---|---|
| [`backend/`](backend) | Self-hosted sync for Obsidian (CouchDB + LiveSync), a plain-file mirror on the server, git history, Drive backup and an MCP server for vault access | [`backend/README.md`](backend/README.md) |
| [`vault/`](vault) | The vault schema: folder layout, note types, frontmatter, templates, dashboards, and worked examples | [`vault/README.md`](vault/README.md) |
| [`skills/`](skills) | Shared skills for ChatGPT, Codex and Claude to capture, synthesize and lint notes | [`skills/README.md`](skills/README.md) |

## How the parts fit

- The **backend** moves files between your devices, the mirror on the server,
  and connected assistants.
- `seed-vault.sh` copies the **schema** from `vault/template` into each vault.
  The schema is the root `AGENTS.md`, the templates in `_templates` and the
  dashboards in `_bases`. Every note follows it.
- The **skills** tell the assistant how to work inside the schema. A skill decides
  the note type of a piece of information and where it goes.
- A skill also tells the assistant what to confirm before it writes.
- The MCP server adds two tools for the skills: `vault_now` for UTC timestamps
  and `lint_vault` for structural checks.

The skills also work on a local folder without the backend. Read
[`vault/README.md`](vault/README.md).

## New server setup order

The main path is the [quick start](docs/quickstart.md). It uses two scripts
in `backend/scripts/`:

- `bootstrap.sh` sets up the backend on a new server, with no vault. It asks
  only for the values that `.env` does not have. You can run it again.
- `doctor.sh` checks a running install. It changes nothing.

The order of the setup is:

1. **Backend:** from `backend/`, run `sudo ./scripts/bootstrap.sh`. For the manual reference,
   read [`backend/docs/setup.md`](backend/docs/setup.md).
2. **A vault:** run `add-vault.sh`. It offers to put the schema in with
   `seed-vault.sh`. Read [`backend/docs/vaults.md`](backend/docs/vaults.md).
3. **Devices:** read [`backend/docs/onboarding.md`](backend/docs/onboarding.md).
   Then set the two Obsidian settings for each device in
   [`vault/README.md`](vault/README.md).
4. **Skills:** choose your client in [`skills/README.md`](skills/README.md).

## Tests

```bash
python backend/mcp/test_vaults.py        # MCP path sandbox
python backend/mcp/test_lint.py          # lint on the template and examples (needs PyYAML)
python3 skills/tools/build.py check      # skills valid and self-contained
python3 skills/tools/build.py package    # build the two plugins and 13 skill ZIPs
python3 skills/tools/test_packages.py    # verify the archives (needs PyYAML)
```

This repository holds configuration, the schema and code only. **Vault content
does not go into this repository.**
