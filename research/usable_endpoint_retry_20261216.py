"""Research-only synthetic proof. No network, writes, production import or publication.
Run from repository root: python research/usable_endpoint_retry_20261216.py
Frozen source excerpts: 0c9bc571ab2c0748709b9cb6558e55f01ba7bafc. Calendar, finite and ObservedBars are fixture stubs.
"""
import math, inspect
from datetime import date, datetime, timedelta, timezone
from types import SimpleNamespace
import pandas as pd
UTC=timezone.utc
LOOKBACK_DAYS = {'1y': 370, '6mo': 190, '3mo': 100}
INDEX_EXCHANGES = {'^KS11': {'KSC'}, '^KQ11': {'KOE'},
                   '^GSPC': {'SNP'}, '^IXIC': {'NIM', 'NAS'}}
US_EXCHANGES = {'NMS', 'NGM', 'NCM', 'NAS', 'NASDAQ', 'NASDAQGS',
                'NASDAQGM', 'NASDAQCM', 'NYQ', 'NYSE', 'ASE', 'AMEX',
                'NYSEAMERICAN', 'PCX', 'NYSEARCA', 'BTS', 'BATS', 'CBOE'}


class ObservedBars(list):
    def __init__(self, rows, source):
        super().__init__(rows)
        self.source_evidence=source
def num(x):
    if isinstance(x,bool):return None
    try:
        n=float(x)
        return n if math.isfinite(n) else None
    except (ValueError,TypeError):return None

def bars_from(df,session,source_evidence=None):
    rows=[]
    if df is None or df.empty:return ObservedBars(rows,source_evidence)
    for stamp,r in df.iterrows():
        date=stamp.date().isoformat()
        if date>session['date']:continue
        values={k.lower():num(r.get(k)) for k in ('Open','High','Low','Close','Volume')}
        if any(values[k] is None for k in values) or values['close']<=0 or values['volume']<0:continue
        if values['high']<max(values['open'],values['close']) or values['low']>min(values['open'],values['close']):continue
        rows.append({'date':date,**values,'split':num(r.get('Stock Splits')) or 0})
    rows=sorted(rows,key=lambda r:r['date'])
    endpoint=(source_evidence or {}).get('latest_completed_session')
    # The provider close proof can include a last row rejected by OHLCV checks.
    # Never attach that later endpoint to an older quote/technical window.
    # Preserve the proof unchanged and withhold numeric output until recollected.
    if endpoint and (not rows or rows[-1]['date']!=endpoint):
        return ObservedBars([],source_evidence)
    return ObservedBars(rows,source_evidence)

def response_identity(metadata, symbol, market, currency, instrument_type=None):
    """Fail closed on a wrong issuer/market/currency in the actual price reply."""
    fields = ('symbol', 'exchangeName', 'exchangeTimezoneName', 'currency', 'instrumentType')
    observed = {key: (metadata or {}).get(key) for key in fields}
    kind = instrument_type or ('INDEX' if symbol in INDEX_EXCHANGES else
                               'CURRENCY' if market == 'FX' else 'EQUITY')
    if observed['symbol'] != symbol:
        raise ValueError('provider_history_symbol_mismatch')
    if observed['instrumentType'] != kind:
        raise ValueError('provider_history_instrument_mismatch')
    if not currency or observed['currency'] != currency:
        raise ValueError('provider_history_currency_mismatch')
    zones = {'KR': {'Asia/Seoul'}, 'US': {'America/New_York'},
             'FX': {'Europe/London', 'UTC', 'Etc/UTC'}}
    if observed['exchangeTimezoneName'] not in zones.get(market, set()):
        raise ValueError('provider_history_timezone_mismatch')
    if symbol in INDEX_EXCHANGES:
        exchanges = INDEX_EXCHANGES[symbol]
    elif market == 'KR':
        exchanges = {'KOE', 'KOSDAQ'} if symbol.endswith('.KQ') else {'KSC', 'KOSPI'}
    elif market == 'US':
        exchanges = US_EXCHANGES
    else:
        exchanges = {'CCY'}
    if str(observed['exchangeName']).upper() not in exchanges:
        raise ValueError('provider_history_exchange_mismatch')
    return {'source_identity_verified': True, 'provider_symbol': symbol,
            'market': market, 'currency': currency, 'source_metadata': observed}


def _latest_close(frame, cutoff, calendar):
    latest = None
    if frame is None:
        return None
    for stamp, row in frame.iterrows():
        day = session_date(stamp)
        value = finite(row.get('Close'))
        if value is not None and value > 0 and day <= cutoff and (calendar is None or calendar.is_session(day)):
            latest = max(latest or day, day)
    return latest


