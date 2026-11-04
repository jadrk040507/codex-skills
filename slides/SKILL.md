---
name: slides
description: Use when creating or revising an editable presentation with an outline,
  evidence, template, and visual quality checks.
---

## Codex runtime contract

Invoke with `$slides` followed by the task. Slash examples below are conversational aliases, not registered Codex commands. Existing user authorization takes precedence over extra confirmation steps in historical work packets.


Resolve `SKILL_DIR` from this SKILL.md location. Relative prompt, reference, asset, and script paths are relative to that directory; read them explicitly with the available file tool. Resolve sibling skills from the same installation root, with `$CODEX_HOME/skills` or `~/.codex/skills` as a fallback. `@path` below means read that file, not special tool syntax.

Use the current session model. Task/Agent role blocks below describe work packets, not literal API calls; use available Codex subagent tools with inherited model only when delegation is available and authorized. This runtime contract takes precedence over historical packet tool schemas and orchestrator-only role restrictions. Otherwise execute phases sequentially and disclose that self-review lacks an independent critic. Ask only for inputs missing from the current request; use the available question tool or chat. Never invoke an unavailable named tool. Existing authorization governs requested edits.

Run scripts from the user's project, never from installed skill code. Keep generated state in the project's `.research-work/` or the documented override directory. Do not change installed prompts or preferences during research; record proposed improvements in project notes and update the maintained source in a separate skill-maintenance task. Preserve user facts, citations, mathematical qualifications, and explicit project instructions.


# Slide Builder

Iterative loop: **generate -> render -> critique -> fix -> re-render** until the
critic finds no issues or the iteration limit is reached. Both the actor
(generate/fix) and the critic (inspect) run as Agent subagents — the
orchestrator does not write pptxgenjs code or grade images inline.

## Invocation

```
/slides <topic or outline>              # Create new deck from description
/slides from <file>                     # Create deck from document/outline file
/slides fix <path.pptx>                 # Run QA loop on existing pptx
/slides template <template.pptx> <content>  # Build from existing template
```

## Key Paths

```
SKILL_DIR  = path to this skill (resolve at runtime)
WORK_DIR   = ./.research-work/slides              # Working directory (gitignored)
IMAGES_DIR = ./.research-work/slides/slide_images # Rendered slide images per iteration
```

## Dependencies

```bash
npm list -g pptxgenjs || npm install -g pptxgenjs
command -v soffice  || echo "WARN: install LibreOffice for visual QA"
command -v pdftoppm || echo "WARN: install poppler (brew install poppler)"
# Optional icons: npm install -g react-icons react react-dom sharp
```

Template Mode also requires the `available presentations` skill (provides
`scripts/office/{unpack,pack}.py`, the installed presentation cleanup workflow, the installed presentation preview workflow).
See [Template Mode](#template-mode-slides-template).

---

## Workflow

### Phase 1: Plan (orchestrator, inline)

1. Read the user's input (topic, outline, document, or template).
2. Read `references/grammar.md` (14 slide types) and `references/design.md`
   (palettes, fonts, typography, spacing) — the planner needs both.
3. Design the deck: assign a grammar type to every slide, pick a bold palette
   and font pairing, define cross-cutting elements (accent bar, title rule,
   footer, optional 4-6 box color set), and verify layout variety (no single
   type used for more than 40% of slides).
4. Present the plan as a table (slide #, title, grammar type, notes) and get
   user approval before generating.

### Phase 2: Generate (Actor subagent)

Spawn the actor as a subagent. Do NOT write pptxgenjs code inline.

```
Task: [slides:actor] Generate slides
model: "session-default"
subagent_type: "general-purpose"

Instructions:
Read prompts/actor.md in the slides skill. You are in GENERATE mode.

Context:
- SKILL_DIR: <absolute path to this skill>
- OUTPUT_PATH: <absolute path for the .pptx>
- SCRIPT_PATH: <absolute path for generate_slides.js>
- PLAN: <approved plan from Phase 1>
- THEME: <chosen palette + font pairing>

Return the JSON line specified in actor.md.
```

The actor reads `references/pptxgenjs.md`, `references/grammar.md`,
`references/design.md`, writes the script, runs `node <SCRIPT_PATH>`, and
returns the output path.

### Phase 3: Actor-Critic QA Loop

Initialize:

```bash
export SLIDES_WORK_DIR="./.research-work/slides"
bash "$SKILL_DIR/scripts/qa_loop.sh" init 5   # max 5 iterations
```

**Each iteration:**

1. **Render** — convert pptx to slide images:
   ```bash
   bash "$SKILL_DIR/scripts/qa_loop.sh" render <output.pptx>
   ```

2. **Critique** — spawn the critic as a fresh-eyes subagent (no prior context):
   ```
   Task: [slides:critic] Visual QA inspection
   model: "session-default"
   subagent_type: "general-purpose"

   Instructions:
   Read slides/prompts/critic.md for the full inspection checklist.
   Inspect these slide images: [list all slide-*.jpg paths]
   Report ALL issues. Assume there are problems.
   Return: {total_issues: N, critical: N, slides_needing_fixes: [numbers]}
   ```

3. **Record**:
   ```bash
   bash "$SKILL_DIR/scripts/qa_loop.sh" next <total_issues>
   ```

4. **Check stopping** from the JSON output:
   - `stop_reason: "clean"` -> done
   - `stop_reason: "max_iterations"` -> present remaining issues to user
   - `stop_reason: "stagnation"` -> same issues persist, ask user
   - `should_stop: false` -> continue to step 5

5. **Fix (Actor subagent)** — spawn the actor again in FIX mode. Do NOT edit
   the script inline.
   ```
   Task: [slides:actor] Fix slides per critic feedback
   model: "session-default"
   subagent_type: "general-purpose"

   Instructions:
   Read prompts/actor.md in the slides skill. You are in FIX mode.

   Context:
   - SKILL_DIR: <absolute path to this skill>
   - OUTPUT_PATH, SCRIPT_PATH: <as in Phase 2>
   - ITERATION: <current iteration>
   - CRITIC_FEEDBACK: <full critic report from step 2>

   Apply fixes critical-first, re-run the script, return the JSON line.
   ```
   Then go back to step 1.

**Fresh-eyes invariant:** the critic must NOT have seen the generation code or
previous critique — it inspects only the rendered images. Actor and critic are
separate Tasks for this reason.

### Phase 4: Deliver

Present the final deck with QA summary (iterations, issues found/fixed),
remaining minor issues, and the output path. Clean up `slides_work/` if user
confirms.

---

## Template Mode (`/slides template`)

When building from an existing PPTX template, read the available `presentations` skill and follow its template editing, rendering, and verification workflow. Inspect the installed skill catalog to resolve its actual location; do not assume scripts from another platform exist. If no compatible presentation authoring tool is available, report that dependency and preserve the template.

---

## Fix Mode (`/slides fix`)

Skip generation. Initialize the QA loop, render and critique, then spawn the
actor in FIX mode — the actor decides whether the pptx was made with pptxgenjs
(regenerate) or from a template (unpack/edit/repack).

---

## References

- `references/grammar.md` — 14 slide grammar types. Read during Phase 1 and
  inside the actor when building each slide.
- `references/design.md` — color palettes, font pairings, typography, spacing.
- `references/pptxgenjs.md` — file-corrupting rules and formatting gotchas.
  The actor must read this before writing a single line of pptxgenjs.
- `prompts/actor.md` — actor procedure (generate and fix modes).
- `prompts/critic.md` — critic visual QA checklist.
