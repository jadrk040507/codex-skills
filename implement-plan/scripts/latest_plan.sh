#!/usr/bin/env bash
set -euo pipefail
exec python3 - <<'PYPLAN'
from pathlib import Path
import os
base = Path(os.environ.get('CODEX_PLANS_DIR', str(Path(os.environ.get('XDG_STATE_HOME', str(Path.home()/'.local/state')))/'codex-skills/plans'))).expanduser()
plans = list(base.glob('*.md'))
if plans:
    print(max(plans, key=lambda p: (p.stat().st_mtime_ns, p.name)))
PYPLAN
