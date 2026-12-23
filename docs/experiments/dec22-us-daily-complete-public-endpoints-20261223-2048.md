# Dec 22 US daily — complete provisional public endpoint diagnostic (2026-12-23 20:48 KST)

Research only; follow-up to 0748 note, not production issuance, learning, model trial, or acceptance. Main fixed at c702820c76e0045db846833aba8bbb06794a49c9; retained branch base 5c5da61b8b4b7b1a43552df528a5f8a0b7dbaae3, exact original ledger blob 683db2d1e687ef73785905a28c30dedda06e810c. Original run 50905018072, all 12 Dec22 14:30–21:00 UTC targets, no dropping symbols; no refitting, no retuning or new model hypothesis. Later reissues and overlapping intraday runs stay separate; these 12 are not a new independent confirmation after model selection. PR146 merged; PR147 unpromoted, one historical recipe trial and 2520 already-used retrospective targets; November shadow already assessed. Main ledger 772997e626f93f3b61f9d175dafb896cfe714e47, outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa, learning events ba61549030d51bf11cff0acf496f02b7c98c38d6, deliveries b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e. No overwrite.

New evidence: unlike 0748 partial snapshot, all ten stocks now have post-close Dec22 16:00 EST open/close rows on Stock Analysis (S&P Global Market Intelligence, source URLs https://stockanalysis.com/stocks/{ticker lowercase}/history/; MSFT https://stockanalysis.com/stocks/msft/history/?period=daily). Second published source for each stock and both indices listed below. DOCS and META issuer sites corroborate regular-close displays. Nasdaq index open/close also https://ycharts.com/indices/%5EIXIC/level; close from Nasdaq via ALFRED https://alfred.stlouisfed.org/series?seid=NASDAQCOM. S&P close corroborated by https://apnews.com/article/81b7338f9b46570a9ce82b7cd2427304; Reuters close differs by 0.02 https://www.reuters.com/business/sp-500-nasdaq-futures-slip-chip-export-control-bill-rekindles-ai-jitters-2026-12-22/. AMZN Yahoo row differs in open https://finance.yahoo.com/quote/AMZN/history/?p=AMZN%5D%5B1%5D; FN UK Investing snapshot differs https://uk.investing.com/equities/fabrinet-historical-data (not asserted final). All three alternate rows leave the fixed label unchanged. Sources may share upstream providers; public displays are not exchange-authenticated raw bars or executable quotes. No invented precision or actual human receipt. Use fixed open-to-close, NOT close-to-close or after-hours. New provisional cohort coverage 12/12 with 12/40 original research calls, 28 no_calls; 11 uncertain as preserved in original note. No accepted operational score or learning credit.

Independent JS recomputation from original vectors: 12 distinct keys, 72 finite normalized vectors, original chronology and incumbent argmax, ratio vs cross-multiplication band classification all agree. All candidate scores retained including failures; null is zero denominator, not perfect. Balanced accuracy below averages only observed actual classes; absent class cannot pass group gate. One correlated date; no inference about future performance. All three actual classes are represented, but no model or symbol meets minimum sample, class/call-count, confirmation, cost or delivery gates. The nonlinear candidate's 9/12 is accompanied by worse Brier and log loss than incumbent, with just one actual down and two actual up. The cascade's 9/12 is entirely flat calls. Neither is an approved bidirectional improvement. No new hypothesis experiment; this is a read-only forward evidence diagnostic, not a selection or promotion test.

```json
{
  "details": [
    {
      "symbol": "AAPL",
      "id": "f553eba0559e586bea353c453ce1ba9f5a7f9ecb7a0b3e92a4def0bfd3718145",
      "open": 345.03,
      "close": 341.54,
      "return_pct": -1.0115062458336819,
      "band": 0.485354290388343,
      "actual": "down",
      "calls": {
        "incumbent": "up",
        "frequency": "up",
        "adaptive": "up",
        "movement_then_direction": "flat",
        "balanced_linear": "up",
        "balanced_nonlinear": "down"
      },
      "source": "https://www.investing.com/equities/apple-computer-inc-historical-data"
    },
    {
      "symbol": "AMZN",
      "id": "97c745b594b624aa808f8574a074007549f13f4a267b21ffae1446732b30a9b1",
      "open": 270.8,
      "close": 272.83,
      "return_pct": 0.7496307237813784,
      "band": 0.699406461831616,
      "actual": "up",
      "calls": {
        "incumbent": "flat",
        "frequency": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "source": "https://www.investing.com/equities/amazon-com-inc-historical-data"
    },
    {
      "symbol": "DOCS",
      "id": "774ac453038ea756e3bc58a8afd8befc106963e4ec11aa4ea5cc7ab746c3fcbc",
      "open": 30.24,
      "close": 30.23,
      "return_pct": -0.03306878306877649,
      "band": 0.9138858075681491,
      "actual": "flat",
      "calls": {
        "incumbent": "flat",
        "frequency": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "up"
      },
      "source": "https://investors.doximity.com/stock/"
    },
    {
      "symbol": "EXLS",
      "id": "d97bf65a16164cb1d6b4e3b4c7aa0f2cc8a8c85d3660ffcb5baeda39b5928251",
      "open": 44.53,
      "close": 44.92,
      "return_pct": 0.8758140579384697,
      "band": 0.630632612079208,
      "actual": "up",
      "calls": {
        "incumbent": "flat",
        "frequency": "up",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "up"
      },
      "source": "https://www.investing.com/equities/exlservice-holdin-historical-data"
    },
    {
      "symbol": "FN",
      "id": "bfee42210cd013fa0c5d5938faffc3414465c3747c888a50669fbc82161fafa3",
      "open": 351.65,
      "close": 350.93,
      "return_pct": -0.20474904023886548,
      "band": 2.4492131233988874,
      "actual": "flat",
      "calls": {
        "incumbent": "flat",
        "frequency": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "source": "https://www.investing.com/equities/fabrinet-historical-data"
    },
    {
      "symbol": "META",
      "id": "301cdcbfa8017574a2a8278c7d83281d39778634f79a4e40e00541c7217029e7",
      "open": 729.97,
      "close": 732.04,
      "return_pct": 0.2835732975327666,
      "band": 0.9424022317582839,
      "actual": "flat",
      "calls": {
        "incumbent": "flat",
        "frequency": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "source": "https://investor.atmeta.com/stock-info/?section=investmentcalculator"
    },
    {
      "symbol": "MSFT",
      "id": "628a3ebe82791df67cba8d2898d70d8663908d30af81b05dbf1508a0fb3b22ab",
      "open": 460.5,
      "close": 458.91,
      "return_pct": -0.34527687296416393,
      "band": 0.8303943195106106,
      "actual": "flat",
      "calls": {
        "incumbent": "up",
        "frequency": "flat",
        "adaptive": "up",
        "movement_then_direction": "flat",
        "balanced_linear": "down",
        "balanced_nonlinear": "up"
      },
      "source": "https://www.investing.com/equities/microsoft-corp-historical-data?p=2"
    },
    {
      "symbol": "NVDA",
      "id": "d3bb1b3fad4b703bec5790a5c62d10677544e32f0a31f8b168ccf43ca1abfa3d",
      "open": 134.9,
      "close": 134.93,
      "return_pct": 0.02223869532987482,
      "band": 2.880779022538812,
      "actual": "flat",
      "calls": {
        "incumbent": "flat",
        "frequency": "up",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "source": "https://kr.investing.com/equities/nvidia-corp-historical-data"
    },
    {
      "symbol": "ON",
      "id": "19330e3834f2918a05cf92c4f3f07f5d0bd1f92030fe96e796afd796dbceb226",
      "open": 67.91,
      "close": 68.06,
      "return_pct": 0.22088057723458354,
      "band": 1.784928922767627,
      "actual": "flat",
      "calls": {
        "incumbent": "flat",
        "frequency": "up",
        "adaptive": "down",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "source": "https://www.investing.com/equities/on-semiconductor-historical-data"
    },
    {
      "symbol": "TSLA",
      "id": "d6888790eacd37e22783fef9193c106a0994f59de12b61b57b821da63f305be5",
      "open": 387.29,
      "close": 392.16,
      "return_pct": 1.2574556533863523,
      "band": 1.47616607548314,
      "actual": "flat",
      "calls": {
        "incumbent": "up",
        "frequency": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "source": "https://www.investing.com/equities/tesla-motors-historical-data"
    },
    {
      "symbol": "^GSPC",
      "id": "361aa833f830f5fc7f6213511931b6897c73a8cf5cf7a78c14cd00a3d42f5bce",
      "open": 7313.68,
      "close": 7318.07,
      "return_pct": 0.06002450202906632,
      "band": 0.5717571796987392,
      "actual": "flat",
      "calls": {
        "incumbent": "flat",
        "frequency": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "source": "https://www.investing.com/indices/us-spx-500-historical-data"
    },
    {
      "symbol": "^IXIC",
      "id": "52ede4bc4437b45313bfd7b7b4d8e0fe8f4ab3846fd6f1f97b0d88969f49eb7c",
      "open": 24737.41,
      "close": 24745.98,
      "return_pct": 0.03464388551590368,
      "band": 0.7553754011153208,
      "actual": "flat",
      "calls": {
        "incumbent": "flat",
        "frequency": "up",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "source": "https://www.investing.com/indices/nasdaq-composite-historical-data"
    }
  ],
  "metrics": {
    "incumbent": {
      "matrix": [
        [
          0,
          0,
          1
        ],
        [
          0,
          7,
          2
        ],
        [
          0,
          2,
          0
        ]
      ],
      "brier": 0.5749228044571294,
      "logloss": 0.9670570263026942,
      "n": 12,
      "correct": 7,
      "accuracy": 0.5833333333333334,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 0,
          "hits": 0,
          "missed": 1,
          "false_calls": 0,
          "recall": 0,
          "precision": null
        },
        "flat": {
          "actual": 9,
          "calls": 9,
          "hits": 7,
          "missed": 2,
          "false_calls": 2,
          "recall": 0.7777777777777778,
          "precision": 0.7777777777777778
        },
        "up": {
          "actual": 2,
          "calls": 3,
          "hits": 0,
          "missed": 2,
          "false_calls": 3,
          "recall": 0,
          "precision": 0
        }
      },
      "balanced_accuracy_observed_classes": 0.25925925925925924,
      "all_three_actual_classes_present": true,
      "minimum_sample_gate_passed": false
    },
    "frequency": {
      "matrix": [
        [
          0,
          0,
          1
        ],
        [
          0,
          6,
          3
        ],
        [
          0,
          1,
          1
        ]
      ],
      "brier": 0.6385952163706264,
      "logloss": 1.0572488573392274,
      "n": 12,
      "correct": 7,
      "accuracy": 0.5833333333333334,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 0,
          "hits": 0,
          "missed": 1,
          "false_calls": 0,
          "recall": 0,
          "precision": null
        },
        "flat": {
          "actual": 9,
          "calls": 7,
          "hits": 6,
          "missed": 3,
          "false_calls": 1,
          "recall": 0.6666666666666666,
          "precision": 0.8571428571428571
        },
        "up": {
          "actual": 2,
          "calls": 5,
          "hits": 1,
          "missed": 1,
          "false_calls": 4,
          "recall": 0.5,
          "precision": 0.2
        }
      },
      "balanced_accuracy_observed_classes": 0.38888888888888884,
      "all_three_actual_classes_present": true,
      "minimum_sample_gate_passed": false
    },
    "adaptive": {
      "matrix": [
        [
          0,
          0,
          1
        ],
        [
          1,
          7,
          1
        ],
        [
          0,
          2,
          0
        ]
      ],
      "brier": 0.5247292896163006,
      "logloss": 0.8911199985057205,
      "n": 12,
      "correct": 7,
      "accuracy": 0.5833333333333334,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 1,
          "hits": 0,
          "missed": 1,
          "false_calls": 1,
          "recall": 0,
          "precision": 0
        },
        "flat": {
          "actual": 9,
          "calls": 9,
          "hits": 7,
          "missed": 2,
          "false_calls": 2,
          "recall": 0.7777777777777778,
          "precision": 0.7777777777777778
        },
        "up": {
          "actual": 2,
          "calls": 2,
          "hits": 0,
          "missed": 2,
          "false_calls": 2,
          "recall": 0,
          "precision": 0
        }
      },
      "balanced_accuracy_observed_classes": 0.25925925925925924,
      "all_three_actual_classes_present": true,
      "minimum_sample_gate_passed": false
    },
    "movement_then_direction": {
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          0,
          9,
          0
        ],
        [
          0,
          2,
          0
        ]
      ],
      "brier": 0.5420386522287965,
      "logloss": 0.9214803293252792,
      "n": 12,
      "correct": 9,
      "accuracy": 0.75,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 0,
          "hits": 0,
          "missed": 1,
          "false_calls": 0,
          "recall": 0,
          "precision": null
        },
        "flat": {
          "actual": 9,
          "calls": 12,
          "hits": 9,
          "missed": 0,
          "false_calls": 3,
          "recall": 1,
          "precision": 0.75
        },
        "up": {
          "actual": 2,
          "calls": 0,
          "hits": 0,
          "missed": 2,
          "false_calls": 0,
          "recall": 0,
          "precision": null
        }
      },
      "balanced_accuracy_observed_classes": 0.3333333333333333,
      "all_three_actual_classes_present": true,
      "minimum_sample_gate_passed": false
    },
    "balanced_linear": {
      "matrix": [
        [
          0,
          0,
          1
        ],
        [
          1,
          8,
          0
        ],
        [
          0,
          2,
          0
        ]
      ],
      "brier": 0.594917557453967,
      "logloss": 0.9956275271990238,
      "n": 12,
      "correct": 8,
      "accuracy": 0.6666666666666666,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 1,
          "hits": 0,
          "missed": 1,
          "false_calls": 1,
          "recall": 0,
          "precision": 0
        },
        "flat": {
          "actual": 9,
          "calls": 10,
          "hits": 8,
          "missed": 1,
          "false_calls": 2,
          "recall": 0.8888888888888888,
          "precision": 0.8
        },
        "up": {
          "actual": 2,
          "calls": 1,
          "hits": 0,
          "missed": 2,
          "false_calls": 1,
          "recall": 0,
          "precision": 0
        }
      },
      "balanced_accuracy_observed_classes": 0.2962962962962963,
      "all_three_actual_classes_present": true,
      "minimum_sample_gate_passed": false
    },
    "balanced_nonlinear": {
      "matrix": [
        [
          1,
          0,
          0
        ],
        [
          0,
          7,
          2
        ],
        [
          0,
          1,
          1
        ]
      ],
      "brier": 0.6362722802154243,
      "logloss": 1.055468207831231,
      "n": 12,
      "correct": 9,
      "accuracy": 0.75,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 1,
          "hits": 1,
          "missed": 0,
          "false_calls": 0,
          "recall": 1,
          "precision": 1
        },
        "flat": {
          "actual": 9,
          "calls": 8,
          "hits": 7,
          "missed": 2,
          "false_calls": 1,
          "recall": 0.7777777777777778,
          "precision": 0.875
        },
        "up": {
          "actual": 2,
          "calls": 3,
          "hits": 1,
          "missed": 1,
          "false_calls": 2,
          "recall": 0.5,
          "precision": 0.3333333333333333
        }
      },
      "balanced_accuracy_observed_classes": 0.7592592592592592,
      "all_three_actual_classes_present": true,
      "minimum_sample_gate_passed": false
    }
  },
  "source_sensitivity": [
    {
      "symbol": "AMZN",
      "alternative_open": 270.61,
      "alternative_close": 272.83,
      "return_pct": 0.8203687964228854,
      "actual": "up",
      "same_as_primary": true
    },
    {
      "symbol": "FN",
      "alternative_open": 352.04,
      "alternative_close": 348.18,
      "return_pct": -1.0964663106465213,
      "actual": "flat",
      "same_as_primary": true
    },
    {
      "symbol": "^GSPC",
      "alternative_open": 7313.68,
      "alternative_close": 7318.09,
      "return_pct": 0.06029796217499062,
      "actual": "flat",
      "same_as_primary": true
    }
  ]
}
```

Current core run https://github.com/Ohoredingdong/Notion/actions/runs/51281038564: research/screens pass, atomic publish fails Invalid stored daily price series; recovery https://github.com/Ohoredingdong/Notion/actions/runs/51281399515 declines blind retry. Independent audit https://github.com/Ohoredingdong/Notion/actions/runs/51311588572 actually executed: 423/1051, 0/40 minimum groups, 56 missing, 76 untimely public, 21 reissues, 22 overlap exclusions; 6744 attempts, 2695 calls, 4049 no_calls. Four acceptance evidence gaps unchanged. Chart blob 2b9043a49805f68edb76005831fed241c9301a93, 107 ok/1 unavailable, 471800 ValueError with zero bars. Dec23 public OHLC 24600/25400/23150/24800 corroborated https://kr.investing.com/equities/al-robot-co.ltd.-historical-data and https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=471800, differing volumes and no verified original provider error; no unsafe imputation. Main indices Dec22 still, Dec23 close 5223.44/740.53 https://www.news1.kr/finance/market-exr/6396799. Prior collection diagnostics not repeated. Dec23 US and Dec24 KR frozen targets still future at cutoff, KR intraday endpoints unverified. No new model trial, operational changes, training credit, acceptance or notification. Next evidence required: authenticated original session price/quote source and upstream failing response, actual receipt, after-cost and untouched confirmation.

Independent readback at add3ba1e8bad92e1d405e474e6a3123980d914b8: separate filter-based confusion matrices and argmax ordering, alternate algebraic Brier (1 + sum(p²) - 2p(actual)), cross-multiplication labels and log loss checked against 72 frozen vectors; zero mismatches. Original ledger blob 683db2d1e687ef73785905a28c30dedda06e810c unchanged. The initial field name all_three_class_gate was misleading (it checked only presence); corrected to all_three_actual_classes_present with explicit false minimum_sample_gate_passed. No scores changed.
