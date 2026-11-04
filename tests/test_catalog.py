from pathlib import Path
import re
import unittest
import yaml

ROOT=Path(__file__).resolve().parents[1]
class CatalogTests(unittest.TestCase):
    def test_metadata_and_platform_references(self):
        for p in ROOT.glob('*/SKILL.md'):
            with self.subTest(skill=p.parent.name):
                text=p.read_text(); data=yaml.safe_load(text.split('---',2)[1])
                self.assertEqual(data['name'],p.parent.name)
                self.assertRegex(data['name'],r'^[a-z0-9-]{1,64}$')
                self.assertLessEqual(len(data['description']),1024)
                self.assertNotIn('disable-model-invocation',data)
                self.assertNotRegex(text,r'\.claude|\.cursor|AskUserQuestion|\b(?:Haiku|Sonnet|Opus)\b')

    def test_no_unavailable_runtime_in_supported_code(self):
        for skill in ROOT.glob('*/SKILL.md'):
            for p in skill.parent.rglob('*'):
                if p.suffix in ['.sh','.py','.prompt','.md']:
                    with self.subTest(path=p.relative_to(ROOT)):
                        self.assertNotRegex(p.read_text(),r'/Users/|~?/\.claude|\bAskUserQuestion\b')

    def test_pdf_packet_uses_preprocessor_config(self):
        packet=(ROOT/'parsepdf/assets/tasks/orchestrate.md').read_text()
        self.assertNotIn('work/[PAPER_NAME]',packet)
        self.assertNotIn('pages/[PAPER_NAME]',packet)
        for value in ['CONFIG_FILE','CACHE_DIR','OUTPUT_DIR','SKILL_DIR']:
            self.assertIn(value,packet)

    def test_surface_critic_uses_skill_relative_rules(self):
        packet=(ROOT/'copyedit/prompts/shared/components/surface_critic.prompt').read_text()
        self.assertNotIn('../../../references/',packet)
        self.assertIn('references/writing_quality_standards.md',packet)

    def test_parsepdf_does_not_route_to_removed_skill(self):
        self.assertNotIn('paper-to-obsidian',(ROOT/'parsepdf/SKILL.md').read_text())

if __name__=='__main__'  : unittest.main()
