# Maintained Codex skills

This repository is the maintained source. Edit skills here and deploy with `bash install.sh [skill ...]`. The manifest in `skills.json` defines compatible skills and dependencies. Legacy integrations under `legacy/` are preserved for reference and excluded from installation.

Run `python3 scripts/validate.py` and `python3 -m unittest discover -s tests -v` before deployment. Use disposable project fixtures for runtime checks. The installer protects unmanaged or edited installed skills and never replaces global instructions, writes account credentials, or registers hooks.

Use inherited session models and actual available Codex tools. A task packet's historical tool schema is illustrative. Store runtime artifacts under the working project's `.research-work/` or explicit overrides, never inside installed skills. Retain the author's voice and statistical definitions; source-author examples do not become personal preferences.

For PDF/Obsidian research projects preserve the standing PDF annotation synchronization preference. Prepare a checked `knowledge/07 System/sources.json` with source IDs, PDF paths, and existing note paths; never guess PDF-to-note associations. Register `~/.local/bin/pdf-annotation-sync --root /absolute/project/path` and verify its user service is active and enabled. Preserve the independent runtime and project registry, manual text outside hash-owned annotation blocks, and unresolved conflicts. Annotations are unreviewed evidence. Services resume after downtime when local files are accessible; they cannot work while the computer is off or asleep. Do not modify unrelated registered projects.
