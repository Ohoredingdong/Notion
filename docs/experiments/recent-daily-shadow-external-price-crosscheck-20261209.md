# External displayed daily-price cross-check of the already scored shadow cohort — 2026-12-09 KST

Research only. New evidence is external displayed OHLC corroboration/conflicts, **not new matured targets, new training, or a new model trial**. Same 20 shadows previously evaluated in `recent-daily-model-20261110-forward-20261113.md`, `recent-daily-model-20261110-forward-check-20261115.md` and `recent-daily-model-20261110-shadow-replay-20261123.md`. Do not count these again. No changes to production ledger or approval.

Pinned main 62e074786654a241624baf3bd80d84ff12c07ad7; outcome blob 6639521d9a2adf27f4dfbebc3c417b4fde5460fa; preserved full-shadow blob d053527f704921b0a7ce5c9ba7487483183f37d1; original Actions 42790476451, artifact 13750188846 retrieved again, ZIP SHA256 verified locally as f8f4592b3437a368377418d926797b519cc6bf943c238dd2ffdf6e13ff176077. Original archived shadows independently replayed in Python, preserved branch records independently replayed in JavaScript. All 20 match one stored outcome by symbol, daily, exact target start/end. Frozen probability sums, calls, and chronology passed. Both computations agree with prior report. No new recipe (cumulative one); no historical tuning or new test window.

External test: read public historical daily tables for the exact Nov 10 US / Nov 11 KR local dates, compare open/close to originally saved prices using the original shadow band. Use displayed unadjusted Close, never Adj Close or prior-close change. Label up if return > original band, down if < negative band, else flat. Display rounding tolerance 0.005001 for two-decimal quotes (not an exchange verification). Preserve both sources on disagreement; do not pick a source by model performance. This is a diagnostic of previously used dates, not selection-free new confirmation. Sources can share upstream feed; no independent official venue raw bar, trade/quote, timing receipt, or costs verified.

|Symbol|Stored open / close|External open / close|Band %|Stored label / external label|Source|Display-price agreement|
|---|---|---|---:|---|---|---|
|000660.KS|1206000 / 1277000|1206000 / 1277000|2.0751955310156878|up / up|https://www.kobidaq.com/stock/view.php?code=000660|yes|
|005380.KS|273000 / 272500|273000 / 272500|1.107628040044202|flat / flat|https://www.kobidaq.com/stock/view.php?code=005380|yes|
|005930.KS|197100 / 206000|197100 / 206000|1.5938475536445247|up / up|https://ir.gsifn.io/sample/ir_daily.html?code=005930|yes|
|035420.KS|194200 / 194300|194200 / 194300|0.9688323633072404|flat / flat|https://stockanalysis.com/quote/krx/035420/history/|yes|
|207940.KS|1473000 / 1430000|1473000 / 1430000|1.4912183953416225|down / down|https://stockanalysis.com/quote/krx/207940/history/|yes|
|403870.KQ|36500 / 40100|36500 / 40100|1.9518475244365983|up / up|https://www.kobidaq.com/stock/view.php?code=403870|yes|
|AAPL|351.3500061035156 / 348.510009765625|351.35 / 348.51|0.5783466844086389|down / down|https://stockanalysis.com/stocks/aapl/history/|yes|
|AMZN|266.2099914550781 / 270.8699951171875|266.21 / 270.87|0.9125331625785297|up / up|https://stockanalysis.com/stocks/amzn/history/|yes|
|DOCS|32.4900016784668 / 32.41999816894531|32.49 / 32.42|0.9811158235526317|flat / flat|https://stockanalysis.com/stocks/docs/history/|yes|
|EXLS|43.150001525878906 / 44.29999923706055|43.15 / 44.3|0.6319853134762252|up / up|https://stockanalysis.com/stocks/exls/history/|yes|
|FN|361.69000244140625 / 348.5199890136719|361.69 / 348.52|2.6791150230039698|down / down|https://stockanalysis.com/stocks/fn/history/|yes|
|META|637.25 / 641.3900146484375|637.98 / 641.39|0.9270901399806566|flat / flat|https://stockanalysis.com/stocks/meta/history/|no|
|MSFT|543.4099731445312 / 533.1599731445312|542.98 / 533.16|0.7856722327983259|down / down|https://stockanalysis.com/stocks/msft/history/|no|
|NVDA|173.97999572753906 / 168.88999938964844|173.97 / 168.89|1.0319205185997553|down / down|https://stockanalysis.com/stocks/nvda/history/|no|
|ON|67.51000213623047 / 69.61000061035156|67.4 / 69.61|1.5367731688213864|up / up|https://stockanalysis.com/stocks/on/history/|no|
|TSLA|370.5400085449219 / 379.7799987792969|370.85 / 379.78|1.2924770261447538|up / up|https://stockanalysis.com/stocks/tsla/history/|no|
|^GSPC|7513.08984375 / 7520.93017578125|7513.09 / 7520.93|0.4703784863945276|flat / flat|https://www.investing.com/indices/us-spx-500-historical-data|yes|
|^IXIC|25047.447265625 / 25065.875|25047.45 / 25065.87|0.6547129281206838|flat / flat|https://www.investing.com/indices/nasdaq-composite-historical-data|yes|
|^KQ11|668.47998046875 / 705.0999755859375|668.48 / 705.1|1.1938843720190744|up / up|https://snowshagal.com/market/2026-11-11/|yes|
|^KS11|5209.7099609375 / 5375.35986328125|5209.71 / 5375.36|1.275273026127254|up / up|https://snowshagal.com/market/2026-11-11/|yes|

