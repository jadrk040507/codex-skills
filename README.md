# Codex research and writing skills

Maintained source: [jadrk040507/codex-skills](https://github.com/jadrk040507/codex-skills).

The Codex catalog contains 14 skills. Source-author examples remain reference material; they do not replace your own voice, project rules, or statistical conventions. Integrations that have not been ported live in `legacy/` and are excluded from installation.

## Install and update

Requires Python 3.10+ and Bash. Installation itself uses only the Python standard library and makes no network calls.

```bash
bash install.sh                         # all compatible skills, user-wide
bash install.sh copyedit                # one skill and its dependencies
bash install.sh write-loop revisions    # selected skills and dependencies
bash install.sh --dry-run
bash install.sh --dest /tmp/skill-demo copyedit
```

The default destination is `~/.agents/skills`, so the skills apply across your local Codex projects. Set `--dest "$CODEX_HOME/skills"` for a custom Codex home, or `--dest /project/.agents/skills` for an intentional project-specific installation. Do not install duplicate copies into both user locations. Codex supports user and project scopes; see [official skill discovery documentation](https://learn.chatgpt.com/docs/build-skills).

Repeat the same command to update. The installer records per-file hashes in `.codex-skills-install.json` at the destination. It preflights the entire selection, refuses unknown/unavailable skills, unmanaged directories, symlinks, and locally modified managed skills, and stages changes before publication. It never deletes unrelated installed skills or overwrites global instructions. If a conflict is reported, inspect it and preserve your edits before deciding how to migrate that one directory.

Optional user-wide workflow adoption after validation:

```bash
python3 scripts/adopt.py --dry-run
python3 scripts/adopt.py
```

This calls the protected installer, appends a bounded preference block to your Codex `AGENTS.md`, and disables only the old Superpowers automatic router and plan executor. It preserves all other configuration and makes private backups under the XDG state directory. See [workflow inventory](docs/workflow-inventory.md). Refresh the session after configuration changes.

Use `$copyedit`, `$econ-ra`, or another skill name in Codex. Slash examples inside imported packets are conversational aliases. Read prompts and invoke scripts relative to the actual installed `SKILL_DIR`; sibling skill references resolve relative to its parent. Native tool schemas always take precedence over packet examples. Models are inherited from the current session.

## Validation

```bash
python3 -m pip install -r requirements-dev.txt  # in your chosen environment
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Validation checks metadata, links, Bash syntax and Python syntax. Tests cover full/selective/repeated/conflicting installations and disposable research fixtures. PDF fixtures require Poppler, ReportLab, and optionally pdfplumber/PyMuPDF for richer extraction. No installer or script automatically installs dependencies. No live paid API, manuscript edits, or account checks are part of local validation.

Runtime artifacts belong in the working project's `.research-work/`, `notes/` for copyedit deliverables, or documented overrides, never installed code. `PARSEPDF_WORK_DIR`, `ECON_RA_WORKDIR`, `WRITE_LOOP_WORK_DIR`, `PROVE_LOOP_WORK_DIR`, `REVISIONS_PROJECT_DIR`, `SLIDES_WORK_DIR`, and `BEAMER_WORK_DIR` select explicit project work locations. Saved plans use `CODEX_PLANS_DIR` or `$XDG_STATE_HOME/codex-skills/plans` (default `~/.local/state/codex-skills/plans`); Codex does not create that directory automatically.

Pangram is optional and requires your own API key in `PANGRAM_API_KEY`, `PANGRAM_API_KEY_FILE`, or `~/.config/pangram/api-key`. Its scripts send text to a third party only for requested checks. Labels are uncertain and do not prove authorship.

PDF/Obsidian workflows preserve the persistent annotation service preference and require checked PDF-to-note mappings. Installing these skills does not change existing annotation services, registrations, or unrelated research projects.

Start the [one-skill-at-a-time walkthrough](docs/walkthrough.md) with `econ-ra`. See [migration verification](docs/verification.md) for actual checks and remaining limitations.
