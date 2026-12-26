# US daily source-disagreement sensitivity — 2026-12-15 KST

Pinned main 372c80e8cf58324142c9cf33fb52021d4cf86d22; two commits since e7e8f737d8211a0e704f20e4eec4389351873f93 only crypto/dashboard/market data, no core forecast changes. Read acceptance/direction/autopilot contracts, PR146 merged, PR147 unmerged, preregistration and results; 2520 historical targets consumed, artifact 13750188846 absent from current Actions artifact list (prior archived evaluation not repeated). Existing main ledger 772997e626f93f3b61f9d175dafb896cfe714e47 and outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa unchanged. Read actual jobs 151694501769 (49301434415 publication rejected), 151739374638 (49314133309 accuracy audit rejected), 151452628531 recovery and 151518193816 (49250243586 independent audit). Both rejects report Invalid stored daily price series. Independent audit: 423/1051 correct, 628 wrong, 0/40 minimum gate, down 44/339 recall, 44/122 precision, up 38/263 recall, 38/156 precision; accounting 1226 rows = 1051 scored +21 reissues +22 overlap exclusions +56 missing +76 not timely public. No new accepted outcome or learning. No new supplier root-cause reproduction, no model hypothesis trial or production change.

## New source evidence and sensitivity only

Prior record c21c7a32ee60a31dc995703e4954f66174a4b87e / docs/experiments/rejected-us-stock-maturity-20261215.md evaluated nine US events provisionally. The other three now have dated price snapshots, but exact open/close and source finality differ. EXLS ChartExchange 44.66/43.90 vs Raymond James/Barchart 44.50/43.89; Investing 44.50/43.96 has lower volume and uncertain finality. FN Investing NG explicitly closed at 315.90 (open 331.19), ChartExchange returns 322.61 or 322.64 with materially lower volume and StockAnalysis 321.93; TwelveData 315.87 at 15:59 EST is not the exact close. DOCS Investing Canada 30.62/28.40 vs NG 30.62/28.42, FinanceCharts 28.35 headline but last-close field 30.37 (prior session); StockAnalysis 30.71 opening is explicitly intraday. DOCS mixed-source 30.71/28.35 is a sensitivity combination only. All listed scenarios imply down with original bands, but none establishes independently authenticated exact exchange open/close. Retain all three as unverified for final scoring; sensitivity is a conditional 12-event scenario, not 3 new accepted outcomes, not a forecast experiment or evidence of price finality. Nine-event provisional result stays unchanged. No after-hours quote substituted, no target or band changed. All 12 US calls, zero daily abstentions, 9/12 prior provisional result coverage, 0/12 independently exchange-verified or human receipt; eight KR targets not yet started at run cutoff.

Sources:
- https://chartexchange.com/symbol/nasdaq-exls/historical/
- https://raymondjames.websol.barchart.com/?0=news&1_selected=stockQuote&module=stockDetail&region=US&symbol=EXLS
- https://ng.investing.com/equities/exlservice-holdin-historical-data
- https://chartexchange.com/symbol/nyse-fn/historical/
- https://stockanalysis.com/stocks/fn/history/
- https://ng.investing.com/equities/fabrinet-historical-data
- https://kr.investing.com/equities/fabrinet-historical-data
- https://twelvedata.com/markets/426615/stock/nyse/fn/historical-data
- https://ca.investing.com/equities/doximity-historical-data
- https://ng.investing.com/equities/doximity-historical-data
- https://www.financecharts.com/stocks/DOCS/summary/price
- https://stockanalysis.com/stocks/docs/

## Independent arithmetic from frozen data

Read exact frozen TSV blobs eccbbc212b45ff3a40d179b8d2d527561942f97f and 8f6ad4df5c945ad2ad254cffd13d93bf864f1263. 20 unique IDs per freeze; for 12 US rows verified observed <= received <= issued < 2026-12-14T14:30Z; target regular session ends 21:00Z. Compare return difference/ratio formulas, direct vs expanded Brier identity, argmax vs recorded issued direction and sum of matrix diagonal. Both freezes yield identical metrics; do not count repeated event twice. Not an independent exchange-price audit or an independently executed full CI suite. The prior nine-price inputs were reused only to extend same-cohort sensitivity, not new learning.

