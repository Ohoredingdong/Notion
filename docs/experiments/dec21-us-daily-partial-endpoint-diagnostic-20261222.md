# 2026-12-22 09:48 KST — matured US daily evidence, partial public-provider diagnostic only

Pinned main f9a2c8e7b6facb4fe5dfca88656e3b61a3949a88; 21 commits since de6aa334, no core ledger/learning changes. Source 3a988df9d32394f3d5ba80c5753d246ad3a3978a/docs/experiments/evidence/rejected-50715516412-50715802047/50715516412-stock-forecast-ledger.jsonl, earliest among four inspected retained Dec21 US daily reissues, not asserted exhaustive across all artifacts. Original IDs, probabilities, bands and dates retained; no operational append, no human receipt, no training. All 12 daily windows ended at 21:00 UTC Dec21. Public quote snapshots must be explicit closed daily or independently corroborated closing value, not earlier intraday "Close" columns. Six rows provisionally calculable; remaining six unconfirmed. ON close additionally corroborated by https://www.marketwatch.com/data-news/on-semiconductor-corp-stock-underperforms-monday-when-compared-to-competitors-e9d446f2-2ef42c75b9be ; open remains unauthenticated. Yahoo rows are same provider family as model, not independent exchange prices. NVDA weekly close 141.44 differs from MarketWatch 141.47 and daily result is intraday; not used. FN 17:36 quote not unambiguously regular-close, DOCS EXLS GSPC IXIC no verified complete endpoint pair. No pooled score extrapolation or cherry-picking; complete cohort remains 12, six provisional and six missing. Separate intraday 20:00–20:30 UTC targets from 50881666631 also matured but exact bars missing; no daily substitution. New Dec22 US targets retained from 50905018072 (12) are not mature until Dec23 06:00 KST; KR 8 daily from 50806250339 not mature until Dec22 15:30 KST. 

Two algebraically equivalent classifiers (ratio and difference times 100 vs band times open) agree on all calculable rows. These are provisional research diagnostics only, not accepted prospective or trade outcomes. 

