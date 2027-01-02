# Dec31 US intraday frozen shadow results — Jan1 2027 KST

Preregistered 75996e10759cb35bb5114aa70c4b1c598f9f54e7 before source calls; workflow 65da8aad8105e1b89041f54ff99530c65347e420, pinned main 4b6991f2a2991bc17683630e0a8d935224b14dd6. Actions 53011785415 job 164143155591 completed successfully, all 12 exact six-bar intervals retrieved, independent Python arithmetic/chronology checks passed. Ten equities Dec31 16:20–16:50 UTC and two indices 16:15–16:45 UTC. Original rejected archive 18342401095 was committed/preserved before target, prior overlap review covered 24 archives, not exhaustive. Eight KR reissues/pending targets excluded by frozen manifest, not outcomes. All 8 uncertain rows included. 12/12 observed, 0 unavailable; this is fixed cohort coverage, not all market opportunities. No refit, new model recipe, threshold adjustment or selection. Independent JS rechecked 164 aggregate assertions against job JSON (not independent raw exchange price collection).

Rows actual, columns predicted: down/flat/up. Actual 6/5/1. Down and up recall ; precision shown separately.

| Method | Matrix | Correct | Down recall ; precision | Up recall ; precision | Balanced accuracy | Brier | Log loss |
|---|---|---:|---|---|---:|---:|---:|
| active | [[0,6,0],[0,5,0],[0,1,0]] | 5/12 | 0/6 ; undefined | 0/1 ; undefined | 0.333333 | 0.621913 | 1.026384 |
| frequency | [[0,6,0],[0,5,0],[0,1,0]] | 5/12 | 0/6 ; undefined | 0/1 ; undefined | 0.333333 | 0.606378 | 1.009888 |
| adaptive | [[0,6,0],[0,5,0],[0,1,0]] | 5/12 | 0/6 ; undefined | 0/1 ; undefined | 0.333333 | 0.616276 | 1.018629 |
| movement_then_direction | [[0,6,0],[1,4,0],[0,1,0]] | 4/12 | 0/6 ; 0/1 | 0/1 ; undefined | 0.266667 | 0.676723 | 1.102064 |
| balanced_linear | [[4,1,1],[3,2,0],[0,1,0]] | 6/12 | 4/6 ; 4/7 | 0/1 ; 0/1 | 0.355556 | 0.662534 | 1.096559 |
| balanced_nonlinear | [[4,2,0],[2,2,1],[1,0,0]] | 6/12 | 4/6 ; 4/7 | 0/1 ; 0/1 | 0.355556 | 0.659673 | 1.089303 |

Active, frequency and adaptive predicted all flat; active missed all 7 actual material moves. Both balanced variants recover 4/6 downs but miss the sole rise, with one false up and three false down signals each; both probability losses worsen relative to active. Movement_then_direction is worse on accuracy and both losses; no dual direction improvement. One day/target per group is insufficient; no promotion. The cohort is now consumed, not an untouched confirmation. November 2520 historical and 20 shadow targets and earlier Dec30 results remain consumed. Cumulative recent-daily candidate recipe count one; this run new candidate experiments zero.

Artifact 18349216402, 46592 bytes, sha256:aa6bafee54d29fe4957f8eb442e582e3a344bc22c8eaebff3cbb6c77a392f004, expires 2027-01-30T17:52:09Z; upload digest and registry match; separate raw download/retention verification is not yet claimed. https://github.com/Ohoredingdong/Notion/actions/runs/53011785415/artifacts/18349216402 .

