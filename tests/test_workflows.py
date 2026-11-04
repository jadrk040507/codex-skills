import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from reportlab.pdfgen import canvas

ROOT=Path(__file__).resolve().parents[1]

class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(prefix='research "quoted" ')
        self.addCleanup(self.tmp.cleanup)
        self.project=Path(self.tmp.name)
        self.env=dict(os.environ)

    def run_script(self,path,*args,env=None):
        return subprocess.run(['bash',str(ROOT/path),*args],cwd=self.project,env=env or self.env,text=True,capture_output=True)

    def test_pdf_paths_and_preservation(self):
        pdf=self.project/'paper "quoted".pdf'; c=canvas.Canvas(str(pdf)); c.drawString(72,720,'1 Introduction'); c.drawString(72,700,'Fixture research text.'); c.save()
        before=hashlib.sha256(pdf.read_bytes()).hexdigest()
        r=self.run_script('parsepdf/scripts/process_paper.sh',str(pdf))
        self.assertEqual(r.returncode,0,r.stdout+r.stderr)
        configs=list((self.project/'.research-work/parsepdf/cache').rglob('config.json'))
        self.assertEqual(len(configs),1)
        config=json.loads(configs[0].read_text())
        self.assertEqual(config['pdf_file'],str(pdf))
        self.assertEqual(config['total_pages'],1)
        self.assertEqual(hashlib.sha256(pdf.read_bytes()).hexdigest(),before)
        self.assertFalse((self.project/'paper "quoted"_full_text.txt').exists())

    def test_write_loop_clean_and_finalize(self):
        source=self.project/'draft.md'; source.write_text('Original sentence.\n')
        env=dict(self.env,SOURCE_PATH=str(source),GOAL='Clear prose',PERSONA='Editor')
        r=self.run_script('write-loop/scripts/loop.sh','init','3',env=env)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertTrue(json.loads(r.stdout)['initialized'])
        current=self.project/'.research-work/write-loop/current'
        self.assertTrue((current/'state.json').exists())
        it=current/'iter_1'; it.mkdir(); (it/'text.md').write_text('Revised sentence.\n')
        r=self.run_script('write-loop/scripts/loop.sh','next','0')
        self.assertTrue(json.loads(r.stdout)['should_stop'])
        r=self.run_script('write-loop/scripts/loop.sh','finalize')
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout)['final'],str(current/'final.md'))
        self.assertEqual((current/'final.md').read_text(),'Revised sentence.\n')
        self.assertEqual(source.read_text(),'Original sentence.\n')

    def test_proof_loop_paths_are_json_safe(self):
        source=self.project/'proof.tex'; source.write_text('Theorem fixture.\n')
        env=dict(self.env,SOURCE_PATH=str(source),GOAL='Proof fixture')
        r=self.run_script('prove-loop/scripts/loop.sh','init','2',env=env)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertTrue(json.loads(r.stdout)['initialized'])
        current=self.project/'.research-work/prove-loop/current'
        it=current/'iter_1'; it.mkdir(); (it/'text.tex').write_text('Proof fixture.\n')
        self.assertEqual(self.run_script('prove-loop/scripts/loop.sh','next','0').returncode,0)
        r=self.run_script('prove-loop/scripts/loop.sh','finalize')
        self.assertEqual(json.loads(r.stdout)['final'],str(current/'final.tex'))

    def test_campaign_escaped_objective_and_jobs(self):
        objective='Estimate "slack" | supply & demand \\ model'
        r=self.run_script('econ-ra/scripts/campaign.sh','init',objective)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout)['objective'],objective)
        r=self.run_script('econ-ra/scripts/campaign.sh','status')
        self.assertEqual(json.loads(r.stdout)['objective'],objective)
        r=self.run_script('econ-ra/scripts/campaign.sh','job-add','123','test fixture')
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertNotEqual(self.run_script('econ-ra/scripts/campaign.sh','end').returncode,0)
        self.assertEqual(self.run_script('econ-ra/scripts/campaign.sh','job-update','123','succeeded').returncode,0)
        self.assertEqual(self.run_script('econ-ra/scripts/campaign.sh','end').returncode,0)

    def test_revisions_bootstrap_separates_state(self):
        r=self.run_script('revisions/scripts/bootstrap.sh')
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout)['phase'],'init')
        self.assertTrue((self.project/'.research-work/revisions/current').is_dir())
        self.assertFalse((self.project/'revisions').exists())

    def test_plan_discovery_empty_and_override(self):
        plans=self.project/'plans'; plans.mkdir(); env=dict(self.env,CODEX_PLANS_DIR=str(plans))
        r=self.run_script('implement-plan/scripts/latest_plan.sh',env=env)
        self.assertEqual(r.returncode,0,r.stderr); self.assertEqual(r.stdout,'')
        p=plans/'a.md'; p.write_text('# Fixture')
        self.assertEqual(self.run_script('implement-plan/scripts/latest_plan.sh',env=env).stdout.strip(),str(p))

if __name__=='__main__': unittest.main()
