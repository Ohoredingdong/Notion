# Dec28 US daily matured shadow results — research only, 2026-12-29 KST

Preregistration 1119662e7abf206dbdba70b05b3693ae832205d2; workflow 56e790db159f09ffe7b95d108d5a1c2af27df69f. Actual [Actions 52411915810](https://github.com/Ohoredingdong/Notion/actions/runs/52411915810), job 162125791605, completed success. Original registry archive 17795112924 (created Dec24 19:30:16 UTC) SHA256/CRC and immutable ledger prefix verified, fixed 12 exact Dec28 14:30–21:00 UTC targets (unique IDs and symbols, no overlap with main in same mode), 72 vectors and chronology verified. All 12 exact single completed daily bars observed once from existing unofficial provider at actual receipt time; no unavailable. Separate standard-library independent arithmetic/return/band/matrices/error step succeeded; JS checked report sums again. Actual 2 down/7 flat/3 up. Active 7/12 correct, up 2/3 recall and 2/5 precision, down 0/2 recall and 0/1 precision; 11 uncertain preserved. Stage 12/40 predictions and 28 no_calls as frozen previously, not distinct operating delivery. Each alternative 6/12; balanced linear captures 1 down but no up, adaptive has better Brier but worse up recall and no down improvement, cascade misses both directions. No candidate meets bidirectional gate; no model training, trial, selection, retuning, promotion or operational learning credit. Prior intraday windows on same date overlap temporally; do not pool to meet sample gate. Earliest among previously checked archives, not exhaustive rejected-run census. Not exchange-authenticated or a human receipt, executable quote, after-cost paper edge or untouched confirmation.

New result artifact [18099510836](https://github.com/Ohoredingdong/Notion/actions/runs/52411915810/artifacts/18099510836), registry SHA256 b7820ab65238580fbbdbc26f0e5c545447af9614c0818d69fe1bf28bf64ff26d, 46176 bytes, expires 2027-01-27 23:52:34 UTC; upload confirmed, no local download/indefinite result retention asserted yet. Original 17795112924 already permanently preserved. Public search: completed Investing rows for AAPL/NVDA/^IXIC/^GSPC exist, but Yahoo web snapshots for AAPL and NVDA explicitly show market-open timestamps, not final candles; Nasdaq index page also has blank final row. No substitution or external label confirmation claimed; compare exact archived prices in a separate pass. Sources https://kr.investing.com/equities/apple-computer-inc-historical-data ; https://www.investing.com/equities/nvidia-corp-historical-data?p=NVDA ; https://www.investing.com/indices/nasdaq-composite-historical-data ; https://www.investing.com/indices/us-spx-500-historical-data?cid=40826 ; https://finance.yahoo.com/quote/NVDA/history/ ; https://indexes.nasdaq.com/Index/History/COMP .

Main pinned 779231ddcd928bfdf05c7dfc11ca689ce6116526; original ledger 772997e626f93f3b61f9d175dafb896cfe714e47, outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa, deliveries b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e, learning events ba61549030d51bf11cff0acf496f02b7c98c38d6. Latest independent audit 52376787685 actual log: 423/1051, 628 errors, 21 reissues, 22 overlaps, 56 missing (20 awaiting later source and 36 despite later snapshot), 76 untimely, 0/40 minimum gate, 2695/6744 attempts with calls, 4049 no_calls, actual human receipt unverified. Forecast 52342807777 failed atomic publish, dependent audit skipped, recovery 52343301913 refused blind rerun. Core generated Dec8. Current chart 1762dd808556c63c60e45d6e57e78348eb10af98 confirmed 107 ok/1 unavailable, only 471800 zero bars ValueError; indices Dec28 rounded 5139.09/737.70 corroborate https://www.news1.kr/photos/8284195 . AL Robot Dec28 OHLC 25300/29350/24800/26800 corroborates prior record, regular-close vs later volume scope differs (MK 1549427, AlphaSquare 1552174 at 15:58:35). https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://alphasquare.co.kr/home/stock-summary?code=471800 ; https://kr.investing.com/equities/al-robot-co.ltd.-historical-data . No new authenticated exchange raw response or root cause, no repeat source probe or guard relaxation. November 2520 and 20 targets already used. No original file, strict-green, monitor or schedule change. Timing utility not proven; no notification.

## Exact independent output
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "17795112924": {
      "targets": 12,
      "observed": 12,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              0,
              1,
              1
            ],
            [
              0,
              5,
              2
            ],
            [
              1,
              0,
              2
            ]
          ],
          "brier_sum": 7.328115666585179,
          "logloss_sum": 12.259150593584206,
          "correct": 7,
          "accuracy": 0.5833333333333334,
          "brier": 0.610676305548765,
          "logloss": 1.0215958827986837,
          "directions": {
            "down": {
              "actual": 2,
              "calls": 1,
              "hits": 0,
              "missed": 2,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 7,
              "calls": 6,
              "hits": 5,
              "missed": 2,
              "false_calls": 1,
              "recall": 0.7142857142857143,
              "precision": 0.8333333333333334
            },
            "up": {
              "actual": 3,
              "calls": 5,
              "hits": 2,
              "missed": 1,
              "false_calls": 3,
              "recall": 0.6666666666666666,
              "precision": 0.4
            }
          },
          "balanced_accuracy": 0.4603174603174603
        },
        "frequency": {
          "matrix": [
            [
              0,
              1,
              1
            ],
            [
              1,
              4,
              2
            ],
            [
              0,
              1,
              2
            ]
          ],
          "brier_sum": 7.776142283185969,
          "logloss_sum": 12.853990620128252,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6480118569321641,
          "logloss": 1.0711658850106878,
          "directions": {
            "down": {
              "actual": 2,
              "calls": 1,
              "hits": 0,
              "missed": 2,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 7,
              "calls": 6,
              "hits": 4,
              "missed": 3,
              "false_calls": 2,
              "recall": 0.5714285714285714,
              "precision": 0.6666666666666666
            },
            "up": {
              "actual": 3,
              "calls": 5,
              "hits": 2,
              "missed": 1,
              "false_calls": 3,
              "recall": 0.6666666666666666,
              "precision": 0.4
            }
          },
          "balanced_accuracy": 0.41269841269841273
        },
        "adaptive": {
          "matrix": [
            [
              0,
              1,
              1
            ],
            [
              1,
              5,
              1
            ],
            [
              0,
              2,
              1
            ]
          ],
          "brier_sum": 6.806778172585898,
          "logloss_sum": 11.418644386155954,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.5672315143821581,
          "logloss": 0.9515536988463295,
          "directions": {
            "down": {
              "actual": 2,
              "calls": 1,
              "hits": 0,
              "missed": 2,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 7,
              "calls": 8,
              "hits": 5,
              "missed": 2,
              "false_calls": 3,
              "recall": 0.7142857142857143,
              "precision": 0.625
            },
            "up": {
              "actual": 3,
              "calls": 3,
              "hits": 1,
              "missed": 2,
              "false_calls": 2,
              "recall": 0.3333333333333333,
              "precision": 0.3333333333333333
            }
          },
          "balanced_accuracy": 0.34920634920634924
        },
        "movement_then_direction": {
          "matrix": [
            [
              0,
              2,
              0
            ],
            [
              0,
              6,
              1
            ],
            [
              0,
              3,
              0
            ]
          ],
          "brier_sum": 7.651323107145836,
          "logloss_sum": 13.153123909605712,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6376102589288196,
          "logloss": 1.0960936591338093,
          "directions": {
            "down": {
              "actual": 2,
              "calls": 0,
              "hits": 0,
              "missed": 2,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 7,
              "calls": 11,
              "hits": 6,
              "missed": 1,
              "false_calls": 5,
              "recall": 0.8571428571428571,
              "precision": 0.5454545454545454
            },
            "up": {
              "actual": 3,
              "calls": 1,
              "hits": 0,
              "missed": 3,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.2857142857142857
        },
        "balanced_linear": {
          "matrix": [
            [
              1,
              0,
              1
            ],
            [
              0,
              5,
              2
            ],
            [
              0,
              3,
              0
            ]
          ],
          "brier_sum": 8.077364704269378,
          "logloss_sum": 15.698926564032867,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6731137253557815,
          "logloss": 1.3082438803360723,
          "directions": {
            "down": {
              "actual": 2,
              "calls": 1,
              "hits": 1,
              "missed": 1,
              "false_calls": 0,
              "recall": 0.5,
              "precision": 1
            },
            "flat": {
              "actual": 7,
              "calls": 8,
              "hits": 5,
              "missed": 2,
              "false_calls": 3,
              "recall": 0.7142857142857143,
              "precision": 0.625
            },
            "up": {
              "actual": 3,
              "calls": 3,
              "hits": 0,
              "missed": 3,
              "false_calls": 3,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.4047619047619048
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              0,
              0,
              2
            ],
            [
              1,
              5,
              1
            ],
            [
              1,
              1,
              1
            ]
          ],
          "brier_sum": 7.598259976886005,
          "logloss_sum": 12.591940880251355,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.633188331407167,
          "logloss": 1.049328406687613,
          "directions": {
            "down": {
              "actual": 2,
              "calls": 2,
              "hits": 0,
              "missed": 2,
              "false_calls": 2,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 7,
              "calls": 6,
              "hits": 5,
              "missed": 2,
              "false_calls": 1,
              "recall": 0.7142857142857143,
              "precision": 0.8333333333333334
            },
            "up": {
              "actual": 3,
              "calls": 4,
              "hits": 1,
              "missed": 2,
              "false_calls": 3,
              "recall": 0.3333333333333333,
              "precision": 0.25
            }
          },
          "balanced_accuracy": 0.34920634920634924
        }
      },
      "uncertain": 11
    }
  },
  "human_receipt": false,
  "production_published": false,
  "new_model_trials": 0
}
```
