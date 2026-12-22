# KR daily frozen cohort: first post-close endpoint diagnostic — 2026-12-22 06:48 UTC

Pinned main 2e0d401b772f9fae6c271ec5198d7240b63f6373; existing retention branch base c3c0caa3b69fc4a820c3323af0b8734ad65969ba. This is a research-only partial public-price corroboration, not a new model trial, production score, exchange-authenticated audit, or user receipt. Read acceptance, specialists, bounded-autopilot, PR146/147 and their recipe/results. 2,520 historical targets and the old 20 shadow targets remain used; no repeat tuning.

## Frozen evidence and independent check

Downloaded original Actions 50806250339 artifact 17440360989 and Actions 50970038409 artifact 17510022081. Python SHA-256 matched both GitHub digests (0589c0035114a6d4a16e5bf68fb2b709edc557761cc979b3c0234d0f47538974 and e574b558a112806d97b39156b5314ce9e20e5522c5f3ee4e8266eeb39ba3fa8e); ZIP CRC checks passed. Earlier append SHA256 87f781726e8d494d99e67d80c0e99584b56fd98d28b61998210a8deff31a0b9f matches existing manifest. All 1,226 baseline ledger rows identical between the two archives. The later 20 staged outcomes are repeat IDs, not 20 new answers. New 8 KR intraday rows from 50970038409 have no matching outcome in its original archive; precise 13:25–13:55 / 13:30–14:00 KST bars remain unavailable; US 12 daily rows are reissues for December 22 US regular session, still future at this cutoff. No cross-mode pooling.

The earlier eight KR daily frozen calls were issued December 21 13:02:57 UTC, target December 22 00:00–06:30 UTC, all before target start. Python Decimal endpoint calculation independently matched JavaScript readback of the original retained append; original probabilities, timing and bands unchanged. The following table accounts for all eight, not just favorable cases. Prices for four are public reported endpoints only. Four have no exact final close established; do not infer from rounded change percentages or use intraday quotes.

| Symbol | Original call | Band % | Reported open | Reported close | Open-close % | Provisional label | Status |
|---|---|---:|---:|---:|---:|---|---|
| 000660.KS | flat | 1.776386 | 1228000 | 1182000 | -3.745928 | down | public endpoint diagnostic; missed down |
| 005380.KS | down | 1.613831 | unknown | unknown | — | unconfirmed | exact final pair missing |
| 005930.KS | flat | 1.445010 | 183900 | 178900 | -2.718869 | down | public endpoint diagnostic; missed down |
| 035420.KS | flat | 0.822911 | unknown | unknown | — | unconfirmed | exact final pair missing |
| 207940.KS | flat | 0.967337 | unknown | unknown | — | unconfirmed | exact final pair missing |
| 403870.KQ | down | 1.613406 | unknown | unknown | — | unconfirmed | exact final pair missing |
| ^KQ11 | flat | 1.061596 | 759.56 | 744.27 | -2.013008 | down | public endpoint diagnostic; missed down |
| ^KS11 | flat | 1.168509 | 5261.63 | 5173.41 | -1.676667 | down | public endpoint diagnostic; missed down |

Full requested cohort: 8 mature daily targets; 6 flat calls, 2 down, 0 up; 4 direction-uncertain (not withheld or removed); 4 public endpoint pairs yield four provisional down misses, no accepted new outcome. Do not calculate or advertise whole-cohort accuracy, recall, precision, Brier, improvement, or 100% from this incomplete non-exchange-verified subset. Up precision undefined (no up calls); down precision and both recall rates for whole cohort unresolved. No selection or learning based on this partial evidence. No human receipt or executable quotes/cost/risk evidence.

## Timestamped public endpoint evidence (not exchange originals)
- Both indices open 5261.63/759.56, 09:01 KST: https://www.fnnews.com/news/202612220854254026 ; also https://www.newspim.com/news/view/20261222000320 . Both close 5173.41/744.27, 15:34 KST: https://www.yna.co.kr/view/AKR20261222137700008 ; 15:31 KST https://www.ajunews.com/view/20261222151836680 and 15:42 https://www.blockmedia.co.kr/archives/1182264 .
- SK Hynix opening 1,228,000 as of 10:20 KST: https://stock.mk.co.kr/price/chart/KR7000660001?type=daily ; morning delayed table also shows same opening: https://www.investing.com/equities/sk-hynix-inc-historical-data . Samsung opening 183,900 as of 11:40 KST: https://upload.tradingforaliving.co.kr/stocks/KR/005930 ; both actual closing prices 1,182,000 / 178,900 reported 15:42 by https://www.blockmedia.co.kr/archives/1182264 . Do not use interim historical-table “close” values 1,199,000 / 180,700.
- Hyundai opening 317,000: https://finance.tradingforaliving.co.kr/stocks/KR/005380 ; NAVER opening 155,200: https://alphasquare.co.kr/home/stock-summary?code=035420 ; Samsung Biologics provisional opening 1,371,000: https://kr.investing.com/equities/samsung-biologics-co-ltd-historical-data ; HPSP opening 43,900: https://alphasquare.co.kr/home/stock-summary?code=403870 . None of these four exact final endpoint pairs is established at this cutoff. No inferred closes from rounded percentage change. Source timestamps/scope retained; exact official KRX session endpoints and quote records required for independent accepted scoring.

