"""Research-only: compare two rejected forecast ZIPs without scoring or writing evidence.
A missing previously observed daily target with a source cutoff before its end is
not a fresh no-call or a new failure of prediction. Never infer a price.
"""
import argparse
import hashlib
import json
import zipfile
from datetime import datetime


def stamp(value):
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None:
        raise ValueError('explicit timezone required')
    return t


def index(rows, key):
    result = {}
    for r in rows:
        k = key(r)
        if k in result:
            raise ValueError('duplicate evidence identity')
        result[k] = r
    return result


def load(path, digest):
    with open(path, 'rb') as f:
        if hashlib.file_digest(f, 'sha256').hexdigest() != digest:
            raise ValueError('archive digest mismatch')
    with zipfile.ZipFile(path) as z:
        if z.testzip() is not None:
            raise ValueError('archive CRC failure')
        def rows(name):
            return [json.loads(line) for line in z.read(name).splitlines()]
        def obj(name):
            return json.loads(z.read(name))
        return (rows('stock-forecast-ledger.jsonl'), rows('stock-forecast-outcomes.jsonl'),
                obj('stock-forecast-autopilot.json'), obj('stock-direction-forecast.json'))


def compare(old, new):
    l0, o0, a0, f0 = old
    l1, o1, a1, f1 = new
    if str(a0['run_id']) == str(a1['run_id']) or stamp(a0['generated_at']) >= stamp(a1['generated_at']):
        raise ValueError('requires two distinct chronological runs')
    key = lambda r: r['id']
    old_out, new_out = index(o0, key), index(o1, key)
    old_ledger, new_ledger = index(l0, key), index(l1, key)
    records = index(f1['records'], lambda r: (r['symbol'], r['mode']))
    findings = []
    for pid in sorted(old_out.keys() - new_out.keys()):
        r = old_out[pid]
        orig = old_ledger.get(pid)
        if r['status'] != 'observed' or r['mode'] != 'daily' or not orig or new_ledger.get(pid) != orig or orig['target'] != r['target']:
            continue
        current = records.get((r['symbol'], r['mode']), {})
        if current.get('status') != 'no_call' or not current.get('observed_until') or not current.get('received_at'):
            continue
        end = stamp(r['target']['end'])
        observed, received = stamp(current['observed_until']), stamp(current['received_at'])
        if not observed < end <= received <= stamp(a1['generated_at']):
            continue
        events = [e for e in a1['source_attempts'] if (e['symbol'], e['mode']) == (r['symbol'], r['mode'])]
        if not events or events[-1].get('observed_until') != current['observed_until'] or events[-1].get('received_at') != current['received_at']:
            continue
        findings.append({'id': pid, 'symbol': r['symbol'], 'target': r['target'], 'prior_actual': r['actual'],
                         'prior_correct': r['correct'], 'observed_until': current['observed_until'],
                         'received_at': current['received_at'], 'reason': current.get('reason'),
                         'source_result': events[-1]['result'], 'diagnosis': 'previously_observed_target_absent_with_older_source_cutoff'})
    return {'old_run': a0['run_id'], 'new_run': a1['run_id'], 'missing_prior_outcomes': len(old_out.keys() - new_out.keys()),
            'additional_outcomes': len(new_out.keys() - old_out.keys()), 'findings': findings,
            'new_model_trials': 0, 'new_scores_claimed': 0, 'production_write': False,
            'scope': 'Rejected archive comparison only; not raw exchange verification or provider root cause.'}


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for arg in ('old', 'old_digest', 'new', 'new_digest'):
        p.add_argument(arg)
    a = p.parse_args()
    print(json.dumps(compare(load(a.old, a.old_digest), load(a.new, a.new_digest)), indent=2))
