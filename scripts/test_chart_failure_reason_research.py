"""Research-only synthetic fault injection; no network or market prices."""
import contextlib
import datetime as dt
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import types
import unittest
from unittest.mock import patch


class Frame:
    def __init__(self, dates):
        self.dates = dates

    def iterrows(self):
        for day in self.dates:
            yield dt.datetime.fromisoformat(day), {'Close': 100., 'Volume': 1.}


class Calendar:
    def is_session(self, date):
        return True


class ChartFailureReasonTests(unittest.TestCase):
    def build_fixture(self):
        reasons = ['provider_history_symbol_mismatch', 'provider_history_instrument_mismatch',
                   'provider_history_currency_mismatch', 'provider_history_timezone_mismatch',
                   'provider_history_exchange_mismatch', 'unsupported_bounded_history_period']
        specs = reasons + ['short', 'unknown', 'unknown_multi', 'other', 'timeout', 'valid', 'stale']
        symbols = {f'{i:06d}.KQ': x for i, x in enumerate(specs, 1)}
        attempts = {}

        def history(ticker, symbol, *args, **kwargs):
            attempts[symbol] = attempts.get(symbol, 0) + 1
            case = symbols.get(symbol, 'valid')
            if case in reasons:
                raise ValueError(case)
            if case == 'unknown':
                raise ValueError('synthetic-sensitive-value-not-a-reason')
            if case == 'unknown_multi':
                raise ValueError(reasons[0], 'synthetic-sensitive-value-not-a-reason')
            if case == 'other':
                raise RuntimeError(reasons[0])
            if case == 'timeout' and attempts[symbol] == 1:
                raise TimeoutError('synthetic-sensitive-value-not-a-reason')
            dates = ['2026-12-07', '2026-12-08']
            if case == 'short':
                dates = dates[-1:]
            if case == 'stale':
                dates = ['2026-12-04', '2026-12-07']
            return Frame(dates), {}

        mods = {
            'market_data_utils': types.SimpleNamespace(market_session_clock=lambda *a, **k: {'expected_session':'2026-12-08'}),
            'stock_price_evidence': types.SimpleNamespace(fetch_daily_history=history, daily_change=lambda *a, **k: {}),
            'stock_exchange_calendar': types.SimpleNamespace(get_calendar=lambda *a, **k: Calendar()),
            'yfinance': types.SimpleNamespace(Ticker=lambda x:x, set_tz_cache_location=lambda x:None),
        }
        with patch.dict(sys.modules, mods), tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root/'stock-opportunity-data.json').write_text(json.dumps({'generated_at':'synthetic','companies':[
                {'symbol':s,'name':x,'market':'KR','currency':'KRW'} for s,x in symbols.items()]}))
            spec = importlib.util.spec_from_file_location('chart_research_fixture', Path(__file__).with_name('build_stock_radar_chart_cache.py'))
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            with patch.object(module.time, 'sleep', lambda _:None), patch.object(module.tempfile, 'mkdtemp', lambda **k:folder), contextlib.redirect_stdout(io.StringIO()):
                result = module.build(root, dt.datetime(2026,12,9,tzinfo=dt.timezone.utc))
            self.assertEqual(result, json.loads((root/'stock-radar-chart-data.json').read_text()))
        return {case:result['series'][symbol] for symbol,case in symbols.items()}, {case:attempts[symbol] for symbol,case in symbols.items()}, reasons

    def test_known_causes_distinguished(self):
        rows, _, reasons = self.build_fixture()
        for reason in reasons:
            self.assertEqual(rows[reason].get('error_reason'),reason)
        self.assertEqual(rows['short'].get('error_reason'),'insufficient_dated_closes')

    def test_unavailable_and_retry_preserved(self):
        rows, attempts, reasons = self.build_fixture()
        for reason in reasons+['short','unknown','unknown_multi','other']:
            self.assertEqual(rows[reason]['status'],'unavailable')
            self.assertEqual(rows[reason]['bars'],[])
            self.assertEqual(attempts[reason],1)
            self.assertEqual(rows[reason]['error'],'RuntimeError' if reason=='other' else 'ValueError')
        self.assertEqual(attempts['timeout'],2)
        self.assertEqual(rows['timeout']['first_collection_error'],'TimeoutError')
        self.assertEqual(rows['timeout']['status'],'ok')
        self.assertEqual(rows['valid']['status'],'ok')
        self.assertEqual(rows['stale']['status'],'stale')

    def test_unknown_and_non_valueerror_not_exposed(self):
        rows, _, _ = self.build_fixture()
        for reason in ['unknown','unknown_multi','other','timeout','valid','stale']:
            self.assertNotIn('error_reason',rows[reason])
        self.assertNotIn('synthetic-sensitive-value-not-a-reason',json.dumps(rows))


if __name__ == '__main__':
    unittest.main()