## Continuing publication blocker
Main comparison since de6aa3340390609ad7626bccf8f367248703409d: 51 commits, no core forecast/learning/evidence file change. Latest core files remain generated December 8. Actions 50970038409 passed staged research (40 collected, 20 predictions, 20 learning updates) and UI, failed atomic publication with Invalid stored daily price series; independent 50970382953 skipped; bounded recovery 50970383005 successful controller execution only; 50992880900 latest accuracy audit failed same error. Main chart generated 03:20:50 UTC on Dec22 (before KR close), 108 entries, 107 ok / 1 unavailable, 471800 has bars=[] and ValueError. Its upstream root cause not established. Fresh public 471800 search: https://alphasquare.co.kr/home/stock-summary?code=471800 shows December 21 OHLC 25500/25900/23700/25000 and volume 1379714; https://stock.mk.co.kr/price/foreigner/KR7471800003 reports volume 1376642, https://markets.hankyung.com/stock/471800/short-stock-selling 1377122. Dec22 quotations found are intraday, no final replacement. Do not weaken audit, inject prices or rerun prior failed collection tests. Source/receipt/quote rights remain missing. No code change, new model hypothesis, promotion, or duplicate learning. Operating score remains 423/1051 (40.2474%); rejected staged score 434/1071 not promoted; same 20 repeated outcomes not new training credit. No usefulness approval or alert.

Machine-readable readback (derived research-only; exact original records stay preserved):
```json
[
  {
    "symbol": "000660.KS",
    "id": "88d6d48b9fa26073a3cea8a57ae01c2125e518684edc63ac01ccae9baf3444ce",
    "band": 1.776386112992088,
    "call": "flat",
    "probabilities": {
      "down": 0.31392320779240795,
      "flat": 0.37816925477093305,
      "up": 0.30790753743665905
    },
    "open": 1228000,
    "close": 1182000,
    "ret": -3.745928338762215,
    "label": "down",
    "brier": 0.7085204016701699
  },
  {
    "symbol": "005380.KS",
    "id": "9ac1314b1ae5063e4641c2bfd19e684762a9741654b85b337e4cc7a7d720b625",
    "band": 1.613831100297428,
    "call": "down",
    "probabilities": {
      "down": 0.5007322182599937,
      "flat": 0.3471752774711447,
      "up": 0.15209250426886167
    },
    "open": null,
    "close": null,
    "ret": null,
    "label": null,
    "brier": null
  },
  {
    "symbol": "005930.KS",
    "id": "30c3e90e06eae9d5a8380c280f3717dbca482a50d01d602240859a171738fdf8",
    "band": 1.4450095348452716,
    "call": "flat",
    "probabilities": {
      "down": 0.337284616149433,
      "flat": 0.47950625403946073,
      "up": 0.18320912981110613
    },
    "open": 183900,
    "close": 178900,
    "ret": -2.718868950516585,
    "label": "down",
    "brier": 0.702683512901303
  },
  {
    "symbol": "035420.KS",
    "id": "286cdfbac93fa3194756b961996b80bebcf1f8aa8923dec6db7f977bf1a8eacd",
    "band": 0.8229109500452086,
    "call": "flat",
    "probabilities": {
      "down": 0.34697076869913934,
      "flat": 0.3788844978959427,
      "up": 0.2741447334049181
    },
    "open": null,
    "close": null,
    "ret": null,
    "label": null,
    "brier": null
  },
  {
    "symbol": "207940.KS",
    "id": "a629cb423bf61f83f8a9fe8298767300940996b4a3124599e0bc6689993b80c5",
    "band": 0.9673371060046837,
    "call": "flat",
    "probabilities": {
      "down": 0.15708065713782385,
      "flat": 0.6077165422726514,
      "up": 0.23520280058952475
    },
    "open": null,
    "close": null,
    "ret": null,
    "label": null,
    "brier": null
  },
  {
    "symbol": "403870.KQ",
    "id": "750046a1c3096d5c363639ee41201b5210fae8ed3e92552889f7706f23425269",
    "band": 1.61340566644352,
    "call": "down",
    "probabilities": {
      "down": 0.35209054956461766,
      "flat": 0.33777992104177257,
      "up": 0.3101295293936098
    },
    "open": null,
    "close": null,
    "ret": null,
    "label": null,
    "brier": null
  },
  {
    "symbol": "^KQ11",
    "id": "f3c01643e08b00b371282d6f2a400a0373338dfd70a259405c265a170e5aea26",
    "band": 1.0615962434164288,
    "call": "flat",
    "probabilities": {
      "down": 0.1887416376359227,
      "flat": 0.6020742518223609,
      "up": 0.2091841105417165
    },
    "open": 759.56,
    "close": 744.27,
    "ret": -2.0130075306756496,
    "label": "down",
    "brier": 1.0643915273162292
  },
  {
    "symbol": "^KS11",
    "id": "e096e94c714e872f403d5268f35340c821a5db10dd81fee3aa76f5ac48f2f1d2",
    "band": 1.1685089030085913,
    "call": "flat",
    "probabilities": {
      "down": 0.27176175014582604,
      "flat": 0.5402107966975627,
      "up": 0.18802745315661118
    },
    "open": 5261.63,
    "close": 5173.41,
    "ret": -1.6766667363535683,
    "label": "down",
    "brier": 0.8575129765598474
  }
]
```