Scenario pairs and original bands per freeze:
```json
[
  [
    {
      "symbol": "DOCS",
      "band": 0.9183034662572575,
      "id": "adcb2e89256a467d8d60be5caa240d547cf2a64d38aa19bf3ba02df26e4933e6",
      "results": [
        {
          "open": 30.62,
          "close": 28.42,
          "ret": -7.184846505551924,
          "actual": "down"
        },
        {
          "open": 30.62,
          "close": 28.4,
          "ret": -7.250163291966043,
          "actual": "down"
        },
        {
          "open": 30.71,
          "close": 28.35,
          "ret": -7.6847932269619,
          "actual": "down"
        }
      ],
      "issued": "flat"
    },
    {
      "symbol": "EXLS",
      "band": 0.5934724198312743,
      "id": "89835987781a4b35a9626753f754c1b78cf90bf254916e4d311a87baa064231f",
      "results": [
        {
          "open": 44.66,
          "close": 43.9,
          "ret": -1.701746529332732,
          "actual": "down"
        },
        {
          "open": 44.5,
          "close": 43.89,
          "ret": -1.3707865168539313,
          "actual": "down"
        },
        {
          "open": 44.5,
          "close": 43.96,
          "ret": -1.2134831460674138,
          "actual": "down"
        }
      ],
      "issued": "flat"
    },
    {
      "symbol": "FN",
      "band": 2.4204585904327494,
      "id": "1902caebe55da99c96b77d14814b6ee95729facbeb49e9fea1872f4d766d9bcd",
      "results": [
        {
          "open": 331.67,
          "close": 322.61,
          "ret": -2.731630837881027,
          "actual": "down"
        },
        {
          "open": 331.67,
          "close": 322.64,
          "ret": -2.722585702656264,
          "actual": "down"
        },
        {
          "open": 331.19,
          "close": 321.93,
          "ret": -2.7959781394365746,
          "actual": "down"
        },
        {
          "open": 331.19,
          "close": 315.9,
          "ret": -4.616685286391504,
          "actual": "down"
        },
        {
          "open": 332.785,
          "close": 315.87,
          "ret": -5.082861306849773,
          "actual": "down"
        },
        {
          "open": 332.26,
          "close": 321.47,
          "ret": -3.2474568109311877,
          "actual": "down"
        }
      ],
      "issued": "flat"
    }
  ],
  [
    {
      "symbol": "DOCS",
      "band": 0.9183034662572575,
      "id": "9ebb45c4b49a7b7f486280f36919202791442c5e69f221f9d4f135b31b21a0f1",
      "results": [
        {
          "open": 30.62,
          "close": 28.42,
          "ret": -7.184846505551924,
          "actual": "down"
        },
        {
          "open": 30.62,
          "close": 28.4,
          "ret": -7.250163291966043,
          "actual": "down"
        },
        {
          "open": 30.71,
          "close": 28.35,
          "ret": -7.6847932269619,
          "actual": "down"
        }
      ],
      "issued": "flat"
    },
    {
      "symbol": "EXLS",
      "band": 0.5934724198312743,
      "id": "4fed24f08971e0e77a7361402b5f43763e67f8f8b9bedd46351004fb7bca9c21",
      "results": [
        {
          "open": 44.66,
          "close": 43.9,
          "ret": -1.701746529332732,
          "actual": "down"
        },
        {
          "open": 44.5,
          "close": 43.89,
          "ret": -1.3707865168539313,
          "actual": "down"
        },
        {
          "open": 44.5,
          "close": 43.96,
          "ret": -1.2134831460674138,
          "actual": "down"
        }
      ],
      "issued": "flat"
    },
    {
      "symbol": "FN",
      "band": 2.4204585904327494,
      "id": "f77b0845b4588cd5796e1a9e22dc8b620f52e3ae470a0b72cc54e224061c09e7",
      "results": [
        {
          "open": 331.67,
          "close": 322.61,
          "ret": -2.731630837881027,
          "actual": "down"
        },
        {
          "open": 331.67,
          "close": 322.64,
          "ret": -2.722585702656264,
          "actual": "down"
        },
        {
          "open": 331.19,
          "close": 321.93,
          "ret": -2.7959781394365746,
          "actual": "down"
        },
        {
          "open": 331.19,
          "close": 315.9,
          "ret": -4.616685286391504,
          "actual": "down"
        },
        {
          "open": 332.785,
          "close": 315.87,
          "ret": -5.082861306849773,
          "actual": "down"
        },
        {
          "open": 332.26,
          "close": 321.47,
          "ret": -3.2474568109311877,
          "actual": "down"
        }
      ],
      "issued": "flat"
    }
  ]
]
```

