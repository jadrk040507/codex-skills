---
name: revisions
description: Response-driven manuscript alignment. Reads the user's response document
  as source of truth, extracts claims, audits the manuscript, and fixes gaps via a
  fixer-critic loop. Only activate when user explicitly invokes '/revisions'. Do NOT
  activate for general questions about papers or referee reports.
---

# revisions

## Codex runtime contract

Invoke with `$revisions` followed by the task. Slash examples below are conversational aliases, not registered Codex commands. Existing user authorization takes precedence over extra confirmation steps in historical work packets.


Resolve `SKILL_DIR` from this SKILL.md location. Relative prompt, reference, asset, and script paths are relative to that directory; read them explicitly with the available file tool. Resolve sibling skills from the same installation root, with `$CODEX_HOME/skills` or `~/.codex/skills` as a fallback. `@path` below means read that file, not special tool syntax.

Use the current session model. Task/Agent role blocks below describe work packets, not literal API calls; use available Codex subagent tools with inherited model only when delegation is available and authorized. This runtime contract takes precedence over historical packet tool schemas and orchestrator-only role restrictions. Otherwise execute phases sequentially and disclose that self-review lacks an independent critic. Ask only for inputs missing from the current request; use the available question tool or chat. Never invoke an unavailable named tool. Existing authorization governs requested edits.

Run scripts from the user's project, never from installed skill code. Keep generated state in the project's `.research-work/` or the documented override directory. Do not change installed prompts or preferences during research; record proposed improvements in project notes and update the maintained source in a separate skill-maintenance task. Preserve user facts, citations, mathematical qualifications, and explicit project instructions.


Audit referee responses against reports, manuscript text, tables, and the author's actual changes. Preserve claim strength and never mark a response as verified merely because it is written confidently.

## Start or resume

Resolve `SKILL_DIR` to this installed directory, then run from the manuscript project:

```bash
bash "$SKILL_DIR/scripts/bootstrap.sh"
```

The work directory is `<git-root>/.research-work/revisions/current` (or `<cwd>` without Git). `REVISIONS_PROJECT_DIR` explicitly selects another project root. Pass that variable on the same command invocation; scripts remain in `SKILL_DIR`, never in the manuscript project.

Collect missing response-document, manuscript, referee-report, editor-letter, and table paths into `current/config.json`. Read only requested material. Existing supplied paths and instructions count as answers.

## Follow the detected phase

| Phase | Packet to read | Deliverable |
|---|---|---|
| extract | `prompts/extract_claims.prompt` | `claims.json` with source locations |
| profile | `prompts/profile_referees.prompt` | referee concern profiles grounded in reports |
| strategy | `prompts/strategy_memo.prompt` | `strategy_memo.md`, retaining unresolved choices |
| audit | `prompts/audit_claims.prompt` | `audit.json` with evidence and unsupported claims |
| fix | `prompts/fixer.prompt`, then `prompts/critic.prompt` | requested edits, changelog, remaining issues |
| review | current changelog and todos | applied changes, evidence, decisions still pending |

Use `scripts/status.sh` to advance phases only after deliverables exist. For a requested fix loop, initialize and inspect `scripts/fix_loop.sh`; use separate authorized reviewers when available. A sequential self-review must be disclosed. Stop on the configured cap or stagnation and report unresolved issues.

For targeted requests, read `references/modes/` only for the relevant mode: strategy, response grading, thematic fixes, or table synchronization. `prompts/table_sync.prompt` describes the table comparison task. Use `templates/response_document.tex` only when the user requests a new response document. Examples illustrate structure and never supply findings for the user's paper.

Shared rules are in `../writing-standards/`; copyedit's surface rules are in `../copyedit/references/writing_quality_standards.md`. Prefer the current author's voice over source-author examples. Compile affected LaTeX when available, inspect missing citations, and report checks that could not run.
