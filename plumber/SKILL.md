---
name: plumber
description: Use when auditing research pipeline dependencies, tracing outputs to
  data and scripts, checking stale results, or building Makefile rules.
---

## Codex runtime contract

Invoke with `$plumber` followed by the task. Slash examples below are conversational aliases, not registered Codex commands. Existing user authorization takes precedence over extra confirmation steps in historical work packets.


Resolve `SKILL_DIR` from this SKILL.md location. Relative prompt, reference, asset, and script paths are relative to that directory; read them explicitly with the available file tool. Resolve sibling skills from the same installation root, with `$CODEX_HOME/skills` or `~/.codex/skills` as a fallback. `@path` below means read that file, not special tool syntax.

Use the current session model. Task/Agent role blocks below describe work packets, not literal API calls; use available Codex subagent tools with inherited model only when delegation is available and authorized. This runtime contract takes precedence over historical packet tool schemas and orchestrator-only role restrictions. Otherwise execute phases sequentially and disclose that self-review lacks an independent critic. Ask only for inputs missing from the current request; use the available question tool or chat. Never invoke an unavailable named tool. Existing authorization governs requested edits.

Run scripts from the user's project, never from installed skill code. Keep generated state in the project's `.research-work/` or the documented work directory. Plumber currently uses `<project>/current/dag.json` and `dag_meta.json` consistently; this is project cache, separate from installed code. Do not change installed prompts or preferences during research; record proposed improvements in project notes and update the maintained source in a separate skill-maintenance task. Preserve user facts, citations, mathematical qualifications, and explicit project instructions.


# Plumber — Data Pipeline Diagnostics

Scans economics project directories to build a dependency DAG from code I/O,
then provides staleness checks, dependency tracing, Makefile auditing, and
duplicate detection across `server_copy*` directories.

## Key Paths

```
SKILL_DIR  = actual installed plumber directory
DAG_CACHE  = {project_root}/current/dag.json
DAG_META   = {project_root}/current/dag_meta.json
```

Before running any of the bash blocks below, export `SKILL_DIR`:
```bash
export SKILL_DIR="/absolute/path/to/installed/plumber"
```

## Invocation

```
/plumber audit [dir]     — Full pipeline scan: staleness, orphans, missing Makefile targets
/plumber trace <file>    — Trace backwards from output to raw data
/plumber status [dir]    — Quick staleness check (no subagent, just mtime comparison)
/plumber makefile [dir]  — Generate/update Makefile from discovered DAG
/plumber dry [dirs...]   — Find duplicate data builds across directories
/plumber reset           — Clear cached DAG
```

---

## Command Dispatch

Parse the user's invocation to extract `COMMAND` and `ARGS`.

### Step 0 — Ensure DAG exists (for commands that need it)

Commands `audit`, `trace`, `status`, `makefile` require a DAG. If `current/dag.json`
does not exist or is older than 1 hour, rebuild it:

1. Run bootstrap to detect project:
   ```bash
   bash $SKILL_DIR/scripts/bootstrap.sh [dir]
   ```
2. Scan all code files for I/O:
   ```bash
   python3 $SKILL_DIR/scripts/scan_notebook.py <project_root>
   python3 $SKILL_DIR/scripts/scan_script.py <project_root>
   ```
3. Build the DAG:
   ```bash
   python3 $SKILL_DIR/scripts/build_dag.py <project_root>
   ```

### `reset` Command
Delete `current/dag.json` and `current/dag_meta.json`. Confirm to user.

### `status` Command (no subagent)
Run directly:
```bash
bash $SKILL_DIR/scripts/staleness.sh [dir]
```
Display the staleness report to the user.

### `dry` Command (no subagent)
Run directly:
```bash
python3 $SKILL_DIR/scripts/find_duplicates.py [dirs...]
```
Display the duplicate report to the user.

### `trace` Command (subagent)
Spawn a **session-default subagent** with `@prompts/trace.md`, passing:
- `DAG_FILE`: path to `current/dag.json`
- `TARGET_FILE`: the file argument from the user
- `PROJECT_ROOT`: detected project root

### `audit` Command (subagent)
First run `status` to generate staleness report, then spawn a **session-default subagent**
with `@prompts/audit.md`, passing:
- `DAG_FILE`: path to `current/dag.json`
- `STALENESS_REPORT`: output from staleness.sh
- `PROJECT_ROOT`: detected project root
- `MAKEFILE_PATH`: path to project Makefile (if exists)

### `makefile` Command (subagent)
Spawn a **session-default subagent** with `@prompts/makefile_gen.md`, passing:
- `DAG_FILE`: path to `current/dag.json`
- `PROJECT_ROOT`: detected project root
- `MAKEFILE_PATH`: path to existing Makefile (if exists)

---

## DAG Schema (dag.json)

```json
{
  "project_root": "/path/to/project",
  "project_type": "notebook|julia|R|python|mixed",
  "settings_files": ["code/settings.R"],
  "nodes": [
    {"id": "code/ncua_build.ipynb", "type": "script", "language": "R"},
    {"id": "data/intermediate_data/panel.csv", "type": "data", "subtype": "intermediate"}
  ],
  "edges": [
    {"from": "code/ncua_build.ipynb", "to": "data/intermediate_data/panel.csv", "relation": "produces"},
    {"from": "data/raw_data/input.csv", "to": "code/ncua_build.ipynb", "relation": "consumed_by"}
  ],
  "makefile_targets": {
    "data/intermediate_data/panel.csv": {"recipe": "ncua_build.ipynb", "declared": true}
  },
  "warnings": [],
  "unresolved": [],
  "scan_timestamp": "2026-03-23T..."
}
```
