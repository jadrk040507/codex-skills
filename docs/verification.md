# Migration verification — 2026-11-04

## Verified

- Cloned `jadrk040507/codex-skills`; source baseline `750481f`. Migration commit `2facf188221ef57dcba724e7ea0cf8b7b1514f0a` was pushed from `codex-migration` to `origin/main`; authenticated remote HEAD matched the local commit exactly.
- Removed the user-wide installed Grammarly skill, Thesis skill copy, local `Documents/grammarly/grammarly-pro` source, and skill verification directory. Removed only `grammarly-pro` from `.agents/.skill-lock.json`; preserved unrelated lock fields.
- Replaced two Thesis automatic skill-loading instructions. Preserved the manuscript's export/merge rules, historical export baselines, unrelated writing files, browser data and Grammarly account content.
- Checked additional local skill locations and installation references. No remaining Grammarly skill copies or active installation registrations were found. Mentions explaining its removal are intentional; writing/account content is outside cleanup scope.
- Source catalog: 14 compatible skills, 35 supported scripts. Metadata, relative Markdown links, Bash syntax and Python syntax validate with zero errors. Bundled skill-creator validator passes all 14 skills.
- Full suite: 16 tests passed. Coverage includes full/selective/dependency/repeated installs; unmanaged/modified/path traversal/unavailable conflicts; preservation of global instructions and config; quote-safe PDF paths; source-PDF preservation; write/proof loop initialization/finalization; campaign objective escaping and active-job guard; revision bootstrap; saved-plan discovery; migrated packet/reference contracts.
- Independent baseline and final review performed. Three Important issues were fixed with RED→GREEN regressions: PDF orchestration path mapping, quote-safe JSON loop results, and the surface critic's standards reference. Copyedit behavior smoke check proposed two agreement corrections while retaining numeric values and a LaTeX citation exactly.
- User-wide installation into `~/.agents/skills` succeeded and repeated successfully. Installed code hashes are recorded in the local manifest. Compatible replacements did not replace complementary skills or global instructions.
- The initial migration disabled the Superpowers `using-superpowers` router and `executing-plans` skill. The later scope cleanup below disables the full plugin and skill collection.
- A fresh, ephemeral, read-only Codex turn independently reported all 14 new skills in its startup catalog and `grammarly-pro`, `using-superpowers`, and `executing-plans` absent. This was startup discovery, not an inference from disk files.
- The original PDF annotation instructions and annotation project registry were preserved. Both existing services (`pdf-annotations-f05e13df3fe1.service`, `pdf-annotations-66dd29e9efab.service`) were active and enabled. No mapping, annotation block, unrelated project or independent runtime was modified.

## Verified: permanent GitHub repository deletion

The initial deletion command was rejected by automatic approval review as irreversible destruction. After the user explicitly confirmed permanent deletion in a subsequent message, `gh repo delete jadrk040507/grammarly-pro-skill --yes` succeeded. Authenticated identity was verified as `jadrk040507`; a subsequent authenticated repository lookup returned HTTP 404. The private skill repository is deleted. Local cleanup was separately completed; Grammarly account content and unrelated writing documents remain preserved.

## Limits

- No live Pangram request, paid API check, Grammarly account operation, plagiarism check, real manuscript revision, or live presentation generation was performed.
- Legacy transcript sync, Telegram, external CLI delegation, self-improvement/log scanning, and Taskmaster remain unavailable and excluded.
- Plumber's established `<project>/current/dag*.json` cache is documented and retained; its code remains separate from installed skill source. This deliberately avoids an unrelated DAG-state migration.
- Persistent annotation services resume after downtime while files are accessible. They do not run while the computer is off or asleep.

Reproduce local checks with `python3 scripts/validate.py`, `python3 -m unittest discover -s tests -v`, and `git diff --check`. The final handoff reports the pushed commit; compare local HEAD with authenticated `git ls-remote origin refs/heads/main` to verify it.

## Follow-up: focused global scope

At the user's explicit request, removed `econometric-r-workflow` and `paper-to-obsidian` completely, including the wiki skill's project source, global link and obsolete `tools/knowledge.py` launcher. Preserved research PDFs, notes, metadata, source mappings, and the independent annotation runtime and registered services.

Disabled Superpowers globally through both canonical curated plugin IDs and all 15 installed skill names. The repeatable adoption script now preserves this policy and discovers additional names in installed Superpowers versions.

Moved all seven Remotion skill folders to `~/.local/share/codex-project-skills/remotion/`; verified file hashes before removing global copies. Created project skill links only in confirmed video project/launch scopes. Exact local paths and hashes are kept in the private XDG state record, not this repository.

Fresh native Codex `skills/list` checks with `forceReload` passed across six launch folders: two general/research scopes contained no active Remotion, all four video scopes contained all seven Remotion skills, and every scope excluded both removed skills and active Superpowers. All reported discovery error lists were empty. One video subfolder initially failed to inherit parent links outside Git; explicit launch-folder links resolved that failure and the full check then passed.

The updated local suite passed 19/19 tests, including new regressions for full Superpowers disablement, preservation of unrelated plugin settings, additional installed Superpowers names, and removal of the obsolete parsepdf skill reference. Supported metadata/link/script validation and `git diff --check` passed. Both registered annotation services remained active and enabled.
