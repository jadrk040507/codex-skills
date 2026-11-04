#!/usr/bin/env python3
"""Install the catalog and adopt its equivalent workflows without replacing user instructions."""
import argparse
from datetime import datetime, timezone
import json
import os
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tomllib

ROOT=Path(__file__).resolve().parents[1]
START='<!-- codex-skills routing:start -->'
END='<!-- codex-skills routing:end -->'
BLOCK='''<!-- codex-skills routing:start -->
## Maintained research and writing workflows

Prefer the maintained skills from jadrk040507/codex-skills when equivalent: econ-ra for research coordination, parsepdf for paper extraction, copyedit and writing-standards for academic prose, write-loop for iterative rewrites, revisions for referee responses, prove-loop for proofs, plumber for pipeline inspection, and implement-plan for supplied plans. For presentations use academic-slide-style, beamer or slides together with available artifact tools. Use Pangram only for requested external detection checks; its labels do not prove authorship. A harsh maintainability review uses thermo-nuclear-code-quality-review.

Retain complementary artifact rendering, security and connected-service skills. Superpowers is disabled globally. Remotion is available only in video projects through project-scoped skill links. For a new video project, link the skills from ~/.local/share/codex-project-skills/remotion into that project’s .agents/skills directory. The econometric-r-workflow and paper-to-obsidian skills have been removed; use project instructions for local conventions and parsepdf for PDF extraction. Preserve project-specific rules and the author's voice. Do not use the removed Grammarly skill or claim a Grammarly/plagiarism check ran. Preserve all standing PDF annotation synchronization instructions, source-to-note mappings, and independent runtime services.
<!-- codex-skills routing:end -->'''


SUPERPOWERS_NAMES = {
    'brainstorming', 'diagnosing-superpowers', 'dispatching-parallel-agents',
    'executing-plans', 'finishing-a-development-branch', 'receiving-code-review',
    'requesting-code-review', 'subagent-driven-development', 'systematic-debugging',
    'test-driven-development', 'using-git-worktrees', 'using-superpowers',
    'verification-before-completion', 'writing-plans', 'writing-skills',
}
SUPERPOWERS_PLUGINS = ('superpowers@openai-curated', 'superpowers@openai-api-curated')


def disable_plugin(text, plugin):
    """Change only this plugin's enabled setting, preserving unrelated TOML."""
    plugins = tomllib.loads(text).get('plugins', {})
    if plugins.get(plugin, {}).get('enabled') is False:
        return text
    header = f'[plugins.{json.dumps(plugin)}]'
    match = re.search(r'(?m)^' + re.escape(header) + r'[ \t]*(?:#.*)?$', text)
    if not match:
        if plugin in plugins:
            raise ValueError(f'Cannot safely edit nonstandard plugin table: {plugin}')
        return text + f'\n{header}\nenabled = false\n'
    following = re.search(r'(?m)^\[', text[match.end():])
    end = match.end() + following.start() if following else len(text)
    body = text[match.end():end]
    if re.search(r'(?m)^[ \t]*enabled[ \t]*=', body):
        body = re.sub(r'(?m)^([ \t]*enabled[ \t]*=[ \t]*)(?:true|false)', r'\g<1>false', body)
    else:
        body = '\nenabled = false' + body
    return text[:match.end()] + body + text[end:]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--home',type=Path,default=Path.home())
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args()
    home=args.home.expanduser().absolute()
    codex=Path(os.environ.get('CODEX_HOME',str(home/'.codex'))) if home==Path.home() else home/'.codex'
    instructions=codex/'AGENTS.md'; config=codex/'config.toml'
    existing=instructions.read_text() if instructions.exists() else ''
    if START in existing or END in existing:
        if existing.count(START)!=1 or existing.count(END)!=1 or existing.index(END)<existing.index(START):
            parser.exit(1,'Refusing malformed routing markers.\n')
        updated=existing[:existing.index(START)]+BLOCK+existing[existing.index(END)+len(END):]
    else:
        updated=existing+('' if not existing or existing.endswith('\n\n') else '\n\n')+BLOCK+'\n'
    config_text=config.read_text() if config.exists() else ''
    parsed=tomllib.loads(config_text)
    entries=parsed.get('skills',{}).get('config',[])
    additions=''
    names=set(SUPERPOWERS_NAMES)
    for skill in (codex/'plugins/cache').glob('*/superpowers/*/skills/*/SKILL.md'):
        names.add(skill.parent.name)
    for name in sorted(names):
        matches=[item for item in entries if item.get('name')==name]
        if not matches or matches[-1].get('enabled') is not False:
            additions+=f'\n[[skills.config]]\nname = {json.dumps(name)}\nenabled = false\n'
    updated_config=config_text+additions
    for plugin in SUPERPOWERS_PLUGINS:
        updated_config=disable_plugin(updated_config,plugin)
    tomllib.loads(updated_config)
    command=['bash',str(ROOT/'install.sh'),'--dest',str(home/'.agents/skills')]
    if args.dry_run:
        subprocess.run(command+['--dry-run'],check=True)
        print('Would preserve and update:',instructions,config)
        return
    subprocess.run(command,check=True)
    state_base=Path(os.environ.get('XDG_STATE_HOME',str(home/'.local/state')))/'codex-skills/adoption'
    stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
    backup=state_base/stamp
    for path,text in [(instructions,updated),(config,updated_config)]:
        if path.exists() and path.read_text()==text:
            continue
        backup.mkdir(parents=True,exist_ok=True,mode=0o700)
        if path.exists():
            copied=backup/path.name; shutil.copy2(path,copied); copied.chmod(0o600)
        path.parent.mkdir(parents=True,exist_ok=True)
        staged=path.with_name(path.name+'.codex-skills.tmp')
        with staged.open('w') as handle:
            os.chmod(staged,0o600)
            handle.write(text)
        staged.replace(path)
    print('Adopted repository workflows; preserved existing instructions and other skills.')

if __name__=='__main__': main()
