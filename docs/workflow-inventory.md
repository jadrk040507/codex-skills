# Workflow adoption inventory

## Replaced and disabled after validation

| Existing workflow | Replacement | Reason and scope |
|---|---|---|
| Grammarly Pro installed skill, project copy, local source, verification artifacts, lock entry | `copyedit`, with `writing-standards` | Local academic editing with preserved facts, citations, equations, and author voice. Does not provide Grammarly account services or claim plagiarism checks. Automatic Grammarly skill-loading instructions in Thesis are replaced; export/merge baselines and writing documents are preserved. |
| Superpowers `executing-plans` | `implement-plan` | Execute supplied/saved plans and verify results using the maintained repository. Disable the old skill by name in Codex configuration. |
| Superpowers `using-superpowers` automatic router | Bounded user-wide repository workflow preference in AGENTS.md | Prevents the retired router from mandating overlapping workflows. Other Superpowers skills remain available for specialized work. |

## Retained complementary capabilities

- `paper-to-obsidian`: builds page-backed reading notes and research connections. Use `parsepdf` for extraction and retain the independent PDF annotation synchronization runtime and services.
- `econometric-r-workflow`: local R style, economic transformations and econometric conventions complement `econ-ra` orchestration and `plumber` pipeline inspection.
- Native PDF, Word/documents, spreadsheets and presentations skills: artifact creation, conversion, rendering, Office formats, and visual checks remain complementary to extraction, editing and academic style guidance.
- Remaining Superpowers skills: brainstorming, planning, debugging, tests, worktrees, independent reviews, branch completion, and skill-authoring methods remain available. `thermo-nuclear-code-quality-review` is an explicitly harsh maintainability audit, not a universal replacement for routine code review.
- Cloudflare, Remotion, Zotero, Google Drive, Notion, Dropbox, Render, Supabase, security, business/data tools, browser and other connected integrations remain available. No equivalent replacement in this catalog justifies disabling them.

## Compatible repository catalog

`academic-slide-style`, `beamer`, `copyedit`, `econ-ra`, `implement-plan`, `pangram`, `parsepdf`, `plumber`, `prove-loop`, `revisions`, `slides`, `thermo-nuclear-code-quality-review`, `write-loop`, `writing-standards`.

Dependency installations are automatic: copyedit needs writing-standards; write-loop and revisions need copyedit and writing-standards; econ-ra needs writing-standards. Other dependencies are checked per task rather than installed silently.

## Unavailable and excluded

| Source integration | Why excluded | Available route |
|---|---|---|
| `delegate` | External Cursor/Antigravity CLIs, provider-specific models and price tiers are not validated here | Native Codex subagents when requested/authorized |
| `log_sync` | Claude lifecycle hook registration, transcript schema and machine-specific Dropbox/HPC stores | No automatic Codex transcript backup claimed |
| `self-improve` and copyedit historical-log scanner | Claude transcript parser, unavailable log sync, another researcher's paths | Explicit skill maintenance against this repository |
| `taskmaster` | PTY injection, private/internal session event contracts and forced continuation lack current validation | Normal Codex task execution |
| `telegram-multi` | Claude Telegram channel plugin is unavailable | No bot/channel configuration installed |

Legacy source is preserved under `legacy/`; it is not supported Codex code. No legacy hooks, global preferences, private remote host configuration, token files, or installers run during installation. `writing_examples/` remains reference material, not an installed skill.