```json
[
  {
    "symbol": "AAPL",
    "id": "f32fd5d3e5b93f00a9aa9f9ebfe798349a852376ea71b6db52e894d75f660a35",
    "issued_at": "2026-12-21T02:38:46.927354+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:29.551826+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 0.4950566781444559,
    "probabilities": {
      "down": 0.269742541760932,
      "flat": 0.2521369378325074,
      "up": 0.4781205204065606
    },
    "predicted": "up",
    "open": 336.21,
    "close": 342.01,
    "return_pct": 1.72511228101484,
    "actual_diagnostic": "up",
    "correct_diagnostic": true,
    "source": "https://finance.yahoo.com/quote/AAPL/history/",
    "official_exchange_verified": false
  },
  {
    "symbol": "AMZN",
    "id": "3ef1c7710a7b4093e596f1ecd480d5dd3739690f708efd8b86c07aca49f89904",
    "issued_at": "2026-12-21T02:38:46.931769+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:39.795848+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 0.7688724613541398,
    "probabilities": {
      "down": 0.33020090774485417,
      "flat": 0.3372126941121594,
      "up": 0.33258639814298646
    },
    "predicted": "flat",
    "open": 267.86,
    "close": 269.62,
    "return_pct": 0.6570596580303123,
    "actual_diagnostic": "flat",
    "correct_diagnostic": true,
    "source": "https://finance.yahoo.com/quote/AMZN/history/",
    "official_exchange_verified": false
  },
  {
    "symbol": "DOCS",
    "id": "0989c5844eb3e93eec8ae7d0d6947534ee518d993293e6bf8fec9736399dfc66",
    "issued_at": "2026-12-21T02:38:46.930687+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:37.069684+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 0.9230711076239095,
    "probabilities": {
      "down": 0.33387049912082123,
      "flat": 0.3822179865630463,
      "up": 0.28391151431613243
    },
    "predicted": "flat",
    "open": null,
    "close": null,
    "return_pct": null,
    "actual_diagnostic": null,
    "correct_diagnostic": null,
    "source": null,
    "official_exchange_verified": false
  },
  {
    "symbol": "EXLS",
    "id": "e215219abbe022d8d24cfa23ff21dd8ea8a5e91129ccedd7ce76cd62dc5e81ac",
    "issued_at": "2026-12-21T02:38:46.931232+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:38.232472+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 0.6320504347846184,
    "probabilities": {
      "down": 0.3172473198719789,
      "flat": 0.37393328658961633,
      "up": 0.3088193935384048
    },
    "predicted": "flat",
    "open": null,
    "close": null,
    "return_pct": null,
    "actual_diagnostic": null,
    "correct_diagnostic": null,
    "source": null,
    "official_exchange_verified": false
  },
  {
    "symbol": "FN",
    "id": "7b52b6325e04d983ed137a66db561dd9d698ab256f7d6073e01b4236094123bd",
    "issued_at": "2026-12-21T02:38:46.930156+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:35.665151+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 2.5459689154508083,
    "probabilities": {
      "down": 0.27260433107792303,
      "flat": 0.4540226915507906,
      "up": 0.27337297737128635
    },
    "predicted": "flat",
    "open": null,
    "close": null,
    "return_pct": null,
    "actual_diagnostic": null,
    "correct_diagnostic": null,
    "source": null,
    "official_exchange_verified": false
  },
  {
    "symbol": "META",
    "id": "74d1df9794eaa3f4a1f282b2b7a3a2bdfbdb4153fc77fa3e253423fc602ba587",
    "issued_at": "2026-12-21T02:38:46.932847+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:42.737328+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 1.0922403290119058,
    "probabilities": {
      "down": 0.2455172805327084,
      "flat": 0.4491366649711279,
      "up": 0.3053460544961638
    },
    "predicted": "flat",
    "open": 725.08,
    "close": 722.49,
    "return_pct": -0.3572019639212276,
    "actual_diagnostic": "flat",
    "correct_diagnostic": true,
    "source": "https://finance.yahoo.com/quote/META/history/",
    "official_exchange_verified": false
  },
  {
    "symbol": "MSFT",
    "id": "dcb23dcd530f6147268791298af7f24c17570ac1ade8c3b60a2cc029372348c4",
    "issued_at": "2026-12-21T02:38:46.928393+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:31.644171+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 0.8397404288038212,
    "probabilities": {
      "down": 0.3468917767480835,
      "flat": 0.3168775704939994,
      "up": 0.3362306527579171
    },
    "predicted": "down",
    "open": 460.44,
    "close": 458.76,
    "return_pct": -0.3648683867604863,
    "actual_diagnostic": "flat",
    "correct_diagnostic": false,
    "source": "https://finance.yahoo.com/quote/MSFT/history/?d=1204",
    "official_exchange_verified": false
  },
  {
    "symbol": "NVDA",
    "id": "c9a065c4aa6db51daebe9eed6953195b0195ca60fcee698d7363163e135a8bdd",
    "issued_at": "2026-12-21T02:38:46.929050+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:32.794834+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 3.097561190606107,
    "probabilities": {
      "down": 0.22657751544724022,
      "flat": 0.5877843031596698,
      "up": 0.18563818139308996
    },
    "predicted": "flat",
    "open": null,
    "close": null,
    "return_pct": null,
    "actual_diagnostic": null,
    "correct_diagnostic": null,
    "source": null,
    "official_exchange_verified": false
  },
  {
    "symbol": "ON",
    "id": "0d3e92a5f7bc3bd8bfb5937a0f7fda218e6b94fe10de23a1cde422b3f64e381d",
    "issued_at": "2026-12-21T02:38:46.929601+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:34.271654+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 1.8910706938856887,
    "probabilities": {
      "down": 0.3849449258002558,
      "flat": 0.41902400768729,
      "up": 0.19603106651245425
    },
    "predicted": "flat",
    "open": 71.28,
    "close": 71.07,
    "return_pct": -0.294612794612803,
    "actual_diagnostic": "flat",
    "correct_diagnostic": true,
    "source": "https://www.investing.com/equities/on-semiconductor-historical-data",
    "official_exchange_verified": false
  },
  {
    "symbol": "TSLA",
    "id": "a870c32fd87f2feab5f2934f4ed370acb5e21bd6047c928456300c2ee5e0ed89",
    "issued_at": "2026-12-21T02:38:46.932319+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:41.584239+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 1.606779937233148,
    "probabilities": {
      "down": 0.2937889202805182,
      "flat": 0.4598260818077748,
      "up": 0.24638499791170718
    },
    "predicted": "flat",
    "open": 401.52,
    "close": 391.54,
    "return_pct": -2.4855548914126224,
    "actual_diagnostic": "down",
    "correct_diagnostic": false,
    "source": "https://finance.yahoo.com/quote/TSLA/history/?.tsrc=fin-srch&p=TSLA",
    "official_exchange_verified": false
  },
  {
    "symbol": "^GSPC",
    "id": "708c83e4051b06ebc1e8e2363b2e0374dc20b62b8fa6f2fd21dd7078ec35c336",
    "issued_at": "2026-12-21T02:38:46.924549+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:21.737711+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 0.6476329556841407,
    "probabilities": {
      "down": 0.28107033122874153,
      "flat": 0.3365958220971745,
      "up": 0.3823338466740839
    },
    "predicted": "up",
    "open": null,
    "close": null,
    "return_pct": null,
    "actual_diagnostic": null,
    "correct_diagnostic": null,
    "source": null,
    "official_exchange_verified": false
  },
  {
    "symbol": "^IXIC",
    "id": "52d5be3c0ec87ba82ce3940c0de0696c0768b73bb829e191a96a687aefbc03b1",
    "issued_at": "2026-12-21T02:38:46.925147+00:00",
    "observed_until": "2026-12-18T21:00:00+00:00",
    "received_at": "2026-12-21T02:38:23.001987+00:00",
    "target": {
      "start": "2026-12-21T14:30:00+00:00",
      "end": "2026-12-21T21:00:00+00:00"
    },
    "band": 0.8758506307954729,
    "probabilities": {
      "down": 0.30626833540506,
      "flat": 0.3941948894889364,
      "up": 0.29953677510600357
    },
    "predicted": "flat",
    "open": null,
    "close": null,
    "return_pct": null,
    "actual_diagnostic": null,
    "correct_diagnostic": null,
    "source": null,
    "official_exchange_verified": false
  }
]
```

Latest independent audit 50878832645: 423/1051, 0/40 minimum group gate; latest publication 50905018072 rejected despite staged 434/1071, 20 repeated outcomes not newly credited; latest accuracy audit 50922964894 failed Invalid stored daily price series. Retention 50929275541 succeeded. Chart still 107 ok, 1 unavailable. External KRX-labelled vendor observations for 471800 Dec21 O/H/L/C 25500/25900/23700/25000 consistent, regular 1,376,642 volume vs later 1,379,714; see https://stock.mk.co.kr/price/chart/KR7471800003 and https://alphasquare.co.kr/home/stock-information?code=471800. No certified raw exchange data or upstream traceback, no safe root-cause code fix. No new model hypothesis, no promotion, no duplicate learning. Next eligible evidence: authenticated exact endpoints and unseen future targets. Existing gates, original forecasts and mistakes remain unchanged.