Prior 9 and hypothetical 12 matrices and metrics (actual rows down/flat/up; null means zero denominator; balanced accuracy across all three not estimable absent actual up):
```json
{
  "prior": {
    "issued": {
      "n": 9,
      "correct": 3,
      "matrix": [
        [
          0,
          3,
          3
        ],
        [
          0,
          3,
          0
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6238178210484007,
      "logloss": 1.0340080456171146,
      "directions": {
        "down": {
          "actual": 6,
          "calls": 0,
          "hits": 0,
          "missed": 6,
          "false_calls": 0,
          "precision": null,
          "recall": 0
        },
        "flat": {
          "actual": 3,
          "calls": 6,
          "hits": 3,
          "missed": 0,
          "false_calls": 3,
          "precision": 0.5,
          "recall": 1
        },
        "up": {
          "actual": 0,
          "calls": 3,
          "hits": 0,
          "missed": 0,
          "false_calls": 3,
          "precision": 0,
          "recall": null
        }
      }
    },
    "baseline": {
      "n": 9,
      "correct": 1,
      "matrix": [
        [
          0,
          3,
          3
        ],
        [
          1,
          1,
          1
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.7126780699226409,
      "logloss": 1.1698307145488502,
      "directions": {
        "down": {
          "actual": 6,
          "calls": 1,
          "hits": 0,
          "missed": 6,
          "false_calls": 1,
          "precision": 0,
          "recall": 0
        },
        "flat": {
          "actual": 3,
          "calls": 4,
          "hits": 1,
          "missed": 2,
          "false_calls": 3,
          "precision": 0.25,
          "recall": 0.3333333333333333
        },
        "up": {
          "actual": 0,
          "calls": 4,
          "hits": 0,
          "missed": 0,
          "false_calls": 4,
          "precision": 0,
          "recall": null
        }
      }
    },
    "online": {
      "n": 9,
      "correct": 4,
      "matrix": [
        [
          2,
          3,
          1
        ],
        [
          0,
          2,
          1
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6714562928164365,
      "logloss": 1.0686248706119332,
      "directions": {
        "down": {
          "actual": 6,
          "calls": 2,
          "hits": 2,
          "missed": 4,
          "false_calls": 0,
          "precision": 1,
          "recall": 0.3333333333333333
        },
        "flat": {
          "actual": 3,
          "calls": 5,
          "hits": 2,
          "missed": 1,
          "false_calls": 3,
          "precision": 0.4,
          "recall": 0.6666666666666666
        },
        "up": {
          "actual": 0,
          "calls": 2,
          "hits": 0,
          "missed": 0,
          "false_calls": 2,
          "precision": 0,
          "recall": null
        }
      }
    },
    "movement_then_direction": {
      "n": 9,
      "correct": 3,
      "matrix": [
        [
          0,
          6,
          0
        ],
        [
          0,
          3,
          0
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6386276314857038,
      "logloss": 1.055961792240386,
      "directions": {
        "down": {
          "actual": 6,
          "calls": 0,
          "hits": 0,
          "missed": 6,
          "false_calls": 0,
          "precision": null,
          "recall": 0
        },
        "flat": {
          "actual": 3,
          "calls": 9,
          "hits": 3,
          "missed": 0,
          "false_calls": 6,
          "precision": 0.3333333333333333,
          "recall": 1
        },
        "up": {
          "actual": 0,
          "calls": 0,
          "hits": 0,
          "missed": 0,
          "false_calls": 0,
          "precision": null,
          "recall": null
        }
      }
    },
    "balanced_linear": {
      "n": 9,
      "correct": 6,
      "matrix": [
        [
          3,
          3,
          0
        ],
        [
          0,
          3,
          0
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.598999833178713,
      "logloss": 0.9968250338420499,
      "directions": {
        "down": {
          "actual": 6,
          "calls": 3,
          "hits": 3,
          "missed": 3,
          "false_calls": 0,
          "precision": 1,
          "recall": 0.5
        },
        "flat": {
          "actual": 3,
          "calls": 6,
          "hits": 3,
          "missed": 0,
          "false_calls": 3,
          "precision": 0.5,
          "recall": 1
        },
        "up": {
          "actual": 0,
          "calls": 0,
          "hits": 0,
          "missed": 0,
          "false_calls": 0,
          "precision": null,
          "recall": null
        }
      }
    },
    "balanced_nonlinear": {
      "n": 9,
      "correct": 2,
      "matrix": [
        [
          1,
          1,
          4
        ],
        [
          0,
          1,
          2
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6671366009865772,
      "logloss": 1.0956867180128584,
      "directions": {
        "down": {
          "actual": 6,
          "calls": 1,
          "hits": 1,
          "missed": 5,
          "false_calls": 0,
          "precision": 1,
          "recall": 0.16666666666666666
        },
        "flat": {
          "actual": 3,
          "calls": 2,
          "hits": 1,
          "missed": 2,
          "false_calls": 1,
          "precision": 0.5,
          "recall": 0.3333333333333333
        },
        "up": {
          "actual": 0,
          "calls": 6,
          "hits": 0,
          "missed": 0,
          "false_calls": 6,
          "precision": 0,
          "recall": null
        }
      }
    }
  },
  "hypothetical": {
    "issued": {
      "n": 12,
      "correct": 3,
      "matrix": [
        [
          0,
          6,
          3
        ],
        [
          0,
          3,
          0
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6425598125370914,
      "logloss": 1.060477272953706,
      "directions": {
        "down": {
          "actual": 9,
          "calls": 0,
          "hits": 0,
          "missed": 9,
          "false_calls": 0,
          "precision": null,
          "recall": 0
        },
        "flat": {
          "actual": 3,
          "calls": 9,
          "hits": 3,
          "missed": 0,
          "false_calls": 6,
          "precision": 0.3333333333333333,
          "recall": 1
        },
        "up": {
          "actual": 0,
          "calls": 3,
          "hits": 0,
          "missed": 0,
          "false_calls": 3,
          "precision": 0,
          "recall": null
        }
      }
    },
    "baseline": {
      "n": 12,
      "correct": 1,
      "matrix": [
        [
          0,
          6,
          3
        ],
        [
          1,
          1,
          1
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.7121821138565786,
      "logloss": 1.1682756599531197,
      "directions": {
        "down": {
          "actual": 9,
          "calls": 1,
          "hits": 0,
          "missed": 9,
          "false_calls": 1,
          "precision": 0,
          "recall": 0
        },
        "flat": {
          "actual": 3,
          "calls": 7,
          "hits": 1,
          "missed": 2,
          "false_calls": 6,
          "precision": 0.14285714285714285,
          "recall": 0.3333333333333333
        },
        "up": {
          "actual": 0,
          "calls": 4,
          "hits": 0,
          "missed": 0,
          "false_calls": 4,
          "precision": 0,
          "recall": null
        }
      }
    },
    "online": {
      "n": 12,
      "correct": 5,
      "matrix": [
        [
          3,
          5,
          1
        ],
        [
          0,
          2,
          1
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6597323107809586,
      "logloss": 1.0626116747153318,
      "directions": {
        "down": {
          "actual": 9,
          "calls": 3,
          "hits": 3,
          "missed": 6,
          "false_calls": 0,
          "precision": 1,
          "recall": 0.3333333333333333
        },
        "flat": {
          "actual": 3,
          "calls": 7,
          "hits": 2,
          "missed": 1,
          "false_calls": 5,
          "precision": 0.2857142857142857,
          "recall": 0.6666666666666666
        },
        "up": {
          "actual": 0,
          "calls": 2,
          "hits": 0,
          "missed": 0,
          "false_calls": 2,
          "precision": 0,
          "recall": null
        }
      }
    },
    "movement_then_direction": {
      "n": 12,
      "correct": 3,
      "matrix": [
        [
          0,
          9,
          0
        ],
        [
          0,
          3,
          0
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6682920944907794,
      "logloss": 1.0976830315233532,
      "directions": {
        "down": {
          "actual": 9,
          "calls": 0,
          "hits": 0,
          "missed": 9,
          "false_calls": 0,
          "precision": null,
          "recall": 0
        },
        "flat": {
          "actual": 3,
          "calls": 12,
          "hits": 3,
          "missed": 0,
          "false_calls": 9,
          "precision": 0.25,
          "recall": 1
        },
        "up": {
          "actual": 0,
          "calls": 0,
          "hits": 0,
          "missed": 0,
          "false_calls": 0,
          "precision": null,
          "recall": null
        }
      }
    },
    "balanced_linear": {
      "n": 12,
      "correct": 6,
      "matrix": [
        [
          3,
          5,
          1
        ],
        [
          0,
          3,
          0
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6195876729955754,
      "logloss": 1.0259872867799273,
      "directions": {
        "down": {
          "actual": 9,
          "calls": 3,
          "hits": 3,
          "missed": 6,
          "false_calls": 0,
          "precision": 1,
          "recall": 0.3333333333333333
        },
        "flat": {
          "actual": 3,
          "calls": 8,
          "hits": 3,
          "missed": 0,
          "false_calls": 5,
          "precision": 0.375,
          "recall": 1
        },
        "up": {
          "actual": 0,
          "calls": 1,
          "hits": 0,
          "missed": 0,
          "false_calls": 1,
          "precision": 0,
          "recall": null
        }
      }
    },
    "balanced_nonlinear": {
      "n": 12,
      "correct": 3,
      "matrix": [
        [
          2,
          2,
          5
        ],
        [
          0,
          1,
          2
        ],
        [
          0,
          0,
          0
        ]
      ],
      "brier": 0.6770976821281872,
      "logloss": 1.111814016219063,
      "directions": {
        "down": {
          "actual": 9,
          "calls": 2,
          "hits": 2,
          "missed": 7,
          "false_calls": 0,
          "precision": 1,
          "recall": 0.2222222222222222
        },
        "flat": {
          "actual": 3,
          "calls": 3,
          "hits": 1,
          "missed": 2,
          "false_calls": 2,
          "precision": 0.3333333333333333,
          "recall": 0.3333333333333333
        },
        "up": {
          "actual": 0,
          "calls": 7,
          "hits": 0,
          "missed": 0,
          "false_calls": 7,
          "precision": 0,
          "recall": null
        }
      }
    }
  }
}
```

No approval. Model trials 0, accepted learning 0, source repair 0, no code/threshold/safety changes; distinct evidence note only. Repeated source collection cannot manufacture an exact official close. Do not promote any candidate based on this scenario. Costs/quotes/user receipt/untouched follow-up remain unverified; no order or money.
