# KR Dec30 03:55/04:00 UTC exact-window result — research only
Preregistration 91bff9eb1c583833455065dcf4cb8d746e78936a; workflow 6c9c0bd62c8af7e002cb858577f1c310826975ef; Actions 52682035746, job 163038183778, conclusion success. Exact retrieval and independent arithmetic completed successfully; independent JavaScript matrix/marginal check 18 direction-method combinations, no discrepancies. Result artifact 18212786027, 31234 bytes, registry SHA256 256ad71fbde274cf0518d8515f3c1d3356d9364229144ae2773378cb450850bd, expiry 2027-01-29T04:51:18Z; raw result ZIP permanent retention not independently verified. Frozen original archive 18208931353 already retained. All eight targets recovered, all uncertain, no unavailable within this fixed cohort. Reviewed overlap census not exhaustive; same unofficial provider, not exchange authenticated.
Actual 2 up, 0 down, 6 flat. Active and adaptive 2/8; all five down calls false, both up missed (one down, one flat); up precision undefined, down recall undefined. Frequency 5/8 and movement_then_direction 5/8; cascade captured 1/2 rises with one up call, all three down calls false; frequency captures zero rises and has lower Brier/log loss than cascade. Balanced linear/nonlinear each 1/8, each captures one rise. No actual down in cohort, so no balanced accuracy or proof of both-direction improvement. This small correlated cohort is descriptive, not selection or untouched final confirmation. 8/8 frozen targets supplied, 8/8 uncertain, no unavailable; not live market coverage or user receipt. No new model trial, refit, tuning, promotion, learning credit, or production publication. Cumulative recent-daily recipe one; previous 2520 and 20 November targets remain consumed. Existing operational 423/1051; staged 434/1071 not credited. Core publication failure persists, no new authorized source trace, no repair/guard relaxation, no qualifying utility alert. Main remains unchanged by these research writes.
Full independent-check:
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18208931353": {
      "targets": 8,
      "observed": 8,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              0,
              0,
              0
            ],
            [
              4,
              2,
              0
            ],
            [
              1,
              1,
              0
            ]
          ],
          "brier_sum": 5.682007702099002,
          "logloss_sum": 9.335332769528069,
          "correct": 2,
          "accuracy": 0.25,
          "brier": 0.7102509627623752,
          "logloss": 1.1669165961910086,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 5,
              "hits": 0,
              "missed": 0,
              "false_calls": 5,
              "recall": null,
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
              "actual": 2,
              "calls": 0,
              "hits": 0,
              "missed": 2,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "frequency": {
          "matrix": [
            [
              0,
              0,
              0
            ],
            [
              1,
              5,
              0
            ],
            [
              0,
              2,
              0
            ]
          ],
          "brier_sum": 4.994255036093513,
          "logloss_sum": 8.347142633593094,
          "correct": 5,
          "accuracy": 0.625,
          "brier": 0.6242818795116891,
          "logloss": 1.0433928291991368,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 1,
              "hits": 0,
              "missed": 0,
              "false_calls": 1,
              "recall": null,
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
              "actual": 2,
              "calls": 0,
              "hits": 0,
              "missed": 2,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "adaptive": {
          "matrix": [
            [
              0,
              0,
              0
            ],
            [
              4,
              2,
              0
            ],
            [
              1,
              1,
              0
            ]
          ],
          "brier_sum": 5.708811351664481,
          "logloss_sum": 9.356128414075213,
          "correct": 2,
          "accuracy": 0.25,
          "brier": 0.7136014189580602,
          "logloss": 1.1695160517594017,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 5,
              "hits": 0,
              "missed": 0,
              "false_calls": 5,
              "recall": null,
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
              "actual": 2,
              "calls": 0,
              "hits": 0,
              "missed": 2,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "movement_then_direction": {
          "matrix": [
            [
              0,
              0,
              0
            ],
            [
              2,
              4,
              0
            ],
            [
              1,
              0,
              1
            ]
          ],
          "brier_sum": 5.137330656161288,
          "logloss_sum": 8.489314682769937,
          "correct": 5,
          "accuracy": 0.625,
          "brier": 0.642166332020161,
          "logloss": 1.061164335346242,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 3,
              "hits": 0,
              "missed": 0,
              "false_calls": 3,
              "recall": null,
              "precision": 0
            },
            "flat": {
              "actual": 6,
              "calls": 4,
              "hits": 4,
              "missed": 2,
              "false_calls": 0,
              "recall": 0.6666666666666666,
              "precision": 1
            },
            "up": {
              "actual": 2,
              "calls": 1,
              "hits": 1,
              "missed": 1,
              "false_calls": 0,
              "recall": 0.5,
              "precision": 1
            }
          },
          "balanced_accuracy": null
        },
        "balanced_linear": {
          "matrix": [
            [
              0,
              0,
              0
            ],
            [
              3,
              0,
              3
            ],
            [
              1,
              0,
              1
            ]
          ],
          "brier_sum": 5.9684679550160045,
          "logloss_sum": 9.74737350338989,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.7460584943770006,
          "logloss": 1.2184216879237362,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 4,
              "hits": 0,
              "missed": 0,
              "false_calls": 4,
              "recall": null,
              "precision": 0
            },
            "flat": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "up": {
              "actual": 2,
              "calls": 4,
              "hits": 1,
              "missed": 1,
              "false_calls": 3,
              "recall": 0.5,
              "precision": 0.25
            }
          },
          "balanced_accuracy": null
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              0,
              0,
              0
            ],
            [
              4,
              0,
              2
            ],
            [
              1,
              0,
              1
            ]
          ],
          "brier_sum": 5.5092285508158145,
          "logloss_sum": 9.016076672985198,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.6886535688519768,
          "logloss": 1.1270095841231498,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 5,
              "hits": 0,
              "missed": 0,
              "false_calls": 5,
              "recall": null,
              "precision": 0
            },
            "flat": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
              "false_calls": 0,
              "recall": 0,
              "precision": null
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
          "balanced_accuracy": null
        }
      },
      "uncertain": 8
    }
  },
  "human_receipt": false,
  "production_published": false,
  "new_model_trials": 0
}
```
