import os
from pathlib import Path
import subprocess
import tempfile
import tomllib
import unittest

ROOT=Path(__file__).resolve().parents[1]
class AdoptionTests(unittest.TestCase):
    def test_preserves_global_instructions_and_repeat(self):
        with tempfile.TemporaryDirectory() as temp:
            home=Path(temp); codex=home/'.codex'; codex.mkdir()
            instructions=codex/'AGENTS.md'; original='# PDF annotations\nKeep my service and manual notes.\n'
            instructions.write_text(original)
            config=codex/'config.toml'; config.write_text('model = "existing-model"\n')
            cmd=['python3',str(ROOT/'scripts/adopt.py'),'--home',str(home)]
            env=dict(os.environ,XDG_STATE_HOME=str(home/'.local/state'))
            r=subprocess.run(cmd,text=True,capture_output=True,env=env)
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertTrue(instructions.read_text().startswith(original))
            self.assertEqual(tomllib.loads(config.read_text())['model'],'existing-model')
            disabled=tomllib.loads(config.read_text())['skills']['config']
            self.assertEqual({x['name'] for x in disabled},{'using-superpowers','executing-plans'})
            before=(instructions.read_text(),config.read_text())
            r=subprocess.run(cmd,text=True,capture_output=True,env=env)
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertEqual((instructions.read_text(),config.read_text()),before)
            self.assertTrue((home/'.agents/skills/copyedit/SKILL.md').exists())

if __name__=='__main__': unittest.main()
