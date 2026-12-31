# Vault access

Every vault skill obeys this document.

Resolve the file name separately for the vault root, each area and each area template.
Use `AGENTS.md` first. Only if it is absent, use `CLAUDE.md` in the same folder.
If a read fails for another reason, stop and report the error.
In all skill steps, `AGENTS.md` means the file you found. Update that file in place.
If both exist, use only `AGENTS.md`. If neither exists in an existing area or
at the vault root, stop before writing and report the missing file.

The vault root `AGENTS.md` defines the glossary, the schema and the write rules.
If this document and the vault `AGENTS.md` disagree, obey the vault `AGENTS.md`.

This file is copied into every skill from `skills/_shared/access.md` in the repository. Edit it there.

## 1. Choose the access mode

Use one mode for the whole session. Do not mix two vault roots.

1. Prefer the vault MCP connector. Match tool names even if the client adds a
   plugin prefix. Use available reads even if writes are disabled. If sign-in
   fails, ask the user to reconnect. Do not switch to a different copy.
2. Use filesystem mode only with access to the user's real local vault.
   A chat sandbox, a plugin folder and the repository template are not vaults.
3. If neither route works, explain what is unavailable. Offer an **unsaved
   draft** in chat when useful. Do not claim to have searched or saved notes.

## 2. Find the vault

### MCP mode

1. Call `list_vaults`. If unavailable, use only a known vault name supplied
   by the user. If no vault is accessible, stop.
2. If it lists one vault, use it.
3. If it lists more than one vault, ask the user which one. Ask once per session.
4. Paths are relative to the vault root.
5. Read with `read_note`, `search_notes` and `list_notes`. Write with `write_note` and `append_note`.
6. Before you overwrite a note, read it with `read_note`.

### Filesystem mode

1. The vault root is the one line in `~/.config/vault/root`.
2. If that file is missing, ask the user for the path. Offer to write the file.
3. Write a new note with a quoted heredoc: `cat > file <<'EOF'`.

### Confirm the schema

Read the vault root `AGENTS.md` once per session.
If it does not contain the line `Schema version: 3`, stop. Tell the user that this vault does not follow the schema these skills expect.

## 3. Find the area

Resolve the area in this order:

1. The user named the area.
2. The conversation makes the area obvious.
3. The marker names the area. The marker is the note `_state/current-area.md` in both modes.
4. None of the above: list `topics/` and `projects/`. Ask the user. Offer to set the marker.

Before you write to an area, read its `AGENTS.md`.

## 4. Get the date and the time

All dates and times are UTC. `<today>` in a skill means the UTC date.

- MCP mode: call `vault_now`. Use its `date` for fields and file names. Use its `log_time` for log lines.
- Filesystem mode: run `date -u +%Y-%m-%d` for the date. Run `date -u '+%Y-%m-%d %H:%M'` for a log line.

Do not guess a date. Do not use the date from the conversation. Do not use a local time zone.

## 5. Write

Before any change, check that you can complete all required operations,
including the UTC lookup, link checks and log append. In MCP mode this means
`vault_now`, `append_note` and the tools for the specific change. Structural
lint also writes a report. If a required tool is missing, skip the change
and offer an unsaved draft. If a write fails, report what succeeded and what
remains unconfirmed. Read back the target before retrying to avoid duplicates.

Follow section "Write rules for skills" of the vault `AGENTS.md`. In short:

1. Create or append by default. Rewrite only the notes that the vault `AGENTS.md` lists.
2. After every write, append one line to `log.md` at the vault root.
3. Do not delete a note.
4. Do not create a link to a note that does not exist. If a note is missing, leave the field empty. Tell the user which note is missing.

In MCP mode, a folder appears with its first note. Do not create empty folders.
If `list_notes` returns nothing for a folder, the folder has no notes yet.

## 6. Find valid link targets

Before you fill `source`, `relates`, `based_on`, `blocks`, `answered_by` or `drew_on`:

1. List the relevant folders of the area. Filesystem: `ls`. MCP: `list_notes` with `subpath`.
2. If `topics` or `projects` point to another area, list the `concepts/` folder of that area too.
3. Use only the notes that you listed.

## 7. Confirm before you write

- finding, decision, record: show the full note and the path. Wait for approval. Then write.
- concept rewrite: show the change. Wait for approval. Then write.
- task, question, source, status change: write directly if the user asked for it and the content is clear. Otherwise show the note first.
