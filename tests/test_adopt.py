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
            self.assertTrue({'using-superpowers','executing-plans','brainstorming','systematic-debugging','writing-skills'} <= {x['name'] for x in disabled if x['enabled'] is False})
            self.assertEqual(len(disabled),15)
            plugins=tomllib.loads(config.read_text())['plugins']
            self.assertFalse(plugins['superpowers@openai-curated']['enabled'])
            self.assertFalse(plugins['superpowers@openai-api-curated']['enabled'])
            self.assertIn('Remotion is available only in video projects',instructions.read_text())
            before=(instructions.read_text(),config.read_text())
            r=subprocess.run(cmd,text=True,capture_output=True,env=env)
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertEqual((instructions.read_text(),config.read_text()),before)
            self.assertTrue((home/'.agents/skills/copyedit/SKILL.md').exists())

    def test_existing_superpowers_plugin_settings_are_preserved(self):
        with tempfile.TemporaryDirectory() as temp:
            home=Path(temp); codex=home/'.codex'; codex.mkdir()
            config=codex/'config.toml'
            config.write_text('[plugins."superpowers@openai-curated"]\nenabled = true\ncustom_setting = "preserve"\n\n[plugins."documents@runtime"]\nenabled = true\n')
            r=subprocess.run(['python3',str(ROOT/'scripts/adopt.py'),'--home',str(home)],text=True,capture_output=True,env=dict(os.environ,XDG_STATE_HOME=str(home/'state')))
            self.assertEqual(r.returncode,0,r.stderr)
            plugins=tomllib.loads(config.read_text())['plugins']
            self.assertFalse(plugins['superpowers@openai-curated']['enabled'])
            self.assertEqual(plugins['superpowers@openai-curated']['custom_setting'],'preserve')
            self.assertTrue(plugins['documents@runtime']['enabled'])

    def test_new_installed_superpowers_skill_is_disabled(self):
        with tempfile.TemporaryDirectory() as temp:
            home=Path(temp); skill=home/'.codex/plugins/cache/catalog/superpowers/99/skills/new-process'
            skill.mkdir(parents=True); (skill/'SKILL.md').write_text('---\nname: new-process\ndescription: Example.\n---\n')
            r=subprocess.run(['python3',str(ROOT/'scripts/adopt.py'),'--home',str(home)],text=True,capture_output=True,env=dict(os.environ,XDG_STATE_HOME=str(home/'state')))
            self.assertEqual(r.returncode,0,r.stderr)
            config=tomllib.loads((home/'.codex/config.toml').read_text())
            self.assertTrue(any(x.get('name')=='new-process' and x.get('enabled') is False for x in config['skills']['config']))

if __name__=='__main__': unittest.main()
