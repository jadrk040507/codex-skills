---
name: parsepdf
description: Use when extracting page-backed text, tables, figures, and structured
  reading material from a research PDF, especially a long paper.
---

## Codex runtime contract

Invoke with `$parsepdf` followed by the task. Slash examples below are conversational aliases, not registered Codex commands. Existing user authorization takes precedence over extra confirmation steps in historical work packets.


Resolve `SKILL_DIR` from this SKILL.md location. Relative prompt, reference, asset, and script paths are relative to that directory; read them explicitly with the available file tool. Resolve sibling skills from the same installation root, with `$CODEX_HOME/skills` or `~/.codex/skills` as a fallback. `@path` below means read that file, not special tool syntax.

Use the current session model. Task/Agent role blocks below describe work packets, not literal API calls; use available Codex subagent tools with inherited model only when delegation is available and authorized. This runtime contract takes precedence over historical packet tool schemas and orchestrator-only role restrictions. Otherwise execute phases sequentially and disclose that self-review lacks an independent critic. Ask only for inputs missing from the current request; use the available question tool or chat. Never invoke an unavailable named tool. Existing authorization governs requested edits.

Run scripts from the user's project, never from installed skill code. Keep generated state in the project's `.research-work/` or the documented override directory. Do not change installed prompts or preferences during research; record proposed improvements in project notes and update the maintained source in a separate skill-maintenance task. Preserve user facts, citations, mathematical qualifications, and explicit project instructions.

For PDF/Obsidian work, maintain a checked `knowledge/07 System/sources.json` mapping of source IDs, PDF paths, and existing note paths. Do not guess associations. Register `~/.local/bin/pdf-annotation-sync --root /absolute/project/path`, then verify its user service is active and enabled. Keep the independent runtime under `~/.local/share/pdf-annotation-sync/` and registrations under `~/.config/pdf-annotation-sync/projects.json`. Preserve manual text outside hash-owned annotation blocks and report conflicts. Annotations are unreviewed evidence. Services resume after downtime while local files are accessible; they cannot run while the computer is off or asleep.


# Research PDF extraction

Extract page-backed text, tables, figures and equations. Use native PDF tools for PDF authoring/forms and paper-to-obsidian for research-note organization.

## Commands

- `$parsepdf process paper.pdf`: full extraction, with a separately labeled findings summary unless `--no-summary`.
- `$parsepdf tables paper.pdf`: extract and verify only tables.
- `$parsepdf structure paper.pdf`: inventory headers and produce section/page structure.
- `$parsepdf cache status`: inspect retained extraction state.
- `$parsepdf cache clear <paper>`: remove only the requested cached extraction state.

## Dependencies and preprocessing

Check available dependencies with:

```bash
bash "$SKILL_DIR/scripts/check_env.sh"
```

Preprocessing needs Python, Bash and Poppler (`pdfinfo`, `pdftotext`, `pdfseparate`). pdfplumber provides optional table extraction; PyMuPDF supports richer PDF processing. Missing dependencies produce a report; scripts never install packages automatically.

From the user's project, run:

```bash
bash "$SKILL_DIR/scripts/process_paper.sh" "/absolute/path/paper.pdf"
```

Outputs are under `.research-work/parsepdf/cache/<PDF basename>/` and `.research-work/parsepdf/output/`. `PARSEPDF_WORK_DIR` overrides that work root. Read the emitted `config.json` to obtain the actual `cache_dir`, `output_dir`, source path and page count. Source PDFs and neighboring files are preserved. Use a distinct work root for different source PDFs sharing a basename; do not clear another source's cached work.

## Extraction and verification

Read `assets/tasks/orchestrate.md` and follow its config-based path contract. It routes only the relevant packets for segmentation, text, tables, figures, equations, QA and findings. Pass explicit paths to scripts and component reviewers. Do not infer content from empty text or unreadable images; use available OCR/visual inspection or report the limitation.

Before claiming complete output, run the deterministic gate with the actual paper cache and assembled Markdown paths:

```bash
bash "$SKILL_DIR/scripts/verify_coverage.sh" "$CACHE_DIR" "$ASSEMBLED_FILE"
```

Inspect source evidence in addition to the header/page gate. Report partial extraction honestly, preserve page locations and qualifications, and never turn an annotation or model interpretation into a reviewed scholarly claim.

## Supporting operations

Invoke the matching script through its interpreter, using SKILL_DIR:

- `scripts/batch_process.sh`: preprocessing a requested PDF directory.
- `scripts/cache.sh`: status or clear for the configured work root.
- `scripts/extract_tables.py`: `--input paper.pdf --output-dir /explicit/tables`, optionally `--pages 5-10`.
- `scripts/extract_bibliography.sh`: bibliography from an existing extraction cache.
- `scripts/extract_citations.sh`: citations from local LaTeX source with an explicit requested output path.

For PDF/Obsidian projects, finish the verified source mapping and annotation-service registration described above. Installation alone does not create a mapping or alter any registered project.
