#!/usr/bin/env python3
"""Validate the supported catalog without running integrations or installing packages."""
import ast
import json
from pathlib import Path
import re
import subprocess
import sys
import yaml

ROOT=Path(__file__).resolve().parents[1]

def main():
    manifest=json.loads((ROOT/'skills.json').read_text())
    errors=[]; scripts=0
    for name, entry in manifest['skills'].items():
        base=ROOT/entry['path']; skill=base/'SKILL.md'
        data=yaml.safe_load(skill.read_text().split('---',2)[1])
        if data['name'] != name or not re.fullmatch('[a-z0-9-]{1,64}',name):
            errors.append(f'{name}: invalid name')
        if not isinstance(data['description'],str) or not 1 <= len(data['description']) <= 1024:
            errors.append(f'{name}: invalid description')
        for dependency in entry['dependencies']:
            if dependency not in manifest['skills']: errors.append(f'{name}: missing dependency {dependency}')
        yaml.safe_load((base/'agents/openai.yaml').read_text())
        for p in base.rglob('*'):
            if p.suffix=='.py':
                ast.parse(p.read_text(),filename=str(p)); scripts+=1
            elif p.suffix=='.sh':
                r=subprocess.run(['bash','-n',str(p)],capture_output=True,text=True); scripts+=1
                if r.returncode: errors.append(r.stderr)
            if p.is_file() and p.suffix in ['.md','.prompt']:
                for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
                    if re.match(r'^[a-zA-Z]+:',target) or target.startswith('#') or '*' in target: continue
                    target=target.split('#')[0]
                    if target and not (p.parent/target).exists(): errors.append(f'{p.relative_to(ROOT)}: broken link {target}')
    for error in errors: print(error,file=sys.stderr)
    print(f'Validated {len(manifest["skills"])} skills and {scripts} scripts; {len(errors)} errors.')
    return bool(errors)

if __name__=='__main__': sys.exit(main())
