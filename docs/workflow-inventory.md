# Workflow adoption inventory

## Replaced, removed, or scoped after validation

| Existing workflow | Replacement | Reason and scope |
|---|---|---|
| Grammarly Pro installed skill, project copy, local source, verification artifacts, lock entry | `copyedit`, with `writing-standards` | Local academic editing with preserved facts, citations, equations, and author voice. Does not provide Grammarly account services or claim plagiarism checks. Automatic Grammarly skill-loading instructions in Thesis are replaced; export/merge baselines and writing documents are preserved. |
| Superpowers `executing-plans` | `implement-plan` | Execute supplied/saved plans and verify results using the maintained repository. Disable the old skill by name in Codex configuration. |
| All Superpowers skills | Globally disabled | The full plugin and all installed skill names are disabled; files remain installed. |
| `econometric-r-workflow` | Completely removed | Follow project-specific R conventions. |
| `paper-to-obsidian` | Completely removed | `parsepdf` remains the PDF extraction base. Reading documents, mappings and the independent annotation runtime are preserved. |
| Remotion | Video-project scope only | Shared skill code is stored outside global skill roots and linked into explicitly identified video projects. |

## Retained complementary capabilities

- Independent PDF annotation synchronization runtime and existing services: retained with source-to-note mappings and manual notes. They do not depend on the removed wiki skill.
- Native PDF, Word/documents, spreadsheets and presentations skills: artifact creation, conversion, rendering, Office formats, and visual checks remain complementary to extraction, editing and academic style guidance.
- Repository `thermo-nuclear-code-quality-review`: retained for explicitly harsh maintainability audits. Superpowers is disabled globally at the user’s request.
- Cloudflare, Zotero, Google Drive, Notion, Dropbox, Render, Supabase, security, business/data tools, browser and other connected integrations remain configured. Remotion is scoped separately to video projects. No other plugin was removed or disconnected.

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
