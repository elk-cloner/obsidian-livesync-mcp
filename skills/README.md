# Vault skills

This folder has thirteen shared skills. They read and write a knowledge vault
that follows the schema in
[`../vault/template/AGENTS.md`](../vault/template/AGENTS.md).

Install the workflows as a native plugin. Connect your own vault separately.
The plugin contains no server address, credentials or notes.

## Skills

| Skill | Writes to | Purpose |
|---|---|---|
| `vault-init-area` | new area | Create a topic or a project |
| `vault-where` | nothing | Find the type and the area of a piece of information |
| `vault-capture-finding` | findings/ | Create one finding |
| `vault-capture-decision` | decisions/ | Create one decision; supersede an old decision |
| `vault-capture-record` | records/ | Create one dated event in a project |
| `vault-capture-question` | questions/ | Open, answer or drop a question |
| `vault-update-concept` | concepts/ | Rewrite one concept |
| `vault-task` | tasks/ | Create, update, complete and list tasks |
| `vault-ingest` | sources/ | Create one source note |
| `vault-brief` | outputs/ (optional) | Answer from the vault; file the answer if you ask |
| `vault-lint` | lint-report.md | Run structural lint; propose semantic fixes |
| `vault-session` | many | Review a session; write the approved items |
| `vault-learning-path` | learning-path.md | Keep the ordered tutorial of a topic |

## Which skill

| You say | Skill |
|---|---|
| Something is true | `vault-capture-finding` |
| I chose something | `vault-capture-decision` |
| Something happened in a project | `vault-capture-record` |
| I do not know something | `vault-capture-question` |
| My understanding changed | `vault-update-concept` |
| I must do something | `vault-task` |
| I started to read or use something | `vault-ingest` |
| What do I know about X | `vault-brief` |
| Is the vault healthy | `vault-lint` |
| Wrap up | `vault-session` |
| Where does this go | `vault-where` |

## Access to the vault

Each skill first reads `references/access.md`. Then it reads the root
`AGENTS.md` of the vault. In each folder, the skills use `CLAUDE.md` if
`AGENTS.md` is absent. The skill uses one of two access modes:

| Mode | When | Vault | Dates |
|---|---|---|---|
| **MCP mode** | The vault connector is available. This is the mode on claude.ai. | The skill calls `list_vaults`. If there is one vault, it uses that vault. If not, it asks which vault. | From `vault_now` |
| **Filesystem mode** | The client has access to a real local vault. | The root of the vault is the one line in `~/.config/vault/root`. | From `date -u` |

In both modes, the note `_state/current-area.md` holds the current area. Thus
all devices agree on the current area. All dates and times are UTC.

With read-only access, the assistant can still read notes. Without vault access,
it can offer an unsaved draft. A chat sandbox is not your Obsidian folder.

## Install the plugins

