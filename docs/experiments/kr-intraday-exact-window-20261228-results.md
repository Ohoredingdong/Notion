# Dec28 KR intraday matured-window results (research only)
Pre-registration commit 3da370fa016c501b84c68bccb8683dc463cc8e22; one-shot workflow fae5acab9932dfb857e6b8e8475d3de74f74187c. Actual run https://github.com/Ohoredingdong/Notion/actions/runs/52227227373 job 161506555682 completed success: eight original exact IDs, original archive digest and immutable ledger prefix checked; 48 frozen probability vectors, no overlap against main or within cohort; prior rejected run reference checked, not exhaustive archive census. Eight exact six-bar windows retrieved once each from same unofficial Yahoo provider and independently recomputed at 04:52 UTC. All eight observed, none missing. Original frozen archive permanently retained in research head 68c0badd804a1dab4fe683f78fb6853ddddf20fd, preservation run 52219962023 success. New raw result artifact 18021593644 (31183 bytes; registry SHA256 5acff84b8c51b8fcaa8451a0c359d17223da1e004fdfba55006bc7778c6b2d38), https://github.com/Ohoredingdong/Notion/actions/runs/52227227373/artifacts/18021593644 , expires 2027-01-27 04:52:32 UTC. Contains frozen.json, results.json and independent-check.json. Raw result artifact not claimed permanently copied or independently downloaded locally in this execution.
Actual 1 up, 1 down, 6 flat. Active 2/8 (25%), 5 false down calls, 0 up calls (precision null), up/down recall both zero, all 8 uncertainty flags retained. Movement_then_direction 6/8 only by calling all flat; not a bidirectional improvement. Balanced linear caught up only, nonlinear down only, neither improves both. Frequency baseline 5/8. No candidate selection or new training. Frozen cohort was never published to production or received by user; no executable quote evidence. This is same-provider research-only observation, not exchange-authenticated prices or independent final confirmation. Public search returned intraday snapshots and estimates, not exact six-bar exchange history (https://www.coincap.co.kr/kr?c=kospi&tf=15m ; https://buywhat.ai/night). Do not fill from these.
Main 65b5617744e9fd2ef3294baa4729093b1600a0c0: independent audit 52202820124 confirmed 423/1051, 0/40 group gates; 2695/6744 calls, 4049 no_calls per prior records. Original scores unchanged. Rejected stage 52215831408 434/1071 includes repeated uncommitted Dec8/9 results, no learning credit. Audit 52215420664 failure, dependent 52216228740 skipped; recovery 52216228786 no blind retry. Chart 2f282153bd99e46ae833fedd93227dda63eaeb77: 107/108 valid, 471800 zero bars; all bar arrays identical to previous bafb192e snapshot; indices Dec24 completed session, today still open. Dec24 OHLC corroborated, scope-dependent volumes and Dec28 intraday data not used to repair daily history (https://alphasquare.co.kr/home/stock-summary?code=471800 ; https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://stock.mk.co.kr/price/foreigner/KR7471800003). FSC V3 metadata remains T+1 after 13:00, no authorized direct response acquired (https://www.data.go.kr/catalog/15094808/openapi.json). No new root cause, no source fix, no repeated prior failing window probes. Dec28 daily targets still pending. No original ledger edits, code promotion, model trials, 2520 or November20 retuning, safety/monitor/schedule changes, new receipt, or usefulness claim. No user notification.

## Exact independent checker output
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18019085492": {
      "targets": 8,
      "observed": 8,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              0,
              1,
              0
            ],
            [
              4,
              2,
              0
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 4.966810203458633,
          "logloss_sum": 8.252703873866436,
          "correct": 2,
          "accuracy": 0.25,
          "brier": 0.6208512754323291,
          "logloss": 1.0315879842333044,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 5,
              "hits": 0,
              "missed": 1,
              "false_calls": 5,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 6,
              "calls": 3,
              "hits": 2,
              "missed": 4,
              "false_calls": 1,
              "recall": 0.3333333333333333,
              "precision": 0.6666666666666666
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
          "balanced_accuracy": 0.1111111111111111
        },
        "frequency": {
          "matrix": [
            [
              0,
              1,
              0
            ],
            [
              1,
              5,
              0
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 4.728059651654749,
          "logloss_sum": 7.867035753910992,
          "correct": 5,
          "accuracy": 0.625,
          "brier": 0.5910074564568436,
          "logloss": 0.983379469238874,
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
              "actual": 6,
              "calls": 7,
              "hits": 5,
              "missed": 1,
              "false_calls": 2,
              "recall": 0.8333333333333334,
              "precision": 0.7142857142857143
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
          "balanced_accuracy": 0.2777777777777778
        },
        "adaptive": {
          "matrix": [
            [
              0,
              1,
              0
            ],
            [
              4,
              2,
              0
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 4.999193491926173,
          "logloss_sum": 8.29317890965062,
          "correct": 2,
          "accuracy": 0.25,
          "brier": 0.6248991864907716,
          "logloss": 1.0366473637063276,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 5,
              "hits": 0,
              "missed": 1,
              "false_calls": 5,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 6,
              "calls": 3,
              "hits": 2,
              "missed": 4,
              "false_calls": 1,
              "recall": 0.3333333333333333,
              "precision": 0.6666666666666666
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
          "balanced_accuracy": 0.1111111111111111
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
              6,
              0
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 5.018315178224459,
          "logloss_sum": 8.32079119145371,
          "correct": 6,
          "accuracy": 0.75,
          "brier": 0.6272893972780573,
          "logloss": 1.0400988989317137,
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
              "actual": 6,
              "calls": 8,
              "hits": 6,
              "missed": 0,
              "false_calls": 2,
              "recall": 1,
              "precision": 0.75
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
        "balanced_linear": {
          "matrix": [
            [
              0,
              1,
              0
            ],
            [
              4,
              0,
              2
            ],
            [
              0,
              0,
              1
            ]
          ],
          "brier_sum": 5.4521122768797445,
          "logloss_sum": 8.960182993869868,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.6815140346099681,
          "logloss": 1.1200228742337335,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 4,
              "hits": 0,
              "missed": 1,
              "false_calls": 4,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 6,
              "calls": 1,
              "hits": 0,
              "missed": 6,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "up": {
              "actual": 1,
              "calls": 3,
              "hits": 1,
              "missed": 0,
              "false_calls": 2,
              "recall": 1,
              "precision": 0.3333333333333333
            }
          },
          "balanced_accuracy": 0.3333333333333333
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              1,
              0,
              0
            ],
            [
              4,
              0,
              2
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 5.54924675119373,
          "logloss_sum": 9.079200450863482,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.6936558438992162,
          "logloss": 1.1349000563579352,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 5,
              "hits": 1,
              "missed": 0,
              "false_calls": 4,
              "recall": 1,
              "precision": 0.2
            },
            "flat": {
              "actual": 6,
              "calls": 1,
              "hits": 0,
              "missed": 6,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "up": {
              "actual": 1,
              "calls": 2,
              "hits": 0,
              "missed": 1,
              "false_calls": 2,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.3333333333333333
        }
      }
    }
  },
  "human_receipt": false,
  "production_published": false,
  "new_model_trials": 0
}
```