def fetch_daily_history(ticker, symbol, market, expected_session, *, currency=None,
                        period='1y', calendar=None, instrument_type=None):
    """Fetch once; only a stale valid reply gets one absolute-window retry.

    A second fetch cannot make old bars current by changing a timestamp.  If it
    fails or returns older data, the first verified historical reply is retained
    with its original observed session and a recorded failed retry.
    """
    if period not in LOOKBACK_DAYS:
        raise ValueError('unsupported_bounded_history_period')
    date.fromisoformat(expected_session)
    currency = currency or ('KRW' if market == 'KR' else 'USD' if market == 'US' else None)
    cal = calendar
    if market in ('KR', 'US') and cal is None:
        cal = exchange_calendar(market, int(expected_session[:4]))
    common = {'interval': '1d', 'auto_adjust': False, 'actions': True,
              'repair': False, 'prepost': False, 'timeout': 12, 'raise_errors': True}
    attempts = []

    def request(window):
        frame = ticker.history(**common, **window)
        # Accessing the cached metadata does not perform a second HTTP request.
        metadata = dict(getattr(getattr(ticker, '_price_history', None), '_history_metadata', None) or {})
        identity = response_identity(metadata, symbol, market, currency, instrument_type)
        last = _latest_close(frame, expected_session, cal)
        attempts.append({'request': window, 'received_at': datetime.now(UTC).isoformat(),
                         'latest_completed_session': last, 'status': 'verified_response'})
        return frame, identity, last

    frame, identity, last = request({'period': period})
    selected_attempt = 1
    if last != expected_session:
        end = date.fromisoformat(expected_session) + timedelta(days=1)
        window = {'start': (end - timedelta(days=LOOKBACK_DAYS[period])).isoformat(), 'end': end.isoformat()}
        try:
            retry_frame, retry_identity, retry_last = request(window)
            if retry_last is not None and (last is None or retry_last >= last):
                frame, identity, last = retry_frame, retry_identity, retry_last
                selected_attempt = 2
        except Exception as exc:
            attempts.append({'request': window, 'received_at': datetime.now(UTC).isoformat(),
                             'status': 'failed', 'error': type(exc).__name__ + ': ' + str(exc)[:140]})
    return frame, {**identity, 'expected_session': expected_session,
                   'latest_completed_session': last, 'selected_attempt': selected_attempt,
                   'collection_attempts': len(attempts), 'stale_retry_attempted': len(attempts) > 1,
                   'attempts': attempts, 'basis': 'provider_close_auto_adjust_false'}


# Temporary candidate; not wired into production.
source=inspect.getsource(fetch_daily_history)
source=source.replace('def fetch_daily_history(', 'def research_fetch_daily_history(')
source=source.replace('    if last != expected_session:\n','    unusable = last == expected_session and not bars_from(frame, {"date": expected_session}, {"latest_completed_session": last})\n    if last != expected_session or unusable:\n')
source=source.replace('            if retry_last is not None and (last is None or retry_last >= last):','            if (retry_last is not None and (last is None or retry_last >= last)\n                and (not unusable or (retry_last == expected_session and bars_from(retry_frame, {"date": expected_session}, {"latest_completed_session": retry_last})))):')
exec(source)
finite=num
session_date=lambda stamp:stamp.date().isoformat()
D='2026-12-15';P='2026-12-14'
class Calendar:
    def is_session(self,d): return d in (D,P)
class Ticker:
    def __init__(self,replies):
        self.replies=replies;self.calls=[];self._price_history=SimpleNamespace()
    def history(self,**window):
        self.calls.append(window);reply=self.replies[len(self.calls)-1]
        if isinstance(reply,Exception):raise reply
        frame,symbol=reply
        self._price_history._history_metadata={'symbol':symbol,'exchangeName':'NMS','exchangeTimezoneName':'America/New_York','currency':'USD','instrumentType':'EQUITY'}
        return frame
def frame():
    return pd.DataFrame({'Open':[8.,8.],'High':[9.,9.],'Low':[7.,7.],'Close':[8.,8.],'Volume':[100.,100.]},index=pd.to_datetime([P,D]))
healthy=frame();stale=healthy.iloc[:1].copy();n=0
for field,v in [('Open',float('nan')),('Volume',-1),('High',7.5),('Low',8.5)]:
    bad=frame();bad.loc[pd.Timestamp(D),field]=v;original=bad.copy(deep=True)
    for name,retry,expect in [('valid',(healthy,'AGNC'),True),('malformed',(bad,'AGNC'),False),('wrong_identity',(healthy,'OTHER'),False),('stale',(stale,'AGNC'),False),('exception',RuntimeError('fixture'),False)]:
        t=Ticker([(bad,'AGNC'),retry]);f,p=fetch_daily_history(t,'AGNC','US',D,calendar=Calendar())
        assert len(t.calls)==1 and not bars_from(f,{'date':D},p) and p['selected_attempt']==1
        t=Ticker([(bad,'AGNC'),retry]);f,p=research_fetch_daily_history(t,'AGNC','US',D,calendar=Calendar())
        assert len(t.calls)==2 and bool(bars_from(f,{'date':D},p))==expect
        assert f is (healthy if expect else bad) and p['selected_attempt']==(2 if expect else 1)
        assert p['source_metadata']['symbol']=='AGNC' and p['latest_completed_session']==D and p['collection_attempts']==2
        pd.testing.assert_frame_equal(bad,original);n+=1
for fn in [fetch_daily_history,research_fetch_daily_history]:
    t=Ticker([(healthy,'AGNC')]);f,p=fn(t,'AGNC','US',D,calendar=Calendar())
    assert len(t.calls)==1 and f is healthy and p['selected_attempt']==1
print(f'PASS: {n} malformed endpoint comparisons, 4 valid retry acceptances, 16 withholdings, healthy unchanged for both. Synthetic only.')
