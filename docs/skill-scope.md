# Local skill scope

The user-wide setup prioritizes the maintained repository catalog. The following explicit follow-up choices supersede the earlier migration inventory:

| Capability | Scope |
|---|---|
| The repository's 14 supported skills | User-wide |
| Superpowers | Disabled globally at plugin and individual-skill levels; installed files retained |
| Remotion | Available only through video-project skill links |
| econometric-r-workflow | Removed completely |
| paper-to-obsidian | Removed completely, including the project copy and obsolete CLI wrapper |
| Independent PDF annotation synchronization | Retained; registered services, runtime, source mappings and reading documents preserved |
| Other installed tools/plugins | Unchanged |

## Repeat adoption

`python3 scripts/adopt.py` installs the compatible catalog, updates its bounded routing instructions, and keeps Superpowers disabled. It disables the known Superpowers skill names, discovers additional names in installed Superpowers cache versions, and sets the canonical curated plugin IDs to disabled. Existing unrelated settings are preserved. This command does not uninstall other skills or relocate project tools.

## Remotion video projects

Remotion skill code is stored at `~/.local/share/codex-project-skills/remotion/`, outside the user-wide skill discovery roots. Each video project exposes the required skill directories through links under its own `.agents/skills/`. A launch folder outside a Git repository may not inherit links from its parent, so confirmed video subproject launch folders also receive their own links. Existing links point to the shared code, so they do not duplicate maintained files.

When explicitly starting another video project, add equivalent project links after checking the destination for conflicts. Do not reinstall Remotion into a global skill directory. A fresh Codex session discovers project skill links when started in that project; it does not load them for unrelated projects. Project links apply to this computer and may need to be recreated on another computer.

The local operation record lists the exact project roots and file hashes under the XDG state directory at `codex-skills/skill-scope.json`. Historical package manifests and backups do not count as active project roots. Application source, media, dependencies, renders and historical backups are outside this scope change.

## Removed skills and retained research data

Removing `paper-to-obsidian` removes its skill code and registration links, not the existing research collection. The old skill-specific `tools/knowledge.py` launcher is also removed because it would otherwise point to missing code. Existing notes, PDFs, review records, bibliography data and source-to-note mappings remain.

The annotation synchronization service uses its independent runtime under `~/.local/share/pdf-annotation-sync/`. Its state may still use a historical `paper-to-obsidian` cache directory name; preserve that state. Neither the runtime nor its source mappings should be deleted as skill leftovers. Services require accessible local files and cannot run while the computer is off or asleep.

Codex configuration references: [skill discovery and disabling](https://learn.chatgpt.com/docs/build-skills), [plugin settings](https://learn.chatgpt.com/docs/config-file/config-sample).
