"""Publish one verified forecast bundle; preserve immutable evidence and state CAS."""
import json
from pathlib import Path
import subprocess,tempfile,time
from stock_forecast_model import digest
from stock_forecast_learning import STATE_FILE
from stock_forecast_autopilot import OUTPUTS
from audit_stock_radar_accuracy import report as accuracy_report
from stock_forecast_paper import PAPER_OUTPUTS, READ_ONLY_INPUTS, POLICY_FILE, run as paper_report
FILES=list(OUTPUTS)
AUDIT='stock-radar-accuracy-audit.json'
TAGS=['<script src="./assets/stock-forecast.js?v=direction-forecast-1.0" defer></script>',
      '<script src="./assets/stock-forecast-learning.js?v=forward-learning-1.0" defer></script>',
      '<script src="./assets/stock-forecast-directions.js?v=direction-specialists-1.0" defer></script>',
      '<script src="./assets/stock-forecast-autopilot.js?v=bounded-autopilot-1.0" defer></script>']
HTML=['stock-value-radar.html','assets/stock-radar-v8.html','stock-forecast.html']

def git(root,*args,check=True):
    return subprocess.run(['git',*args],cwd=root,text=True,capture_output=True,check=check)

def merged_lines(old,new):
    result,seen=[],{}
    for line in (old+'\n'+new).splitlines():
        if not line.strip():continue
        r=json.loads(line);key=r.get('id') or r.get('verification_id')
        if not key:raise ValueError('ledger_record_missing_id')
        if key in seen and seen[key]!=r:raise ValueError('conflicting_immutable_record')
        if key not in seen:
            seen[key]=r;result.append(json.dumps(r,ensure_ascii=False,allow_nan=False,separators=(',',':')))
    return '\n'.join(result)+'\n' if result else ''

def require_accuracy_audit(audit):
    integrity = audit['data_integrity']
    if integrity['check_passed']:
        return
    message = 'forecast_bundle_accuracy_audit_failed: ' + '; '.join(integrity['errors'])
    if 'Invalid stored daily price series' in integrity['errors']:
        allowed = {'missing bars', 'invalid daily bar', 'nonpositive or missing close',
                   'duplicate or unordered date', 'negative volume',
                   'price session and daily bar endpoint differ'}
        invalid = audit.get('chart_integrity', {}).get('invalid_series', [])
        details = []
        for row in invalid[:20]:
            symbol = row.get('symbol')
            issue = row.get('issue')
            if (isinstance(symbol, str) and 0 < len(symbol) <= 24
                    and all(c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789.^=_-' for c in symbol)
                    and isinstance(issue, str) and issue in allowed):
                details.append(f'{symbol}: {issue}')
        if details:
            message += '; chart_series_invalid: ' + ', '.join(details)
        if len(invalid) > 20:
            message += f'; {len(invalid) - 20} additional chart issues'
    raise RuntimeError(message)

def publish(root=Path('.')):
    root=root.resolve();payload={p:(root/p).read_text() for p in FILES}
    data=json.loads(payload[FILES[0]]);state=json.loads(payload[STATE_FILE])
    if json.loads(payload['stock-forecast-autopilot.json'])['status']!='research_cycle_verified':
        raise RuntimeError('autopilot_did_not_verify_this_cycle')
    for _ in range(8):
        git(root,'fetch','origin','main')
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp)/'work';git(root,'worktree','add','--detach',str(work),'origin/main')
            try:
                saved_policy=work/POLICY_FILE
                if saved_policy.exists() and json.loads(saved_policy.read_text()) != json.loads(payload[POLICY_FILE]):
                    raise RuntimeError('paper_policy_changed; recollect_rather_than_overwrite_preregistration')
                remote=work/FILES[0]
                if remote.exists() and json.loads(remote.read_text())['generated_at']>data['generated_at']:
                    raise RuntimeError('newer_forecast_already_published')
                remote_state=work/STATE_FILE
                remote_hash=digest(json.loads(remote_state.read_text())) if remote_state.exists() else None
                if remote_hash not in (state.get('parent_sha256'),digest(state)):
                    raise RuntimeError('learning_state_changed; recollect_rather_than_overwrite')
                for name,body in payload.items():
                    dest=work/name
                    if name.endswith('.jsonl'):body=merged_lines(dest.read_text() if dest.exists() else '',body)
                    dest.write_text(body)
                # The public-proof ledger may gain immutable rows during merge.
                # Recompute diagnostics against the exact merged bytes. Optional
                # observed execution inputs are read-only and are never staged.
                for name in READ_ONLY_INPUTS:
                    local_input=root/name
                    if local_input.exists():
                        remote_input=work/name
                        if remote_input.exists() and remote_input.read_bytes()!=local_input.read_bytes():
                            raise RuntimeError('paper_execution_inputs_changed; recollect')
                        remote_input.write_bytes(local_input.read_bytes())
                paper_report(work)
                # Derive the displayed audit from exactly the forecast/learning
                # bundle being committed, plus the latest main's other feeds.
                # Bot-created pushes do not trigger another push workflow.
                audit=accuracy_report(work)
                require_accuracy_audit(audit)
                (work/AUDIT).write_text(json.dumps(audit,ensure_ascii=False,indent=2,allow_nan=False)+'\n')
                for name in HTML:
                    path=work/name
                    if not path.exists():raise RuntimeError('radar_template_missing')
                    text=path.read_text()
                    for tag in TAGS:
                        asset=tag.split('src="')[1].split('?')[0]
                        if asset not in text:
                            if '</head>' not in text:raise RuntimeError('template_head_missing')
                            text=text.replace('</head>',tag+'\n</head>',1)
                    path.write_text(text)
                git(work,'config','user.name','github-actions[bot]')
                git(work,'config','user.email','41898282+github-actions[bot]@users.noreply.github.com')
                git(work,'add','--',*FILES,AUDIT,*HTML)
                if git(work,'diff','--cached','--quiet',check=False).returncode==0:
                    (root/AUDIT).write_bytes((work/AUDIT).read_bytes())
                    return
                git(work,'commit','-m','forecast: publish audited autonomous research cycle')
                if git(work,'push','origin','HEAD:main',check=False).returncode==0:
                    (root/AUDIT).write_bytes((work/AUDIT).read_bytes())
                    for name in PAPER_OUTPUTS:(root/name).write_bytes((work/name).read_bytes())
                    print('Autonomous research bundle published',git(work,'rev-parse','HEAD').stdout.strip());return
            finally:git(root,'worktree','remove','--force',str(work),check=False)
        time.sleep(2)
    raise RuntimeError('publication_race; no_force_push_performed')

if __name__=='__main__':publish()

