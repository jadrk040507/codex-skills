---
name: econ-ra
description: Use when coordinating a multi-phase economics research project, diagnosing
  an empirical problem, or resuming a research campaign.
---

# econ-ra

## Codex runtime contract

Invoke with `$econ-ra` followed by the task. Slash examples below are conversational aliases, not registered Codex commands. Existing user authorization takes precedence over extra confirmation steps in historical work packets.


Resolve `SKILL_DIR` from this SKILL.md location. Relative prompt, reference, asset, and script paths are relative to that directory; read them explicitly with the available file tool. Resolve sibling skills from the same installation root, with `$CODEX_HOME/skills` or `~/.codex/skills` as a fallback. `@path` below means read that file, not special tool syntax.

Use the current session model. Task/Agent role blocks below describe work packets, not literal API calls; use available Codex subagent tools with inherited model only when delegation is available and authorized. This runtime contract takes precedence over historical packet tool schemas and orchestrator-only role restrictions. Otherwise execute phases sequentially and disclose that self-review lacks an independent critic. Ask only for inputs missing from the current request; use the available question tool or chat. Never invoke an unavailable named tool. Existing authorization governs requested edits.

Run scripts from the user's project, never from installed skill code. Keep generated state in the project's `.research-work/` or the documented override directory. Do not change installed prompts or preferences during research; record proposed improvements in project notes and update the maintained source in a separate skill-maintenance task. Preserve user facts, citations, mathematical qualifications, and explicit project instructions.

For PDF/Obsidian work, maintain a checked `knowledge/07 System/sources.json` mapping of source IDs, PDF paths, and existing note paths. Do not guess associations. Register `~/.local/bin/pdf-annotation-sync --root /absolute/project/path`, then verify its user service is active and enabled. Keep the independent runtime under `~/.local/share/pdf-annotation-sync/` and registrations under `~/.config/pdf-annotation-sync/projects.json`. Preserve manual text outside hash-owned annotation blocks and report conflicts. Annotations are unreviewed evidence. Services resume after downtime while local files are accessible; they cannot run while the computer is off or asleep.


Coordinate economics research from a supplied brief through implementation and checks. Use existing project instructions, estimand, data access, and author preferences. Do not impose preferences bundled from another researcher.

## Start or resume

Set `SKILL_DIR` to this installed directory. From the research project run:

```bash
bash "$SKILL_DIR/scripts/bootstrap.sh"
```

State is in `.research-work/econ-ra/current`; `ECON_RA_WORKDIR` overrides the work root. Read existing state before starting another run. `scripts/status.sh` updates phase status; `scripts/dispatcher.py` returns tasks whose dependencies are complete; `scripts/task_ops.sh` manages task outcomes. Invoke Python scripts with Python and shell scripts with Bash.

## Phases

1. **Interview:** read `prompts/interview_generate.md` for methodological prompts, inspect the project, and ask only unresolved questions about estimands, identification, samples, constraints, and verification. Save the agreed specification and codebase summary in `current/`. If the brief is sufficient, proceed without repeating questions.
2. **Plan:** read `references/phases/planning.md` and `prompts/planning_verification_generate.md`. Create `tasks.json` with task IDs, dependencies, deliverables, status, and evidence needed for completion. Save verification criteria to `checks.md`. Existing approval to implement a supplied plan is sufficient to execute its stated scope.
3. **Execute:** read `references/phases/execution.md` and `prompts/execution.md`. Run the dispatcher and complete ready tasks. Use native subagents for independent tasks only when authorized and available, inheriting the current model; otherwise work sequentially. Mark blocked or flagged outcomes honestly, preserve statistical definitions, and verify outputs rather than interpreting script success as scientific validation.
4. **Wrap up:** read `prompts/wrapup.md`; compare delivered files and results with `checks.md`, report limitations and remaining choices, then archive only this workflow's state with `scripts/archive.sh`. Do not update installed skill preferences from a research run.

## Other modes

- `$econ-ra diagnose <problem>`: read `references/phases/diagnostic.md`; use `scripts/diagnostic_loop.sh` and the diagnostic prompts for bounded hypothesis generation, testing, and evidence review.
- `$econ-ra check`: read `prompts/consistency_check.prompt`, compare manuscript numbers and claims with the actual outputs, and save a consistency report.
- `$econ-ra campaign start <objective>`: run `bash "$SKILL_DIR/scripts/campaign.sh" init '<objective>'`. Use `status`, `log`, `job-add`, `job-update`, `job-list`, and `end` for durable campaign state. Campaign records are in the project's `.research-work/econ-ra/campaign`, regardless of `ECON_RA_WORKDIR`; they survive local restarts but do not themselves run background work. HPC commands apply only when the user has configured and authorized that host.
- `$econ-ra continue`: bootstrap and resume from recorded evidence. Do not redo completed tasks.

Read task-specific prompt packets only as needed. Their illustrative model or question schemas do not override the Codex runtime contract. Runtime state is ignored by default; copy an agreed scientific plan or decision record into a tracked project document when it should travel with the project.
