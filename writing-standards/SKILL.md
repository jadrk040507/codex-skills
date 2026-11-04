---
name: writing-standards
description: Use when applying economics writing principles or consulting the shared
  standards used by copyedit, write-loop, and revisions.
---

## Codex runtime contract

Invoke with `$writing-standards` followed by the task. Slash examples below are conversational aliases, not registered Codex commands. Existing user authorization takes precedence over extra confirmation steps in historical work packets.


Resolve `SKILL_DIR` from this SKILL.md location. Relative prompt, reference, asset, and script paths are relative to that directory; read them explicitly with the available file tool. Resolve sibling skills from the same installation root, with `$CODEX_HOME/skills` or `~/.codex/skills` as a fallback. `@path` below means read that file, not special tool syntax.

Use the current session model. Task/Agent role blocks below describe work packets, not literal API calls; use available Codex subagent tools with inherited model only when delegation is available and authorized. This runtime contract takes precedence over historical packet tool schemas and orchestrator-only role restrictions. Otherwise execute phases sequentially and disclose that self-review lacks an independent critic. Ask only for inputs missing from the current request; use the available question tool or chat. Never invoke an unavailable named tool. Existing authorization governs requested edits.

Run scripts from the user's project, never from installed skill code. Keep generated state in the project's `.research-work/` or the documented override directory. Do not change installed prompts or preferences during research; record proposed improvements in project notes and update the maintained source in a separate skill-maintenance task. Preserve user facts, citations, mathematical qualifications, and explicit project instructions.


# Writing Standards Reference

Canonical source of truth for economics writing quality standards. This skill is a
**reference library**, not an orchestrator. Skills read these files; they do not invoke
this skill directly.

## Purpose

The copyedit and revisions skills both assess and enforce writing quality. This shared
directory prevents standard drift: when a rule improves, update it here once and both
skills benefit automatically.

Most files here are universal principles. `voice_spec.md` is the one author-specific
layer — Lulu Wang's diagnostic stance (lead with the verdict, commit the sign, the prior
is a foil) — that sits on top of the universal rules and is read by the judgment-based
consumers (copyedit's quality task, write-loop, revisions) as guidance, not as enforced
rule IDs.

## Contents

| File | Purpose | Used by |
|------|---------|---------|
| `economics_writing.md` | 14 prose principles + 9 LLM-vs-Human contrasts | copyedit (quality task), revisions (fixer, critic) |
| `ai_detection_rules.md` | Concrete anti-patterns: meta-commentary, transitions, hedging, template structures | copyedit (ai_detection task), revisions (fixer) |
| `vocabulary_ban_list.md` | Banned AI vocabulary + verbose economics phrases + forbidden constructions | copyedit (ai_detection, word_choice tasks), revisions (fixer, critic) |
| `voice_spec.md` | Author voice & diagnostic stance: 18 rules + use/avoid vocabulary + annotated examples | copyedit (quality task), revisions (fixer, critic), write-loop (actor, critic) |

## How to Reference These Files

Skills load whichever files are relevant to their task:

```
# In a subagent prompt:
Read writing-standards/economics_writing.md for the 14 prose principles and LLM contrast patterns.
Read writing-standards/ai_detection_rules.md for concrete anti-patterns to flag and fix.
Read writing-standards/vocabulary_ban_list.md for the full banned word and phrase lists.
```

## Maintenance

When writing quality standards evolve:
1. Update the relevant file here
2. Both copyedit and revisions automatically inherit the change
3. Do NOT maintain parallel copies in either skill's `references/` or `prompts/components/`

The bundled voice examples describe the original source author. Use them only when the user requests that style. The current author’s voice and project instructions take precedence.