Independent JS on immutable original ledger/outcomes/learning event IDs recomputed 1051 scored, 423 correct, Brier 0.6562377640302708, zero missing/duplicate IDs, direction/return mismatch or tested chronology violation, zero human-receipt rows. Original five stream blob hashes unchanged. 40.2474% original operational rate, no score replacement, no new operational learning. Research and original scores separate. Latest main 94076038b5aa0d176b88138c7c542541a6ccfb61 differs only market and stock dashboard files from pinned main. Core Dec8. Substantive forecast 52993625964 staged 20 predictions and 20 updates then failed atomic publish (Invalid stored daily price series). Independent audit 52955923393 reports 0/40 sample gates, 21 reissues, 22 overlaps, 56 missing, 76 untimely; 6744 attempts, 4049 no-calls. Actual recovery 52926839803 declined blind retry. Accuracy audit 53002232334 failed same integrity gate. Chart 3835618bc77b918b6391dab2fa5626b0e42c0913: 107/108 OK, sole 471800 zero bars/ValueError. No authorized new upstream trace; public Dec30 OHLC 29900/34300/29150/30950 consistent, volume scope differs (https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://markets.hankyung.com/stock/471800/chart ; https://stock.mk.co.kr/price/foreigner/KR7471800003). KR index closes 5177.80/779.11 externally corroborated https://www.news1.kr/photos/8288343, not raw exchange evidence. NYSE Jan1 holiday https://www.nyse.com/trade/hours-calendars; KR next session Jan4. No production/main/policy/strict-green/other schedule changes, no new trading recommendation, no human receipt, authenticated exchange bars, executable quotes, after-cost edge or untouched follow-up. No usefulness notification.

Original job aggregate:
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18342401095": {
      "targets": 12,
      "observed": 12,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              0,
              6,
              0
            ],
            [
              0,
              5,
              0
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 7.462957852030892,
          "logloss_sum": 12.316612481464546,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6219131543359077,
          "logloss": 1.0263843734553788,
          "directions": {
            "down": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 5,
              "calls": 12,
              "hits": 5,
              "missed": 0,
              "false_calls": 7,
              "recall": 1,
              "precision": 0.4166666666666667
            },
            "up": {
              "actual": 1,
              "calls": 0,
              "hits": 0,
              "missed": 1,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": 0.3333333333333333
        },
        "frequency": {
          "matrix": [
            [
              0,
              6,
              0
            ],
            [
              0,
              5,
              0
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 7.276540145242997,
          "logloss_sum": 12.11865570438441,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6063783454369164,
          "logloss": 1.0098879753653676,
          "directions": {
            "down": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 5,
              "calls": 12,
              "hits": 5,
              "missed": 0,
              "false_calls": 7,
              "recall": 1,
              "precision": 0.4166666666666667
            },
            "up": {
              "actual": 1,
              "calls": 0,
              "hits": 0,
              "missed": 1,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": 0.3333333333333333
        },
        "adaptive": {
          "matrix": [
            [
              0,
              6,
              0
            ],
            [
              0,
              5,
              0
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 7.395315094275996,
          "logloss_sum": 12.223546414291391,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.616276257856333,
          "logloss": 1.0186288678576159,
          "directions": {
            "down": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 5,
              "calls": 12,
              "hits": 5,
              "missed": 0,
              "false_calls": 7,
              "recall": 1,
              "precision": 0.4166666666666667
            },
            "up": {
              "actual": 1,
              "calls": 0,
              "hits": 0,
              "missed": 1,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": 0.3333333333333333
        },
        "movement_then_direction": {
          "matrix": [
            [
              0,
              6,
              0
            ],
            [
              1,
              4,
              0
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 8.120680232006208,
          "logloss_sum": 13.224769629859239,
          "correct": 4,
          "accuracy": 0.3333333333333333,
          "brier": 0.676723352667184,
          "logloss": 1.1020641358216032,
          "directions": {
            "down": {
              "actual": 6,
              "calls": 1,
              "hits": 0,
              "missed": 6,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 5,
              "calls": 11,
              "hits": 4,
              "missed": 1,
              "false_calls": 7,
              "recall": 0.8,
              "precision": 0.36363636363636365
            },
            "up": {
              "actual": 1,
              "calls": 0,
              "hits": 0,
              "missed": 1,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": 0.26666666666666666
        },
        "balanced_linear": {
          "matrix": [
            [
              4,
              1,
              1
            ],
            [
              3,
              2,
              0
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 7.950413452274924,
          "logloss_sum": 13.158712511472128,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6625344543562437,
          "logloss": 1.0965593759560106,
          "directions": {
            "down": {
              "actual": 6,
              "calls": 7,
              "hits": 4,
              "missed": 2,
              "false_calls": 3,
              "recall": 0.6666666666666666,
              "precision": 0.5714285714285714
            },
            "flat": {
              "actual": 5,
              "calls": 4,
              "hits": 2,
              "missed": 3,
              "false_calls": 2,
              "recall": 0.4,
              "precision": 0.5
            },
            "up": {
              "actual": 1,
              "calls": 1,
              "hits": 0,
              "missed": 1,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.35555555555555557
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              4,
              2,
              0
            ],
            [
              2,
              2,
              1
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 7.916079506582809,
          "logloss_sum": 13.071634318045918,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6596732922152341,
          "logloss": 1.08930285983716,
          "directions": {
            "down": {
              "actual": 6,
              "calls": 7,
              "hits": 4,
              "missed": 2,
              "false_calls": 3,
              "recall": 0.6666666666666666,
              "precision": 0.5714285714285714
            },
            "flat": {
              "actual": 5,
              "calls": 4,
              "hits": 2,
              "missed": 3,
              "false_calls": 2,
              "recall": 0.4,
              "precision": 0.5
            },
            "up": {
              "actual": 1,
              "calls": 1,
              "hits": 0,
              "missed": 1,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.35555555555555557
        }
      },
      "uncertain": 8,
      "coverage": 1
    }
  },
  "human_receipt": false,
  "production_published": false,
  "new_model_trials": 0
}
```
