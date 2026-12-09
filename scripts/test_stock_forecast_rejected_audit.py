"""Isolated actual publisher rejection path. No network or production writes."""
import ast, hashlib, json, shutil, subprocess, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
PIN='2123e96c23c3983dc7d8f8fc2ed7cac6ee1af261'
SIDE='stock-forecast-rejected-publication-audit.json'
CANON='stock-radar-accuracy-audit.json'
AUDIT_INPUTS=('stock-forecast-learning.json','stock-direction-forecast.json',
              'stock-market-context.json','stock-radar-chart-data.json',
              'stock-opportunity-summary.json','stock-investment-cases-summary.json',
              'stock-entry-plan-summary.json','stock-forecast-outcomes.jsonl')
STATE='stock-forecast-learning-state.json'
POLICY='stock-forecast-paper-policy.json'
FILES=('stock-direction-forecast.json',STATE,POLICY,'stock-forecast-autopilot.json',
       'stock-forecast-learning.json','stock-forecast-outcomes.jsonl')
FAILED={'data_integrity':{'check_passed':False,'errors':['Invalid stored daily price series']},
        'source':{'learning_generated_at':'new'},'chart_integrity':{'invalid_series':['synthetic']}}

def load(source):
    # Execute the actual publisher functions, substituting only repository-specific
    # dependencies. Real git/network calls are disallowed by the test.
    tree=ast.parse(source)
    tree.body=[node for node in tree.body if not (isinstance(node,ast.ImportFrom) and
        node.module in ('stock_forecast_model','stock_forecast_learning','stock_forecast_autopilot',
          'audit_stock_radar_accuracy','stock_forecast_paper'))]
    ns=dict(__name__='isolated',digest=lambda x:hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest(),
            STATE_FILE=STATE,OUTPUTS=FILES,accuracy_report=lambda work:FAILED,
            PAPER_OUTPUTS=(),READ_ONLY_INPUTS=(),POLICY_FILE=POLICY,paper_report=lambda work:None)
    exec(compile(tree,'actual_publisher.py','exec'),ns)
    return ns

def exercise(source,collision=False):
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)/'local';remote=Path(tmp)/'remote';root.mkdir();remote.mkdir()
        for path in set(FILES+AUDIT_INPUTS+(CANON,)):
            data={'generated_at':'2026-12-08T00:00:00Z'}
            if path==STATE:data={'parent_sha256':None}
            if path=='stock-forecast-autopilot.json':data={'status':'research_cycle_verified','run_id':'synthetic-1'}
            text='' if path.endswith('.jsonl') else json.dumps(data)
            for d in (root,remote):(d/path).write_text(text)
        # A legitimate changed staged snapshot with an unchanged published audit.
        (root/FILES[0]).write_text(json.dumps({'generated_at':'2026-12-09T00:00:00Z'}))
        ns=load(source)
        (root/STATE).write_text(json.dumps({'parent_sha256':ns['digest'](json.loads((remote/STATE).read_text()))}))
        if collision:(root/SIDE).write_text('existing evidence')
        before={p.name:p.read_bytes() for p in root.iterdir()}
        remote_before={p.name:p.read_bytes() for p in remote.iterdir()}
        calls=[];actual={}
        def fake_git(where,*args,check=True):
            calls.append(args)
            if args==('fetch','origin','main'):return SimpleNamespace(stdout='',returncode=0)
            if args[:3]==('worktree','add','--detach'):
                shutil.copytree(remote,Path(args[3]));return SimpleNamespace(stdout='',returncode=0)
            if args==('rev-parse','HEAD'):return SimpleNamespace(stdout='a'*40+'\n',returncode=0)
            if args[:3]==('worktree','remove','--force'):
                shutil.rmtree(args[3]);return SimpleNamespace(stdout='',returncode=0)
            raise AssertionError('unexpected git action: '+str(args))
        def audit(work):
            # Independent exact-byte capture, before worktree cleanup.
            actual.update({name:(work/name).read_bytes() for name in AUDIT_INPUTS})
            return FAILED
        ns['git']=fake_git;ns['accuracy_report']=audit
        error=None
        with patch.dict('os.environ',{'GITHUB_RUN_ATTEMPT':'2'}):
            try:ns['publish'](root)
            except (RuntimeError,FileExistsError) as exc:error=exc
        assert error is not None
        assert calls[-1][:3]==('worktree','remove','--force'),calls
        assert all((root/name).read_bytes()==body for name,body in before.items())
        assert remote_before=={p.name:p.read_bytes() for p in remote.iterdir()}
        assert not any(a[0] in ('add','commit','push') for a in calls)
        side=(root/SIDE).read_text() if (root/SIDE).exists() else None
        return error,side,actual

class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.current=(ROOT/'scripts/publish_stock_forecasts.py').read_text()
        cls.original=subprocess.check_output(['git','show',PIN+':scripts/publish_stock_forecasts.py'],cwd=ROOT,text=True)
    def test_red_original_loses_rejected_audit(self):
        error,side,_=exercise(self.original)
        self.assertIn('forecast_bundle_accuracy_audit_failed',str(error))
        self.assertIsNone(side)
    def test_green_exact_bound_sidecar_without_publication(self):
        error,side,actual=exercise(self.current)
        self.assertIn('forecast_bundle_accuracy_audit_failed',str(error))
        j=json.loads(side)
        self.assertEqual(j['publication_status'],'rejected_not_published')
        self.assertFalse(j['public_or_human_delivery_proven'])
        self.assertEqual(j['run_id'],'synthetic-1')
        self.assertEqual(j['run_attempt'],'2')
        self.assertEqual(j['merged_base_commit'],'a'*40)
        self.assertEqual(j['audit'],FAILED)
        self.assertEqual(j['input_sha256'],{k:hashlib.sha256(v).hexdigest() for k,v in actual.items()})
        self.assertIn('stock-forecast-rejected-publication-audit.json',(ROOT/'.github/workflows/stock-forecasts.yml').read_text())
    def test_collision_preserves_original_bytes_and_rejects(self):
        error,side,_=exercise(self.current,collision=True)
        self.assertIsInstance(error,FileExistsError)
        self.assertEqual(side,'existing evidence')
    def test_passing_audit_cannot_be_labelled_rejected(self):
        ns=load(self.current)
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            with self.assertRaisesRegex(ValueError,'requires_failed_gate'):
                ns['preserve_rejected_audit'](p,p,{'data_integrity':{'check_passed':True}})
            self.assertFalse((p/SIDE).exists())

if __name__=='__main__':unittest.main(verbosity=2)