Choose **one** installation per client. Disable duplicate standalone skills or
account plugins before testing. Use the [release assets](https://github.com/elk-cloner/obsidian-livesync-mcp/releases/latest)
or build them locally with `python3 skills/tools/build.py package` from the repo root.
The Git instructions assume the selected branch or tag contains the plugin changes.

### ChatGPT Desktop and Codex

In Plugins → Add → Add plugin marketplace, enter `elk-cloner/obsidian-livesync-mcp`,
ref `main`, no sparse paths. Install **vault**. For a local test, use the checkout
root instead. Alternatively, in Codex CLI:

```bash
codex plugin marketplace add elk-cloner/obsidian-livesync-mcp
codex plugin add vault@obsidian-livesync-mcp
codex plugin list
```

In MCP settings add a Streamable HTTP server at `https://mcp.<domain>/mcp`.
Authenticate with the allowed Google account. Desktop, CLI and IDE share
[MCP settings](https://developers.openai.com/codex/mcp/) on the same Codex host.
Check the skills and tools in each client, including any remote IDE host.

For a Git source, run `codex plugin marketplace upgrade obsidian-livesync-mcp`,
check the version and start a fresh chat. For a local directory, run the
plugin add command again after a version change and restart the app.
Do not assume background updates. See [marketplace documentation](https://developers.openai.com/plugins/build/plugins).

### ChatGPT web and mobile

1. On web, open Plugins and select **Add ZIP file** or **Upload plugin archive**, if available.
   Choose `obsidian-openai.zip`. For an update, use **Upload new version**.
   [Workspace GitHub imports](https://help.openai.com/en/articles/20001504-importing-and-syncing-plugin-marketplaces-from-github)
   can sync daily; a desktop Git install is separate.
2. On web, select **Add custom MCP server**. Use Server URL
   `https://mcp.<domain>/mcp`, OAuth and automatic discovery. Sign in with
   the allowed Google account. Enable both the skills and the vault tools.
3. Check iOS and Android separately. [Plugin skills](https://learn.chatgpt.com/docs/build-skills)
   can be available on mobile. [Custom MCP setup](https://help.openai.com/en/articles/12584461)
   is web-only. If the tools are absent, use web to save the draft.

### Claude web, Desktop, Cowork and mobile

In Claude on the web, add a custom connector under Customize → Connectors.
Use the same MCP URL and Google account. In Plugins, upload
`obsidian-claude.zip` where supported. Replace the upload for a new release.

Check [account plugin availability](https://support.claude.com/en/articles/13837440-use-plugins-in-claude)
in Desktop and Cowork. On iOS and Android check the remote connector and
skills separately. If the plugin is unavailable, use the individual skill
uploads below. Do not remove a working installation until you have a backup.

### Claude Code

1. Run these commands in a terminal:

   ```bash
   claude plugin marketplace add elk-cloner/obsidian-livesync-mcp
   claude plugin install vault@obsidian-livesync-mcp
   ```

   **Result:** The skills show as `vault:vault-brief`, `vault:vault-task`
   and so on.
2. For MCP mode, add the connector (`https://mcp.<domain>/mcp`) in claude.ai.
   Claude Code uses the connectors of claude.ai.
3. For filesystem mode, set up a local folder. Read
   [`../vault/README.md`](../vault/README.md).

To update an installed plugin, run these commands:

```bash
claude plugin marketplace update obsidian-livesync-mcp
claude plugin update vault@obsidian-livesync-mcp
```

To try the skills of a checkout with no installation, run this command:

```bash
claude --plugin-dir ./skills
```

Alternatively, enable automatic updates for this marketplace in Claude Code.
Reload plugins or start a new session after an update.

### Individual Claude skill uploads (fallback)

Several new skills use the names of old skills. Thus you must remove the old
skills before you upload the new skills.

1. In **Settings → Capabilities → Skills**, remove the old `vault-*` skills.
2. Download the zips from the latest release:
   <https://github.com/elk-cloner/obsidian-livesync-mcp/releases/latest>.
   - The link to one zip is
     `https://github.com/elk-cloner/obsidian-livesync-mcp/releases/latest/download/<skill>.zip`.
   - **If it fails:** Build the zips from a checkout. Run
     `python3 skills/tools/build.py package`. This command writes one zip for
     each skill into `dist/`.
3. In **Settings → Capabilities → Skills**, upload only the `vault-*.zip` files.
4. Make sure that the same account has the vault connector, and that the
   connector is enabled.

If the skills change, upload the changed zips again.

## Verify and roll back

1. In a fresh chat, check for the 13 skills above. Ask: “Use vault-where
   to classify a decision to use SQLite in my test project. Do not write.”
   Verify that it reads the intended vault's schema and proposes a decision.
2. In a disposable vault, ask to capture a finding. Review the path and
   text before approval. Confirm the UTC date, note and log entry from
   another client and Obsidian. With writes disabled, expect a draft only.
3. For rollback, select the previous `skills-vX.Y.Z` Git ref and reinstall
   or restore the corresponding archive. If a client requires a higher
   version, release the last good contents with a new version. Check in
   a new chat. Rolling back skills does not undo note changes.

Local checks: Codex CLI 0.180.0 discovered all 13 installed skills and
refreshed and rolled back a Git fixture. Claude Code 2.1.325 installed the
plugin. Two in-memory MCP clients tested write and read-back with mock
identity. Desktop apps, IDE, web, Cowork, iOS, Android, live OAuth and
device sync still require client checks. These are not end-to-end results.

## Edit the skills

- The shared rules are in one file:
  [`_shared/access.md`](_shared/access.md). Each skill has a copy in
  `references/`, because a claude.ai zip cannot read files outside its own
  folder. After you edit `_shared/`, run this command:

  ```bash
  python3 skills/tools/build.py sync
  ```

- `python3 skills/tools/build.py check` fails in these conditions:
  - A copy in `references/` is different from `_shared/`.
  - A `SKILL.md` breaks the claude.ai limits. The name must be lowercase with
    hyphens, at most 64 characters, the same as the folder, and start with
    `vault-`. The description must be at most 1,024 characters.
- `vault-lint/scripts/lint.py` is the only lint implementation. The MCP server
  puts it into its image for the `lint_vault` tool. Thus a change here goes to
  the server at the next `docker compose build mcp`.
- The vault `AGENTS.md` has priority over each skill. Change the schema there
  first.

## Release (maintainers)

A GitHub workflow (`.github/workflows/skills-release.yml`) publishes the
skills. To release a new version:

1. In `skills/.claude-plugin/plugin.json`, increase `version`.
2. Run `python3 skills/tools/build.py sync` and commit the generated
   `.codex-plugin/plugin.json` and shared references with the change.
   The Git plugin reads skills at its root. Upload archives put them
   under `skills/`. If you add resources, update the package allowlist
   and tests. Run `python3 skills/tools/build.py package` and
   `python3 skills/tools/test_packages.py` (requires PyYAML).
3. Tag the commit and push the tag:

   ```bash
   git tag skills-vX.Y.Z && git push origin skills-vX.Y.Z
   ```

   **Result:** The workflow starts. It does these steps:
   - **SCRIPT:** It checks that the tag agrees with the version
     (`python3 skills/tools/build.py check --tag skills-vX.Y.Z`).
   - **SCRIPT:** It builds the zips.
   - **SCRIPT:** It creates a GitHub release for the tag, with the zips.

   **If it fails:** If a release for the tag exists, the workflow stops. It
   does not overwrite a release. Delete the release, or tag a new version.
