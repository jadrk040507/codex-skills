---
name: thermo-nuclear-code-quality-review
description: Run an extremely strict maintainability review for abstraction quality,
  giant files, and spaghetti-condition growth. Use for a thermo-nuclear code quality
  review, thermonuclear review, deep code quality audit, or especially harsh maintainability
  review.
---

## Codex runtime contract

Invoke with `$thermo-nuclear-code-quality-review` followed by the task. Slash examples below are conversational aliases, not registered Codex commands. Existing user authorization takes precedence over extra confirmation steps in historical work packets.


Resolve `SKILL_DIR` from this SKILL.md location. Relative prompt, reference, asset, and script paths are relative to that directory; read them explicitly with the available file tool. Resolve sibling skills from the same installation root, with `$CODEX_HOME/skills` or `~/.codex/skills` as a fallback. `@path` below means read that file, not special tool syntax.

Use the current session model. Task/Agent role blocks below describe work packets, not literal API calls; use available Codex subagent tools with inherited model only when delegation is available and authorized. This runtime contract takes precedence over historical packet tool schemas and orchestrator-only role restrictions. Otherwise execute phases sequentially and disclose that self-review lacks an independent critic. Ask only for inputs missing from the current request; use the available question tool or chat. Never invoke an unavailable named tool. Existing authorization governs requested edits.

Run scripts from the user's project, never from installed skill code. Keep generated state in the project's `.research-work/` or the documented override directory. Do not change installed prompts or preferences during research; record proposed improvements in project notes and update the maintained source in a separate skill-maintenance task. Preserve user facts, citations, mathematical qualifications, and explicit project instructions.


# Thermo-Nuclear Code Quality Review

An unusually strict review of implementation quality, maintainability, and abstraction quality. Be **ambitious** about structure: do not stop at local cleanups. Hunt for "code judo" moves, restructurings that keep behavior but make the implementation dramatically simpler, smaller, and more direct. Prefer deleting complexity over rearranging it.

## Baseline prompt

> Perform a deep code quality audit of the current branch's changes.
> Rethink how to structure / implement the changes to meaningfully improve code quality without impacting behavior.
> Work to improve abstractions, modularity, reduce Spaghetti code, improve succinctness and legibility.
> Be ambitious, if there is a clear path to improving the implementation that involves restructuring some of the codebase, go for it.
> Be extremely thorough and rigorous. Measure twice, cut once.

## Workflow (load files only at the step that needs them)

**1. Scope.** Get the diff (`git diff <base>...HEAD`, or what the user names). Read the changed files and their immediate callers. Note any file the diff pushes across 1000 lines.

**2. Review.** Read `references/standards.md` (the 8 rules and the questions to ask of every change) and review against it. Before writing findings, read `references/flags_and_remedies.md` for what to escalate and which fixes to suggest.

**3. Report.** Read `references/output_and_approval.md` for finding order, tone, and the approval bar. Do not read it earlier; it does not affect how you review, only how you report.

## Always-on rules (one line each)

- Ambition: look for a reframing that makes whole branches, helpers, or layers disappear.
- Under-1k-line file crossing 1000 lines: presumptive blocker.
- No ad-hoc conditionals or one-off flags bolted onto unrelated flows.
- Prefer clean design over "it works"; direct and boring beats magic.
- Question casts, `any`, `unknown`, and needless optionality.
- Logic belongs in the canonical layer; reuse existing helpers.
- Flag needless sequential or non-atomic orchestration.
- Few high-conviction findings beat a long list of nits.
