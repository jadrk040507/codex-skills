# Codex research and writing skills

Maintained source: [jadrk040507/codex-skills](https://github.com/jadrk040507/codex-skills).

The Codex catalog contains 14 skills. Source-author examples remain reference material; they do not replace your own voice, project rules, or statistical conventions. Integrations that have not been ported live in `legacy/` and are excluded from installation.

## Start here

Use the smallest workflow that fits the task. You do not need to learn every skill, create a wiki, or run several skills in sequence.

- **Read a paper:** start with `parsepdf`.
- **Edit academic prose:** start with `copyedit`.
- **Coordinate research:** use `econ-ra` for work that needs methodological decisions, several tasks, and verification.
- **Execute an existing plan:** use `implement-plan`.
- **Check a research pipeline:** use `plumber`.
- **Build a presentation:** use `beamer` for LaTeX/PDF or `slides` for editable PowerPoint; add `academic-slide-style` for research-talk guidance.

## How to call a skill

Type the skill name with `$` in a Codex message, followed by what you want. These are prompts to Codex, not terminal commands:

```text
$parsepdf Extract the equations and main results table from paper.pdf, with page references.

$copyedit Review draft.md for clarity. Propose changes and preserve citations and claims.

$plumber Trace output/results.csv back to its producing scripts and input data.
```

Replace example paths with your own files. You can describe the objective in ordinary language, specify the scope, and say whether you want a report, proposed edits, or applied changes. Existing project instructions and your explicit constraints take precedence over bundled style examples.

You do not have to prepare a special input document for every task. A brief is simply the description of what you want done: write it yourself, describe it in chat, or ask Codex to help prepare it. Ask about missing decisions rather than inventing research assumptions.

`$econ-ra` can build a research plan, execute it, and verify its outputs within the same workflow. `$implement-plan` is an alternative for executing a standalone agreed plan; it does not require Codex Plan mode. A plan may be supplied in the conversation or as a file. There is no required `econ-ra` → `implement-plan` sequence.

Some imported skill packets show `/skill-name` examples. Treat those as conversational aliases; use `$skill-name` to select a skill in Codex. See [official skill invocation and discovery documentation](https://learn.chatgpt.com/docs/build-skills).

## Skill guide

Each skill name links to its maintained instructions. The examples below describe general tasks and do not run automatically.

| Skill | Use it for | Example prompt |
|---|---|---|
| [econ-ra](econ-ra/SKILL.md) | Multi-step economics research, diagnostics, and resumable campaigns | `$econ-ra Plan and carry out the agreed robustness checks in this project. Preserve the estimand and sample definitions.` |
| [parsepdf](parsepdf/SKILL.md) | Page-backed extraction of PDF text, equations, tables, and figures | `$parsepdf process paper.pdf --no-summary` |
| [copyedit](copyedit/SKILL.md) | A focused editing pass or a structured review of academic prose | `$copyedit review draft.md` |
| [writing-standards](writing-standards/SKILL.md) | Shared economics writing principles and explanations of editorial choices | `$writing-standards Explain why this paragraph is unclear, without rewriting it.` |
| [write-loop](write-loop/SKILL.md) | Repeated revision toward a specific writing goal | `$write-loop Revise introduction.md for a clearer contribution. Preserve my voice and claims; use a constructive reviewer and at most three rounds.` |
| [revisions](revisions/SKILL.md) | Alignment between reviewer feedback, response documents, and actual manuscript changes | `$revisions Audit feedback.md, response.md, and manuscript.tex. Report addressed and missing changes before editing.` |
| [prove-loop](prove-loop/SKILL.md) | Iterative drafting and scrutiny of a precise mathematical proof | `$prove-loop Review proof.tex against its stated proposition and assumptions. Use a strict reviewer and at most three rounds.` |
| [pangram](pangram/SKILL.md) | An explicitly requested external AI-writing detector check | `$pangram Check draft.md and report the flagged passages. Return a report only.` |
| [plumber](plumber/SKILL.md) | Pipeline dependencies, output provenance, possible staleness, and build rules | `$plumber audit /absolute/project/path` |
| [academic-slide-style](academic-slide-style/SKILL.md) | Argument, evidence, literature synthesis, and readability in academic talks | `$academic-slide-style Review talk.pptx for a 20-minute research seminar. Suggest slides to simplify or combine.` |
| [beamer](beamer/SKILL.md) | LaTeX slide creation and repair with visual checks | `$beamer Create a 15-minute presentation from paper.tex and the existing figures. Follow academic-slide-style.` |
| [slides](slides/SKILL.md) | Editable PowerPoint creation, template adaptation, and visual checks | `$slides template template.pptx Build a research presentation from outline.md and the existing figures.` |
| [implement-plan](implement-plan/SKILL.md) | Execution and verification of an agreed plan | `$implement-plan Execute plan.md, preserve its out-of-scope constraints, and run all listed verification checks.` |
| [thermo-nuclear-code-quality-review](thermo-nuclear-code-quality-review/SKILL.md) | A strict maintainability and structural simplicity review | `$thermo-nuclear-code-quality-review Review the current changes for unnecessary complexity. Report findings before editing.` |

## Common ways to work

### Read a PDF

```text
$parsepdf process paper.pdf
$parsepdf Extract and verify only the tables in paper.pdf, retaining page references and table notes.
$parsepdf structure paper.pdf
$parsepdf cache status
```

Ordinary extraction does not require a wiki or a separate reading-note system. The former `paper-to-obsidian` and `econometric-r-workflow` skills have been removed from the local setup. Existing PDF annotation synchronization remains a separate persistent service; removing a skill does not remove PDFs, reading notes, mappings, or that runtime.

### Review, then apply prose edits

```text
$copyedit review draft.md
$copyedit implement draft.md
```

The first request creates review proposals in `notes/review_digest.md`; the second applies the prior proposals with editorial judgment. For a small authorized edit, ask directly:

```text
$copyedit Tighten the opening paragraph in draft.md. Preserve the citations, qualifications, and author voice.
```

Use `write-loop` when you want several revision rounds toward a stated goal. `writing-standards` supplies shared guidance and usually does not need a separate invocation. Intermediate loop drafts stay in the workflow's work directory; the final report identifies the deliverable and remaining issues.

### Plan and carry out research

```text
$econ-ra Inspect this project and help specify a comparison of the two existing estimators. Ask about unresolved methodological choices before estimating anything.

$econ-ra Continue the agreed analysis, verify the exported results, and report remaining issues.

$econ-ra diagnose "The optimizer stops at the parameter boundary."

$econ-ra continue
```

A goal, project files, constraints, and verification criteria are sufficient starting inputs. `econ-ra` saves its working specification and task state so it can resume; those records do not run calculations in the background. For a standalone plan already agreed in conversation:

```text
$implement-plan Carry out the plan we just agreed on and run its verification checks.
```

### Check where outputs came from

```text
$plumber status /absolute/project/path
$plumber trace output/results.csv
$plumber audit /absolute/project/path
```

Plumber's built-in scanner supports R, Python, Julia, Stata, and supported notebook code. MATLAB and other unrecognized code need manual inspection or a separately implemented scanner extension. File modification times indicate possible staleness; they do not establish numerical or statistical correctness. A pipeline audit inspects dependencies; running a long estimation is a separate action within the requested scope.

### Prepare or repair a presentation

```text
$beamer fix talk.tex
$slides fix talk.pptx
$academic-slide-style Review the presentation's argument and evidence for an academic audience.
```

`academic-slide-style` guides content and presentation choices. `beamer` and `slides` produce the files and coordinate visual checks. Preserve an existing template and user edits when requested. LaTeX compilation or a clean visual review does not verify the underlying scientific claims.

### Review a response or proof

```text
$revisions Compare response.md with the reviewer comments and manuscript.tex. Identify unsupported statements about completed changes.

$prove-loop Review proof.tex for missing assumptions and unjustified steps. Preserve the exact proposition; use at most three rounds.
```

`revisions` checks manuscript alignment. New analysis identified by a reviewer is a research task in its own right. `prove-loop` produces LaTeX and a critique, with unresolved issues reported; it does not perform formal machine-checked proof verification.

## Outputs, dependencies, and limits

| Workflow | Main output | Dependencies or limits |
|---|---|---|
| `econ-ra` | Specification, task state, research deliverables, and verification report | Python/Bash, writing-standards, and the project's research tools/data |
| `parsepdf` | Page text, section inventory, extracted components, and Markdown | Poppler; pdfplumber/PyMuPDF enrich processing; scanned material may need OCR or visual reading |
| `copyedit` / `writing-standards` | Proposed edits, requested changes, or editorial guidance | Text inputs (`.md`, `.tex`, `.txt`); document-format tools handle Word files |
| `write-loop` / `revisions` | Revised drafts or alignment reports, with remaining issues | Shared writing skills; an independent review requires available authorized delegation |
| `prove-loop` | LaTeX proof draft and review record | Python/Bash and a TeX toolchain for compilation; mathematical validity needs substantive review |
| `plumber` | Dependency graph, provenance, and diagnostic report | Python/Bash; recognized file-I/O patterns and resolvable paths limit automatic coverage |
| `academic-slide-style` / `beamer` / `slides` | Talk guidance, TeX/PDF, or editable PPTX | Available authoring/rendering tools; Beamer needs TeX/Poppler; direct PPTX generation needs Node dependencies |
| `implement-plan` | Implemented changes and verification report | A sufficiently specified agreed plan and the project's validation tools |
| `thermo-nuclear-code-quality-review` | Prioritized maintainability findings and proposed improvements | Source/diff access; project-specific code conventions still apply |
| `pangram` | External detector labels and flagged passages | API credentials, network access, and potentially paid credits; text leaves the local machine |

Pangram runs only when explicitly requested. Detector labels do not prove authorship or plagiarism, and scores are not a measure of writing quality. Live API access was not tested during migration.

The migration passed metadata/link/syntax validation, installation fixtures, and representative local workflow checks. It does not establish that every external integration or full presentation workflow is configured on every machine. See [verification and limits](docs/verification.md).

## Install and update

The installer requires Python 3.10+ and Bash. Adoption and the full validation/test suite require Python 3.11+ (including `tomllib`). Installation itself uses only the Python standard library and makes no network calls.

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

This calls the protected installer, appends a bounded preference block to your Codex `AGENTS.md`, and disables Superpowers globally through plugin and per-skill settings. It preserves all other configuration and makes private backups under the XDG state directory. See [workflow inventory](docs/workflow-inventory.md). Refresh the session after configuration changes. Remotion skill files are kept outside global discovery and linked only into video projects; see [local skill scope](docs/skill-scope.md).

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
