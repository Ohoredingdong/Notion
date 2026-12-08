"""Display-only dated closing-price cache; never modifies decisions or approvals."""
from __future__ import annotations
import datetime as dt
import json, math, re, tempfile, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from zoneinfo import ZoneInfo
from market_data_utils import market_session_clock
from stock_price_evidence import fetch_daily_history, daily_change
UTC=dt.timezone.utc
INDEX=[('^KS11','코스피','KR','KRW'),('^KQ11','코스닥','KR','KRW'),('^IXIC','나스닥','US','USD'),('^GSPC','S&P 500','US','USD')]
def build(root=Path('.'), now=None):
    try:
        from .stock_exchange_calendar import get_calendar
    except ImportError:
        from stock_exchange_calendar import get_calendar
    import yfinance as yf
    now=now or dt.datetime.now(UTC)
    raw=json.loads((root/'stock-opportunity-data.json').read_text())
    yf.set_tz_cache_location(tempfile.mkdtemp(prefix='radar-display-'))
    calendars={m:get_calendar(n,start=f'{now.year-1}-01-01',end=f'{now.year+1}-12-31') for m,n in [('KR','XKRX'),('US','XNYS')]}
    cutoff={}
    for market,cal in calendars.items():
        cutoff[market]=market_session_clock(market,now,calendar=cal)['expected_session']
    specs=[dict(symbol=s,name=n,market=m,currency=c,provider=s) for s,n,m,c in INDEX]
    specs += [dict(symbol=str(r['symbol']),name=r['name'],market=r['market'],currency=r.get('currency'),provider=r.get('source_symbol') or r['symbol']) for r in raw['companies'] if r.get('market') in calendars]
    specs=list({r['symbol']:r for r in specs}.values())
    def collect(r):
        if not re.fullmatch(r'[A-Za-z0-9.^=-]{1,24}',r['provider']):return r['symbol'],{**r,'status':'unavailable','bars':[],'error':'invalid_provider_symbol'}
        try:
            frame,price_source=fetch_daily_history(yf.Ticker(r['provider']),r['provider'],r['market'],cutoff[r['market']],currency=r['currency'],period='6mo',calendar=calendars[r['market']])
            bars=[];events=[]
            for stamp,row in frame.iterrows():
                date=stamp.date().isoformat();close=float(row.get('Close',float('nan')))
                if date>cutoff[r['market']] or not math.isfinite(close) or close<=0:continue
                if not calendars[r['market']].is_session(date):continue
                volume=float(row.get('Volume',0))
                bars.append({'date':date,'close':close,'volume':volume if math.isfinite(volume) else None})
                split=float(row.get('Stock Splits',0) or 0)
                if math.isfinite(split) and split:events.append({'date':date,'split':split})
            bars=sorted({b['date']:b for b in bars}.values(),key=lambda b:b['date'])
            if len(bars)<2:raise ValueError('insufficient_dated_closes')
            split_by={event['date']:event['split'] for event in events}
            change=daily_change([{**b,'split':split_by.get(b['date'],0)} for b in bars],r['market'],r['provider'],r['currency'],price_source,calendar=calendars[r['market']])
            return r['symbol'],{**r,'status':'ok' if bars[-1]['date']==cutoff[r['market']] else 'stale','collected_at':dt.datetime.now(UTC).isoformat(),'price_session':bars[-1]['date'],'expected_session':cutoff[r['market']],'source_url':'https://finance.yahoo.com/quote/'+r['provider'],'bars':bars,'corporate_actions':events,'price_source':price_source,'daily_change':change}
        except Exception as e:
            failure={**r,'status':'unavailable','bars':[],'error':type(e).__name__}
            # Retain only static internal reason codes, never arbitrary provider text.
            safe_reasons={'insufficient_dated_closes','unsupported_bounded_history_period',
                          'provider_history_symbol_mismatch','provider_history_instrument_mismatch',
                          'provider_history_currency_mismatch','provider_history_timezone_mismatch',
                          'provider_history_exchange_mismatch'}
            if type(e) is ValueError and len(e.args)==1 and type(e.args[0]) is str and e.args[0] in safe_reasons:
                failure['error_reason']=e.args[0]
            return r['symbol'],failure
    series={}
    with ThreadPoolExecutor(max_workers=3) as pool:
        for f in as_completed([pool.submit(collect,r) for r in specs]):
            k,v=f.result();series[k]=v
    # Concurrent first access may fail while yfinance opens its SQLite cache.
    # Retry only transient failures once, sequentially, with a new actual fetch.
    # Empty/invalid data stays unavailable; an old cached quote is never substituted.
    transient={'OperationalError','Timeout','TimeoutError','ConnectionError','ReadTimeout'}
    for spec in specs:
        previous=series[spec['symbol']]
        if previous.get('status')=='unavailable' and previous.get('error') in transient:
            time.sleep(.5)
            key,value=collect(spec)
            value['collection_attempts']=2
            value['first_collection_error']=previous['error']
            series[key]=value
    payload={'version':'radar-display-closes-1.1','generated_at':dt.datetime.now(UTC).isoformat(),'source_generated_at':raw['generated_at'],'source':'Yahoo Finance via yfinance; unofficial delayed data','basis':'제공처 Close · 완료 정규장 일봉 · 배당 재투자·환율 반영 없음; 1일 등락률은 거래소 직전 세션이 실제 확보된 경우만','calendar_cutoff':cutoff,'counts':{k:sum(v['status']==k for v in series.values()) for k in ['ok','stale','unavailable']},'series':series,'orders_enabled':False,'used_for_investment_approval':False}
    (root/'stock-radar-chart-data.json').write_text(json.dumps(payload,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n')
    print(json.dumps({'chart_cache':payload['counts'],'cutoff':cutoff},ensure_ascii=False))
    return payload
if __name__=='__main__':build()

