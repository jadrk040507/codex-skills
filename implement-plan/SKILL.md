---
name: implement-plan
description: Use when executing a supplied implementation plan or discovering a saved
  plan in CODEX_PLANS_DIR.
---

## Codex runtime contract

Invoke with `$implement-plan` followed by the task. Slash examples below are conversational aliases, not registered Codex commands. Existing user authorization takes precedence over extra confirmation steps in historical work packets.


Resolve `SKILL_DIR` from this SKILL.md location. Relative prompt, reference, asset, and script paths are relative to that directory; read them explicitly with the available file tool. Resolve sibling skills from the same installation root, with `$CODEX_HOME/skills` or `~/.codex/skills` as a fallback. `@path` below means read that file, not special tool syntax.

Use the current session model. Task/Agent role blocks below describe work packets, not literal API calls; use available Codex subagent tools with inherited model only when delegation is available and authorized. This runtime contract takes precedence over historical packet tool schemas and orchestrator-only role restrictions. Otherwise execute phases sequentially and disclose that self-review lacks an independent critic. Ask only for inputs missing from the current request; use the available question tool or chat. Never invoke an unavailable named tool. Existing authorization governs requested edits.

Run scripts from the user's project, never from installed skill code. Keep generated state in the project's `.research-work/` or the documented override directory. Do not change installed prompts or preferences during research; record proposed improvements in project notes and update the maintained source in a separate skill-maintenance task. Preserve user facts, citations, mathematical qualifications, and explicit project instructions.


# Implement Plan

Execute a Codex plan document in Codex. Plans live in
`~/.local/state/codex-skills/plans/*.md` as an optional convention; Codex does not automatically save plans there.

## Invocation

```
/implement-plan                          # latest plan
/implement-plan @~/.local/state/codex-skills/plans/foo.md  # specific plan
implement the latest Codex plan
execute plan
```

## Workflow

```
Resolve plan → Read structure → Scope gate → Execute → Verify → Report
```

### Step 1 — Resolve plan path

1. If the user passed a path or `@file`, use it.
2. Otherwise run:

```bash
bash ~/.agents/skills/implement-plan/scripts/latest_plan.sh
```

3. If the script returns nothing, stop and tell the user no plans exist in
   `~/.local/state/codex-skills/plans/`.
4. Echo the resolved path and plan title (first `#` heading) before proceeding.

Override the plans directory with `CODEX_PLANS_DIR` if needed.

### Step 2 — Read and extract structure

Read the full plan and bucket content heuristically:

| Section pattern | Treatment |
|-----------------|-----------|
| `## Context` | Background only — do not implement |
| `## Scope` + `Tier A/B/C` | Actionable work items |
| `### A1`, `### B6`, numbered `## Changes` | Individual todos |
| `## Out of scope` / `preserve` | Hard constraints — never violate |
| `## Critical files` | Read before editing |
| `## Verification` | Mandatory final checklist |

### Step 3 — Scope gate (tiered plans)

Before any code changes:

1. List detected tiers and classify each as **required**, **core**, or
   **optional** based on plan wording (`optional`, `if risk-averse`,
   `separate commit`, `if Tier B is in scope`).
2. Use the available question tool (or ask conversationally) when optional tiers exist.
   Defaults:
   - **Implement**: all non-optional tiers and items not explicitly marked optional
   - **Ask about**: tiers/items labeled optional, conditional branches, or
     items marked "separate commit"
3. Record chosen scope in a short in-chat checklist. Do not edit the source
   plan file.

### Step 4 — Build and execute task list

1. Create todos from scoped items (one per `A1`/`B6`/numbered change).
2. Read every file listed under **Critical files** before the first edit.
3. Implement items **in plan order** — dependencies are often implicit.
4. Respect **Out of scope** constraints throughout.
5. Minimize diff scope; match existing code style.
6. Do **not** commit unless the user asks.
7. When the plan touches a Makefile pipeline, prefer `make` targets over
   direct `Rscript`/`julia` invocations.
8. Execute — do not re-plan. If a step is ambiguous, pick the smallest
   reasonable interpretation and note it in the completion report.

**Execution discipline** (from taskmaster): do not narrate remaining work —
open files, write code, run commands. Progress is not completion; every
scoped item and verification step must finish before reporting done.

### Step 5 — Verification (mandatory)

1. Run **every** command in the plan's `## Verification` section.
2. If no verification section exists, run a minimal smoke check relevant to
   the plan (e.g. `make -n <target>` for Makefile plans).
3. A failing step blocks "done" — fix it or report the blocker with evidence.

### Step 6 — Completion report

End with:

1. Plan path and title
2. Scope implemented (tiers/items)
3. Items skipped and why
4. Files changed
5. Verification results (pass/fail per step)
6. Assumptions or deviations from the plan

## Example

```
User: /implement-plan

Agent:
  → latest_plan.sh → ~/.local/state/codex-skills/plans/can-you-audit-the-polished-stream.md
  → "Makefile Audit & Simplification Plan"
  → Ask: Tier A only / A+B (core) / A+B+C (full)?
  → User: A+B
  → Todos: A1–A5, B6–B8 (skip B9, B-stamps unless asked)
  → Edit code/Makefile; update CLAUDE.md if help text changes
  → Run verification: make -n model, make help, grep MODEL_GOF, etc.
  → Report
```

## Out of scope for this skill

- Plan authoring (Codex plan mode handles that)
- Persistent state / resume (v1 — add `continue` later if needed)
- Subagent orchestration (plans are fully specified; single agent is enough)
