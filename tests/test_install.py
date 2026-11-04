import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

class InstallTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.dest = self.base / 'skills'
        self.env = dict(os.environ, HOME=str(self.base), CODEX_HOME=str(self.base/'codex'))

    def run_install(self, *args):
        return subprocess.run(['bash', str(ROOT/'install.sh'), '--dest', str(self.dest), *args], env=self.env, text=True, capture_output=True)

    def test_selective_dependencies_and_repeat(self):
        first = self.run_install('write-loop')
        self.assertEqual(first.returncode, 0, first.stderr)
        for name in ['write-loop','copyedit','writing-standards']:
            self.assertTrue((self.dest/name/'SKILL.md').is_file())
        before = (self.dest/'write-loop'/'SKILL.md').read_bytes()
        self.assertEqual(self.run_install('write-loop').returncode, 0)
        self.assertEqual(before, (self.dest/'write-loop'/'SKILL.md').read_bytes())
        self.assertFalse((self.base/'codex'/'AGENTS.md').exists())

    def test_full_install_excludes_unavailable(self):
        r = self.run_install()
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertTrue((self.dest/'econ-ra'/'SKILL.md').exists())
        self.assertFalse((self.dest/'telegram-multi').exists())
        self.assertFalse((self.dest/'log-sync').exists())

    def test_conflict_is_preflighted(self):
        p=self.dest/'copyedit'; p.mkdir(parents=True)
        (p/'SKILL.md').write_text('unrelated')
        r=self.run_install('parsepdf','copyedit')
        self.assertNotEqual(r.returncode,0)
        self.assertEqual((p/'SKILL.md').read_text(),'unrelated')
        self.assertFalse((self.dest/'parsepdf').exists())

    def test_modified_managed_skill_is_protected(self):
        self.assertEqual(self.run_install('copyedit').returncode,0)
        p=self.dest/'copyedit'/'SKILL.md'; p.write_text(p.read_text()+'\nlocal change')
        self.assertNotEqual(self.run_install('copyedit').returncode,0)
        self.assertTrue(p.read_text().endswith('local change'))

    def test_unknown_and_unavailable_fail_without_writes(self):
        for name in ['../copyedit','telegram-multi','missing']:
            self.assertNotEqual(self.run_install(name).returncode,0)
        self.assertFalse(self.dest.exists())

if __name__ == '__main__': unittest.main()
