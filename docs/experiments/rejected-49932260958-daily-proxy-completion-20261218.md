# Rejected 49932260958 — two remaining daily proxy labels, 2026-12-18 KST

Cutoff 2026-12-17T22:48:20Z. Main 2a26fc1897323d30ec285321b3f753e4c0e5c801. Append-only continuation of ba29685423697cfe4be446f7335deb1ac6a9ef23/docs/experiments/rejected-49932260958-daily-proxy-20261218.md (blob 0028f7dd558a4d8453e93d17e9ebc464ad0b282f); pre-target projection 16e6023757491fc3c6d5e356976651d83f101940 (blob e3bed47f1b06f5485ed20678560cce13eb183c40). The original 16 proxy results are retained, not counted again as new evidence. Two previously unknown index targets now have same-provider daily open and explicitly closed quote, corroborated on close by AP https://apnews.com/article/b2472dc7c7411c261a8b7c7834f58d33 . Reuters earlier reported differing final values (https://www.reuters.com/business/wall-st-futures-rise-chips-extend-rally-micron-results-awaited-2026-12-17/); retain conflict, do not combine different providers' open and close. Official Nasdaq page still shows stale intraday data. Yahoo is also original forecast provider, so this is independent arithmetic with public price proxies, NOT independent exchange authentication. Neither row is a trade quote or proof of user delivery.

Frozen 2026-12-17 US regular session 14:30–21:00 UTC, original band and probability vectors unchanged. Re-read original projection, verify row IDs, issue/receipt/band, all 108 normalized vectors and argmax calls against prior record. Recompute all 18 labels with floating-point division and exact decimal BigInt cross-products: 0 discrepancies. No change to prior 16 labels. Recompute full same-cohort confusion matrices and scores below. Research-only: 18/18 proxy coverage, 0/18 authenticated or user-received; original 18/40 provision, 22/40 no-call, 0/40 verified public. Two correlated sessions, no independent holdout or model selection.

