#!/usr/bin/env python3
"""Install only manifest-supported skills, protecting unmanaged or edited targets."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
EXCLUDE = {'current','history','cache','__pycache__','.DS_Store'}


def digest(path):
    result = {}
    for p in sorted(path.rglob('*')):
        if any(part in EXCLUDE for part in p.relative_to(path).parts):
            continue
        if p.is_symlink():
            raise ValueError(f'Symlink inside skill is not supported: {p}')
        if p.is_file():
            result[str(p.relative_to(path))] = hashlib.sha256(p.read_bytes()).hexdigest()
    return result


def install(args):
    manifest = json.loads((ROOT/'skills.json').read_text())
    available = manifest['skills']
    selected = []
    def add(name):
        if name not in available:
            reason = manifest['unavailable'].get(name, 'unknown skill')
            raise ValueError(f'{name}: {reason}')
        if name in selected:
            return
        for dep in available[name].get('dependencies', []):
            add(dep)
        selected.append(name)
    for name in args.skills or available:
        add(name)
    dest = Path(args.dest).expanduser().absolute()
    if dest.is_symlink():
        raise ValueError(f'Refusing symlink destination: {dest}')
    state = dest/'.codex-skills-install.json'
    if state.is_symlink():
        raise ValueError(f'Refusing symlink registry: {state}')
    registry = json.loads(state.read_text()) if state.exists() else {'version':1, 'skills':{}}
    if registry.get('version') != 1:
        raise ValueError('Unsupported installation registry version')
    # Validate the entire selection before any mutation.
    for name in selected:
        target = dest/name
        source = ROOT/available[name]['path']
        if not (source/'SKILL.md').is_file():
            raise ValueError(f'Missing source: {name}')
        digest(source)
        if target.is_symlink():
            raise ValueError(f'Conflicting symlink: {target}')
        if target.exists():
            old = registry['skills'].get(name)
            if not old or not target.is_dir() or digest(target) != old['files']:
                raise ValueError(f'Conflicting unmanaged or locally modified skill: {target}')
            # Runtime files are never silently removed by an update.
            if any(p.name in EXCLUDE - {'__pycache__','.DS_Store'} for p in target.rglob('*')):
                raise ValueError(f'Move runtime state out of {target} before updating')
    if args.dry_run:
        print('Would install:', ', '.join(selected), 'to', dest)
        return
    dest.mkdir(parents=True, exist_ok=True)
    # Stage everything before replacing any managed code; roll back on failure.
    with tempfile.TemporaryDirectory(prefix='.codex-skills-', dir=dest) as temp:
        stage = Path(temp)
        for name in selected:
            shutil.copytree(ROOT/available[name]['path'], stage/name,
                            ignore=shutil.ignore_patterns(*EXCLUDE))
        done = []
        try:
            for name in selected:
                target = dest/name
                backup = stage/(name+'.previous')
                existed = target.exists()
                if existed:
                    target.rename(backup)
                done.append((name, existed))
                (stage/name).rename(target)
                registry['skills'][name] = {'source':str(ROOT), 'files':digest(target)}
            output = stage/'registry.json'
            output.write_text(json.dumps(registry, indent=2)+'\n')
            output.replace(state)
        except BaseException:
            for name, existed in reversed(done):
                target = dest/name
                if target.exists():
                    shutil.rmtree(target)
                if existed:
                    (stage/(name+'.previous')).rename(target)
            raise
    print(f'Installed {len(selected)} skills to {dest}: '+', '.join(selected))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dest', default=str(Path.home()/'.agents/skills'))
    parser.add_argument('--dry-run', action='store_true')
    parser.add_argument('skills', nargs='*')
    args = parser.parse_args()
    try:
        install(args)
    except (ValueError, OSError, KeyError) as exc:
        parser.exit(1, f'Installation refused: {exc}\n')

if __name__ == '__main__':
    main()