20/20 external pairs obtained; 15/20 agree at displayed precision, 5 have different opens. NASDAQ display close 25065.87 vs stored 25065.875 is within display tolerance. Additional conflicting source: NAVER's company investor site https://www.navercorp.com/investment/stock?page=2 reports 194200 / 195500 for Nov 11, whereas StockAnalysis KRX page, https://kr.investing.com/equities/nhn-corp-historical-data and Yahoo agree with stored 194200 / 194300. Both alternatives are flat under the original 0.9688323633072404% band. Cannot infer the reason (venue/price convention/timestamp/upstream correction) without raw authoritative bars. Do not replace stored prices. Need source/venue identity and raw opening/closing observations to resolve, not arbitrary tolerance widening. All 20 class results remain identical with listed external values, and the alternate NAVER value also leaves class unchanged. This is robustness to observed price-source differences, not proof of exact execution prices.

Independent JS calculation, actual rows/predicted columns down,flat,up:
```json
{
  "candidate": {
    "stored": {
      "correct": 2,
      "cm": [
        [
          0,
          4,
          1
        ],
        [
          1,
          2,
          3
        ],
        [
          3,
          6,
          0
        ]
      ],
      "brier": 0.7840952367888614,
      "logloss": 1.2775882672695649
    },
    "external": {
      "correct": 2,
      "cm": [
        [
          0,
          4,
          1
        ],
        [
          1,
          2,
          3
        ],
        [
          3,
          6,
          0
        ]
      ],
      "brier": 0.7840952367888614,
      "logloss": 1.2775882672695649
    }
  },
  "incumbent": {
    "stored": {
      "correct": 3,
      "cm": [
        [
          0,
          3,
          2
        ],
        [
          1,
          2,
          3
        ],
        [
          0,
          8,
          1
        ]
      ],
      "brier": 0.7902938838040333,
      "logloss": 1.3010898701254852
    },
    "external": {
      "correct": 3,
      "cm": [
        [
          0,
          3,
          2
        ],
        [
          1,
          2,
          3
        ],
        [
          0,
          8,
          1
        ]
      ],
      "brier": 0.7902938838040333,
      "logloss": 1.3010898701254852
    }
  },
  "movement_then_direction": {
    "stored": {
      "correct": 6,
      "cm": [
        [
          0,
          5,
          0
        ],
        [
          0,
          6,
          0
        ],
        [
          0,
          9,
          0
        ]
      ],
      "brier": 0.7399277298673017,
      "logloss": 1.1931538341213934
    },
    "external": {
      "correct": 6,
      "cm": [
        [
          0,
          5,
          0
        ],
        [
          0,
          6,
          0
        ],
        [
          0,
          9,
          0
        ]
      ],
      "brier": 0.7399277298673017,
      "logloss": 1.1931538341213934
    }
  }
}
```
Candidate correct 2/20, wrong 18; up precision 0/4, recall 0/9; down precision 0/4, recall 0/5; 12 flat calls (2 correct); zero shadow no-call among requested 20; this is research artifact coverage, not public delivery coverage. Movement comparator 6/20 by calling flat on all 20; up/down precision undefined. Historical trial 997/2520 remains separate from this observed 2/20. All three scores unchanged across alternate displayed-price labels. Original accepted operating ledger remains separate at 423/1051, 628 wrong, 0/40 sample gates (Independent Audit 48046548389). Last actual completed prospective run 48007333680; previous bounded recovery 48021321337 not evidence of successful restoration. No new model hypothesis or fix without causal evidence; no duplicate learning, no changes to main, source prices, prior failures, criteria, strict-green, other monitor, or orders. Timing utility not proven.

Remaining: independently exchange-authenticated raw bars and venue identity, real executable quotes and human receipt, cost-adjusted paper validation, untouched later sample, and actual collection/recovery health. New evidence supports rejection of the same candidate but not promotion of any comparator. Source URLs are public retrospective tables, not immutable point-in-time snapshots. 
