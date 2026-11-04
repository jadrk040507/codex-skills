# One skill at a time

Start with the first skill below. Each later entry is a separate lesson to use when you reach it; there is no need to learn every workflow at once.

## 1. econ-ra — coordinate an economics research project

**Purpose:** turn a research brief into an inspectable sequence of questions, tasks, analysis, and checks, with enough state to resume later.

**Choose it for:** a multi-step empirical project, a diagnostic investigation, or a campaign spanning sessions. For one prose paragraph use copyedit; for a simple R script follow the project’s own conventions.

**Invoke:** `$econ-ra tackle research-brief.md`, `$econ-ra diagnose "my IV is weak"`, or `$econ-ra continue`.

**Inputs:** your objective, project files, estimand, sample and identification choices, constraints, and expected checks. Already supplied answers are reused. Uncertain research assumptions remain explicit.

**Outputs:** a specification, task list, verification criteria, analysis/code deliverables, a session record, and a report of unresolved issues. Working state lives under `.research-work/econ-ra/`. State enables resumption; it is not a background compute service.

**Dependencies:** Python 3, Bash, writing-standards, and the project's own statistical tools and data. Subagents are optional, use the current model, and require available authorized delegation. PDF/Obsidian projects keep checked source mappings and the independent annotation sync service.

**First example:** “`$econ-ra Plan and carry out the agreed comparison in this project. Use the prepared data, preserve the estimand, and verify the exported results.`” A brief is optional: the objective and constraints can be supplied directly in chat.

## 2. parsepdf — extract a paper with page evidence

Use `$parsepdf process paper.pdf` for long papers, tables, figures, and structured reading material. Input is a local PDF and extraction scope. Outputs include page text, header inventory, structure, tables and page-backed Markdown under `.research-work/parsepdf/`. Requires Poppler; pdfplumber and PyMuPDF enrich extraction. Use native PDF tools for forms or PDF authoring. No wiki is required. For existing PDF/Obsidian projects, preserve verified mappings and persistent annotation synchronization independently of the removed paper-to-obsidian skill.

## 3. copyedit — review or edit academic prose

Use `$copyedit review manuscript.tex` to produce `notes/review_digest.md`, `$copyedit implement manuscript.tex` to apply prior proposals with judgment, or `$copyedit tighten the opening paragraph in draft.md` for a targeted authorized edit. Inputs are Markdown, LaTeX or plain text, scope and author preferences. Outputs are proposed edits or requested file changes, preserving facts, citations and mathematics. Depends on writing-standards; scripts require Python/Bash. Use document tools for Word formatting. No Grammarly or plagiarism service is invoked.

## 4. writing-standards — consult shared economics writing guidance

Use `$writing-standards` when choosing between editorial alternatives or inspecting shared principles. Inputs are prose and its audience; outputs are justified editorial choices. The bundled vocabulary, economics principles and voice examples are references. Your own voice and project rules take precedence. No runtime integration is required.

## 5. write-loop — iterate on a defined writing goal

Use `$write-loop draft.md` with a goal, persona, scope and iteration cap. Outputs include iteration drafts, critiques, stopping reason and `final.md` under `.research-work/write-loop/current/`. Dependencies are copyedit, writing-standards, Python/Bash, and optionally an independent authorized reviewer. It preserves the original until an authorized apply step. Choose copyedit for one pass.

## 6. revisions — audit referee responses

Use `$revisions` with response, manuscript and referee-report paths. Outputs include source-backed claims, profiles, strategy, audit, requested fixes and unresolved todos under `.research-work/revisions/current/`. Requires copyedit/writing-standards and available LaTeX tools for compilation. Choose it for a response round, rather than general prose polishing.

## 7. prove-loop — draft and challenge a proof

Use `$prove-loop proof.tex` with an exact theorem, assumptions, optional draft, reviewer persona and cap. Outputs are structured proof drafts, critiques and final LaTeX under `.research-work/prove-loop/current/`. Requires Python/Bash and a TeX toolchain for compilation. Mathematical review must justify steps; compilation alone does not prove correctness.

## 8. pangram — request an external detector check

Use `$pangram draft.md` only for a requested Pangram check. Inputs are the selected text and your API credentials; outputs are the service's labels and flagged passages. Requires network/API access and may use paid credits. Local validation does not submit text. Choose copyedit for writing quality; detector labels are not proof of authorship.

## 9. plumber — inspect a research pipeline

Use `$plumber audit /project` or `$plumber trace output/table.csv`. Inputs are scripts, notebooks, data and build rules. Outputs include a dependency graph, stale/orphan findings and requested build-rule changes. Requires Python/Bash and the applicable analysis tools. Use it for pipeline provenance; econ-ra coordinates the larger research project. Automatic scanning covers R, Python, Julia, Stata, and supported notebook code; MATLAB needs manual inspection. Modification times indicate possible staleness rather than scientific validity.

## 10. academic-slide-style — shape a research talk

Use `$academic-slide-style` with a topic, paper or deck. Outputs are an evidence-led argument and integrated exhibit guidance. No special runtime dependency; combine with a presentation authoring skill. Bundled source-author preferences are optional examples.

## 11. beamer — author LaTeX teaching slides

Use `$beamer topic` or `$beamer fix deck.tex`. Inputs are an outline/source deck and audience. Outputs are TeX/PDF plus bounded visual QA under `.research-work/beamer/`. Requires TeX packages and Poppler; the bundled theme is available. For editable PowerPoint choose slides.

## 12. slides — author an editable presentation

Use `$slides topic` or `$slides fix deck.pptx`. Inputs are outline, evidence and optional template. Outputs are a deck and visual QA under `.research-work/slides/`. Requires an available presentation authoring/rendering workflow; direct PPTX generation also needs the relevant Node dependencies. Native presentations handles template tooling and rendering.

## 13. implement-plan — execute agreed work

Use `$implement-plan path/to/plan.md` or provide a plan directly. Inputs are scope, constraints and checks; outputs are the implementation and verification report. A plan may be supplied directly in chat or as a file; this skill does not require Plan mode. econ-ra can create and execute its own research plan, so a second skill is optional. Python/Bash supports optional saved-plan discovery. Use this instead of the retired Superpowers plan executor; use the project’s own testing and review conventions; Superpowers is globally disabled.

## 14. thermo-nuclear-code-quality-review — strict maintainability audit

Use `$thermo-nuclear-code-quality-review` with a diff/base or paths. Outputs are prioritized, source-backed maintainability findings and requested refactors. Requires Git and project validation tools. Choose it for an explicitly harsh structural review; retain security scanning for vulnerability analysis and ordinary code review for routine changes.
