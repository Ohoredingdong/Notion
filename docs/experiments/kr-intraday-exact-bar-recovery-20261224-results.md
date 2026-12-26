# Exact matured KR shadow interval retrieval — measured outcome

Research only. 2026-12-24 13:52 KST. Pinned main cf218e5a3620acd08832d778c00f59e1544c8dd6. Preregistration eb858d5a9a38aada0aa218b8d00db457fffb3881; read-only workflow 777ace4dc32cf5436e0bfe9085c99d0741e662c1. [Run 51512717556](https://github.com/Ohoredingdong/Notion/actions/runs/51512717556), job 159197723959, actual terminal success including original archive integrity, exact six-bar retrieval, independent arithmetic, and artifact upload. [Evidence artifact 17737064723](https://github.com/Ohoredingdong/Notion/actions/runs/51512717556/artifacts/17737064723), registry digest sha256:4f0f931a01dd8c89af3e84cffd676ef50b887349ad25ced270509414bbccfdf4, 58276 bytes, 30-day retention; the new output archive itself has not been independently downloaded in this turn. It contains frozen records, exact normalized endpoint bars/results, and independent-check.json; original source archives were independently digest/CRC and pinned-prefix checked in the successful job. Preserve the original records and errors, never overwrite main. Durable summary below; raw archive permanent preservation not yet verified.

All 16 requested fixed target IDs, across the two earlier rejected-run source archives, had exact 6 contiguous regular-session 5-minute OHLC rows from the same unofficial Yahoo source. Observation collected after target maturity; not independent exchange/venue-authenticated verification. Eight symbols, no call/target exclusions in these cohorts, no imputation. No overlaps versus pinned main or between these two fixed cohorts; no exhaustive across-all-rejected-archive dedup claim. No public delivery, receipt, execution, costs, or new production learning. No new model hypothesis or training, no candidate selection, no prior historical window reuse for tuning. Historical model trial count remains one. These observations are now used diagnostic evidence, not untouched confirmation.

Both cohorts contain zero actual rises (4 down + 4 flat; 1 down + 7 flat). Hence up recall and three-class balanced accuracy are undefined, never 100%. First cohort existing active 4/8, second 3/8, combined descriptive 7/16; not a new operating ledger score. The second cascade 7/8 does not prove two-sided edge; first cascade predicts only flat, captures 0/4 declines. Neither cohort meets per-group acceptance. Frequency comparator outperforms active in accuracy and probability errors in both cohorts. No promotion or completion notice. Original main 423/1051 remains unchanged as far as pinned evidence shows. Collection repair for these isolated matured windows does not resolve the chart publication failure (Invalid stored daily price series, unavailable 471800; core bundle Dec8). No unrelated files or automation changes.

Independent output (matrix rows actual down/flat/up; columns called down/flat/up). All 16 frozen forecasts are present; source-stage raw attempt call rates were 10/40 and 18/40 respectively; source-stage no-calls 30 and 22; these are stage attempt counts, not independent public delivery rates. Uncertainty remains 7/8 and 8/8, not deleted or treated as flat.

```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "17725513728": {
      "targets": 8,
      "observed": 8,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              1,
              2,
              1
            ],
            [
              1,
              3,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 4.797624287074207,
          "logloss_sum": 8.015667191396995,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.5997030358842759,
          "logloss": 1.0019583989246243,
          "directions": {
            "down": {
              "actual": 4,
              "calls": 2,
              "hits": 1,
              "missed": 3,
              "false_calls": 1,
              "recall": 0.25,
              "precision": 0.5
            },
            "flat": {
              "actual": 4,
              "calls": 5,
              "hits": 3,
              "missed": 1,
              "false_calls": 2,
              "recall": 0.75,
              "precision": 0.6
            },
            "up": {
              "actual": 0,
              "calls": 1,
              "hits": 0,
              "missed": 0,
              "false_calls": 1,
              "recall": null,
              "precision": 0
            }
          },
          "balanced_accuracy": null
        },
        "frequency": {
          "matrix": [
            [
              1,
              3,
              0
            ],
            [
              0,
              4,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 4.68483143740987,
          "logloss_sum": 7.786388834049534,
          "correct": 5,
          "accuracy": 0.625,
          "brier": 0.5856039296762338,
          "logloss": 0.9732986042561917,
          "directions": {
            "down": {
              "actual": 4,
              "calls": 1,
              "hits": 1,
              "missed": 3,
              "false_calls": 0,
              "recall": 0.25,
              "precision": 1
            },
            "flat": {
              "actual": 4,
              "calls": 7,
              "hits": 4,
              "missed": 0,
              "false_calls": 3,
              "recall": 1,
              "precision": 0.5714285714285714
            },
            "up": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "adaptive": {
          "matrix": [
            [
              1,
              2,
              1
            ],
            [
              1,
              3,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 4.826776451700062,
          "logloss_sum": 8.050268680293957,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6033470564625077,
          "logloss": 1.0062835850367446,
          "directions": {
            "down": {
              "actual": 4,
              "calls": 2,
              "hits": 1,
              "missed": 3,
              "false_calls": 1,
              "recall": 0.25,
              "precision": 0.5
            },
            "flat": {
              "actual": 4,
              "calls": 5,
              "hits": 3,
              "missed": 1,
              "false_calls": 2,
              "recall": 0.75,
              "precision": 0.6
            },
            "up": {
              "actual": 0,
              "calls": 1,
              "hits": 0,
              "missed": 0,
              "false_calls": 1,
              "recall": null,
              "precision": 0
            }
          },
          "balanced_accuracy": null
        },
        "movement_then_direction": {
          "matrix": [
            [
              0,
              4,
              0
            ],
            [
              0,
              4,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 5.023086848551429,
          "logloss_sum": 8.328489362854828,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6278858560689287,
          "logloss": 1.0410611703568535,
          "directions": {
            "down": {
              "actual": 4,
              "calls": 0,
              "hits": 0,
              "missed": 4,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 4,
              "calls": 8,
              "hits": 4,
              "missed": 0,
              "false_calls": 4,
              "recall": 1,
              "precision": 0.5
            },
            "up": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "balanced_linear": {
          "matrix": [
            [
              3,
              1,
              0
            ],
            [
              2,
              1,
              1
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 5.1913442587315615,
          "logloss_sum": 8.573045820194348,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6489180323414452,
          "logloss": 1.0716307275242936,
          "directions": {
            "down": {
              "actual": 4,
              "calls": 5,
              "hits": 3,
              "missed": 1,
              "false_calls": 2,
              "recall": 0.75,
              "precision": 0.6
            },
            "flat": {
              "actual": 4,
              "calls": 2,
              "hits": 1,
              "missed": 3,
              "false_calls": 1,
              "recall": 0.25,
              "precision": 0.5
            },
            "up": {
              "actual": 0,
              "calls": 1,
              "hits": 0,
              "missed": 0,
              "false_calls": 1,
              "recall": null,
              "precision": 0
            }
          },
          "balanced_accuracy": null
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              3,
              0,
              1
            ],
            [
              2,
              1,
              1
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 5.212708440968589,
          "logloss_sum": 8.615908033451108,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6515885551210736,
          "logloss": 1.0769885041813885,
          "directions": {
            "down": {
              "actual": 4,
              "calls": 5,
              "hits": 3,
              "missed": 1,
              "false_calls": 2,
              "recall": 0.75,
              "precision": 0.6
            },
            "flat": {
              "actual": 4,
              "calls": 1,
              "hits": 1,
              "missed": 3,
              "false_calls": 0,
              "recall": 0.25,
              "precision": 1
            },
            "up": {
              "actual": 0,
              "calls": 2,
              "hits": 0,
              "missed": 0,
              "false_calls": 2,
              "recall": null,
              "precision": 0
            }
          },
          "balanced_accuracy": null
        }
      }
    },
    "17734761928": {
      "targets": 8,
      "observed": 8,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              1,
              0,
              0
            ],
            [
              5,
              2,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 5.2265977734336255,
          "logloss_sum": 8.621743896428125,
          "correct": 3,
          "accuracy": 0.375,
          "brier": 0.6533247216792032,
          "logloss": 1.0777179870535156,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 6,
              "hits": 1,
              "missed": 0,
              "false_calls": 5,
              "recall": 1,
              "precision": 0.16666666666666666
            },
            "flat": {
              "actual": 7,
              "calls": 2,
              "hits": 2,
              "missed": 5,
              "false_calls": 0,
              "recall": 0.2857142857142857,
              "precision": 1
            },
            "up": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            }
          },
          "balanced_accuracy": null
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
              6,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 4.355072981242853,
          "logloss_sum": 7.352237695599999,
          "correct": 6,
          "accuracy": 0.75,
          "brier": 0.5443841226553566,
          "logloss": 0.9190297119499998,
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
              "actual": 7,
              "calls": 7,
              "hits": 6,
              "missed": 1,
              "false_calls": 1,
              "recall": 0.8571428571428571,
              "precision": 0.8571428571428571
            },
            "up": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "adaptive": {
          "matrix": [
            [
              1,
              0,
              0
            ],
            [
              5,
              2,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 5.250407768364345,
          "logloss_sum": 8.642534001002513,
          "correct": 3,
          "accuracy": 0.375,
          "brier": 0.6563009710455431,
          "logloss": 1.0803167501253141,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 6,
              "hits": 1,
              "missed": 0,
              "false_calls": 5,
              "recall": 1,
              "precision": 0.16666666666666666
            },
            "flat": {
              "actual": 7,
              "calls": 2,
              "hits": 2,
              "missed": 5,
              "false_calls": 0,
              "recall": 0.2857142857142857,
              "precision": 1
            },
            "up": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "movement_then_direction": {
          "matrix": [
            [
              1,
              0,
              0
            ],
            [
              1,
              6,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 4.972563626073166,
          "logloss_sum": 8.251626663995992,
          "correct": 7,
          "accuracy": 0.875,
          "brier": 0.6215704532591457,
          "logloss": 1.031453332999499,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 2,
              "hits": 1,
              "missed": 0,
              "false_calls": 1,
              "recall": 1,
              "precision": 0.5
            },
            "flat": {
              "actual": 7,
              "calls": 6,
              "hits": 6,
              "missed": 1,
              "false_calls": 0,
              "recall": 0.8571428571428571,
              "precision": 1
            },
            "up": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "balanced_linear": {
          "matrix": [
            [
              1,
              0,
              0
            ],
            [
              7,
              0,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 5.513154487578332,
          "logloss_sum": 9.037112619401451,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.6891443109472914,
          "logloss": 1.1296390774251814,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 8,
              "hits": 1,
              "missed": 0,
              "false_calls": 7,
              "recall": 1,
              "precision": 0.125
            },
            "flat": {
              "actual": 7,
              "calls": 0,
              "hits": 0,
              "missed": 7,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "up": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            }
          },
          "balanced_accuracy": null
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              1,
              0,
              0
            ],
            [
              5,
              0,
              2
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 5.214235902895458,
          "logloss_sum": 8.604248924713273,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.6517794878619323,
          "logloss": 1.0755311155891591,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 6,
              "hits": 1,
              "missed": 0,
              "false_calls": 5,
              "recall": 1,
              "precision": 0.16666666666666666
            },
            "flat": {
              "actual": 7,
              "calls": 0,
              "hits": 0,
              "missed": 7,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "up": {
              "actual": 0,
              "calls": 2,
              "hits": 0,
              "missed": 0,
              "false_calls": 2,
              "recall": null,
              "precision": 0
            }
          },
          "balanced_accuracy": null
        }
      }
    }
  },
  "human_receipt": false,
  "production_published": false,
  "new_model_trials": 0
}
```