```json
{
  "new_rows": [
    {
      "symbol": "^GSPC",
      "id": "48d7c28040308fda8e3855a75002214e6aaa240fd30f41571fbec08ed086dde4",
      "band": "0.6029758442392681",
      "received": "23:32:22.701830",
      "issued": "23:32:50.241562",
      "actual": "up",
      "ret": 2.000291972044388,
      "calls": [
        "up",
        "flat",
        "up",
        "up",
        "up",
        "up"
      ],
      "source": "https://finance.yahoo.com/quote/%5EGSPC/history/?p=%5Egspc",
      "open": "7055.47",
      "close": "7196.60",
      "probs": [
        [
          0.3189283700094939,
          0.21870968111720196,
          0.4623619488733041
        ],
        [
          0.27125506072874495,
          0.3738191632928475,
          0.3549257759784076
        ],
        [
          0.2898883628364452,
          0.3182622391479573,
          0.3918493980155975
        ],
        [
          0.32350377621015225,
          0.3238968044991672,
          0.35259941929068056
        ],
        [
          0.36025770256593076,
          0.24096103476406897,
          0.39878126267000025
        ],
        [
          0.33838421505516164,
          0.2348987570232826,
          0.4267170279215558
        ]
      ],
      "source_close_display": "16:17:32 EST",
      "prior_actual": null,
      "raw_row_sha256": "fd8ecdcd091a7b19e2e9ec761d343e2518ea6c520cd2daa76eff540e0afe858a"
    },
    {
      "symbol": "^IXIC",
      "id": "c24321463d2a63af1c9be60c12448774c571d1adab25c2c2d2fd4947160b3e68",
      "band": "0.821936024089002",
      "received": "23:32:25.011053",
      "issued": "23:32:50.242485",
      "actual": "up",
      "ret": 2.257264315911489,
      "calls": [
        "up",
        "up",
        "flat",
        "flat",
        "down",
        "up"
      ],
      "source": "https://au.finance.yahoo.com/quote/%5EIXIC/history/",
      "open": "23881.12",
      "close": "24420.18",
      "probs": [
        [
          0.3041234845079359,
          0.3354823945793244,
          0.3603941209127397
        ],
        [
          0.2968960863697706,
          0.3427800269905533,
          0.3603238866396761
        ],
        [
          0.24041269901131504,
          0.450283396776692,
          0.30930390421199294
        ],
        [
          0.30492954087497626,
          0.3916407044941877,
          0.3034297546308361
        ],
        [
          0.34355500002030004,
          0.3261436760757353,
          0.3303013239039647
        ],
        [
          0.33540217842087133,
          0.3110876628504859,
          0.3535101587286427
        ]
      ],
      "source_close_display": "16:42:23 EST",
      "prior_actual": null,
      "raw_row_sha256": "3b55fda6dd86e81758ae67a4fd1290c7270fa3e25b549d2dd6ee616765e83b56"
    }
  ],
  "scores": [
    {
      "name": "incumbent",
      "n": 18,
      "correct": 8,
      "incorrect": 10,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          0,
          5,
          2
        ],
        [
          1,
          6,
          3
        ]
      ],
      "directions": [
        {
          "d": "down",
          "actual": 1,
          "calls": 1,
          "hits": 0,
          "missed": 1,
          "false_calls": 1,
          "recall": 0,
          "precision": 0
        },
        {
          "d": "flat",
          "actual": 7,
          "calls": 12,
          "hits": 5,
          "missed": 2,
          "false_calls": 7,
          "recall": 0.7142857142857143,
          "precision": 0.4166666666666667
        },
        {
          "d": "up",
          "actual": 10,
          "calls": 5,
          "hits": 3,
          "missed": 7,
          "false_calls": 2,
          "recall": 0.3,
          "precision": 0.6
        }
      ],
      "balanced_accuracy": 0.33809523809523806,
      "brier": 0.6267610456860867,
      "logloss": 1.0436569823589277
    },
    {
      "name": "frequency",
      "n": 18,
      "correct": 11,
      "incorrect": 7,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          2,
          5,
          0
        ],
        [
          0,
          4,
          6
        ]
      ],
      "directions": [
        {
          "d": "down",
          "actual": 1,
          "calls": 2,
          "hits": 0,
          "missed": 1,
          "false_calls": 2,
          "recall": 0,
          "precision": 0
        },
        {
          "d": "flat",
          "actual": 7,
          "calls": 10,
          "hits": 5,
          "missed": 2,
          "false_calls": 5,
          "recall": 0.7142857142857143,
          "precision": 0.5
        },
        {
          "d": "up",
          "actual": 10,
          "calls": 6,
          "hits": 6,
          "missed": 4,
          "false_calls": 0,
          "recall": 0.6,
          "precision": 1
        }
      ],
      "balanced_accuracy": 0.4380952380952381,
      "brier": 0.6405182504240706,
      "logloss": 1.0584251705520638
    },
    {
      "name": "adaptive",
      "n": 18,
      "correct": 5,
      "incorrect": 13,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          1,
          3,
          3
        ],
        [
          3,
          5,
          2
        ]
      ],
      "directions": [
        {
          "d": "down",
          "actual": 1,
          "calls": 4,
          "hits": 0,
          "missed": 1,
          "false_calls": 4,
          "recall": 0,
          "precision": 0
        },
        {
          "d": "flat",
          "actual": 7,
          "calls": 9,
          "hits": 3,
          "missed": 4,
          "false_calls": 6,
          "recall": 0.42857142857142855,
          "precision": 0.3333333333333333
        },
        {
          "d": "up",
          "actual": 10,
          "calls": 5,
          "hits": 2,
          "missed": 8,
          "false_calls": 3,
          "recall": 0.2,
          "precision": 0.4
        }
      ],
      "balanced_accuracy": 0.20952380952380953,
      "brier": 0.7439013035615281,
      "logloss": 1.2127535728364824
    },
    {
      "name": "movement_then_direction",
      "n": 18,
      "correct": 7,
      "incorrect": 11,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          0,
          6,
          1
        ],
        [
          1,
          8,
          1
        ]
      ],
      "directions": [
        {
          "d": "down",
          "actual": 1,
          "calls": 1,
          "hits": 0,
          "missed": 1,
          "false_calls": 1,
          "recall": 0,
          "precision": 0
        },
        {
          "d": "flat",
          "actual": 7,
          "calls": 15,
          "hits": 6,
          "missed": 1,
          "false_calls": 9,
          "recall": 0.8571428571428571,
          "precision": 0.4
        },
        {
          "d": "up",
          "actual": 10,
          "calls": 2,
          "hits": 1,
          "missed": 9,
          "false_calls": 1,
          "recall": 0.1,
          "precision": 0.5
        }
      ],
      "balanced_accuracy": 0.319047619047619,
      "brier": 0.6482771975943283,
      "logloss": 1.0720677017573956
    },
    {
      "name": "balanced_linear",
      "n": 18,
      "correct": 7,
      "incorrect": 11,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          1,
          4,
          2
        ],
        [
          1,
          6,
          3
        ]
      ],
      "directions": [
        {
          "d": "down",
          "actual": 1,
          "calls": 2,
          "hits": 0,
          "missed": 1,
          "false_calls": 2,
          "recall": 0,
          "precision": 0
        },
        {
          "d": "flat",
          "actual": 7,
          "calls": 11,
          "hits": 4,
          "missed": 3,
          "false_calls": 7,
          "recall": 0.5714285714285714,
          "precision": 0.36363636363636365
        },
        {
          "d": "up",
          "actual": 10,
          "calls": 5,
          "hits": 3,
          "missed": 7,
          "false_calls": 2,
          "recall": 0.3,
          "precision": 0.6
        }
      ],
      "balanced_accuracy": 0.2904761904761905,
      "brier": 0.6472933580393512,
      "logloss": 1.0714999604505473
    },
    {
      "name": "balanced_nonlinear",
      "n": 18,
      "correct": 8,
      "incorrect": 10,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          2,
          3,
          2
        ],
        [
          1,
          4,
          5
        ]
      ],
      "directions": [
        {
          "d": "down",
          "actual": 1,
          "calls": 3,
          "hits": 0,
          "missed": 1,
          "false_calls": 3,
          "recall": 0,
          "precision": 0
        },
        {
          "d": "flat",
          "actual": 7,
          "calls": 8,
          "hits": 3,
          "missed": 4,
          "false_calls": 5,
          "recall": 0.42857142857142855,
          "precision": 0.375
        },
        {
          "d": "up",
          "actual": 10,
          "calls": 7,
          "hits": 5,
          "missed": 5,
          "false_calls": 2,
          "recall": 0.5,
          "precision": 0.7142857142857143
        }
      ],
      "balanced_accuracy": 0.30952380952380953,
      "brier": 0.6353361842608167,
      "logloss": 1.0513881223540809
    }
  ]
}
```

All models still miss the sole actual down event. No bidirectional approval. PR146 merged, PR147 open, historical 2520 targets consumed, 1 prior recipe trial, new recipe trials 0, reused windows for tuning 0, adopted learning 0. Original November artifact run 42790476451 returned empty list. Published main still Dec 8 research bundle; latest main diff from prior pinned main 1 commits, files [{"filename":"stock-radar-health.json","status":"modified","additions":18,"deletions":18,"changes":36,"previous_filename":null}]. Known actual publication 50137878300 failed Invalid stored daily price series; independent audit 50105316290 scored 423/1051, 628 wrong, arithmetic only; recovery job 154603435255 checked. Complete latest workflow listing blocked. 471800 public Dec17 regular-close proxy 22050 (https://mbnmoney.mbn.co.kr/stock/item?code=471800), AlphaSquare after-hours same price but different volume, underlying collection error unverified; no substitute. No full ZIP re-download, complete ledger recalculation, all-artifact duplicate census, model change, code patch, test/CI claim or operational write. No cost/quote/delivery/untouched confirmation. Timing utility not proven.
