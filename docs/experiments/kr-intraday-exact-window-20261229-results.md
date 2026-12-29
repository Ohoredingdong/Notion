# Dec29 KR intraday matured research shadow results — no promotion
Preregistered e198fa66f5f4717d76a93504e0737186df7faa7c. Initial workflow 1a2bad5b756ac02049c1323706280203dc977e11, Actions 52428504762 failed before fetching market bars at line 15, ledger SHA guard: research branch blob 90b1591f09a6cf1e6e93bbe2ee43b7960d966d7b differs from immutable main blob 772997e626f93f3b61f9d175dafb896cfe714e47. Reproduced via direct connector file identity and actual failure log; corrected checkout of pinned main and reader path only in 598260591f086f620f6a5f22ed16789632af0b93. Same fixed 8 IDs, target, probabilities and thresholds, no results seen before correction. Corrected [Actions 52428711999](https://github.com/Ohoredingdong/Notion/actions/runs/52428711999) job 162182541344: success; both collection and independent arithmetic steps successful, evidence uploaded. One evidence cohort, one harness correction, zero new model trials. No changes to original evidence, policy, promotion or main.

Original 18100003881 (preserved ZIP previously) SHA/CRC and original ledger prefix verified, 48 probability vectors checked. Earlier same-day KR intraday overlapping targets checked against main and prior preserved archive rows (not exhaustive rejected-run census). Eight exact 00:50–01:20 UTC (09:50–10:20 KST) targets all observed through six consecutive completed five-minute bars from existing unofficial reader at recorded post-target receipt; standard-library independent step verified returns, bands, matrices and probability errors. All 8 uncertain; original stage 20 predictions / 40 attempts (20 no_calls), not actual public or human delivery. Realized counts down 5/flat 1/up 2. Results:
| Method | Correct | Up recall count | Up precision count | Down recall count | Down precision count | Balanced accuracy | Brier | Logloss |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| active | 3/8 | 0/2 | 0/1 (0.00%) | 3/5 | 3/3 | 20.00% | 0.680754 | 1.117612 |
| frequency | 2/8 | 0/2 | 0/0 (undefined) | 1/5 | 1/1 | 40.00% | 0.714832 | 1.167389 |
| adaptive | 4/8 | 0/2 | 0/0 (undefined) | 3/5 | 3/3 | 53.33% | 0.679091 | 1.114745 |
| movement_then_direction | 3/8 | 0/2 | 0/0 (undefined) | 2/5 | 2/2 | 46.67% | 0.678197 | 1.115901 |
| balanced_linear | 4/8 | 0/2 | 0/1 (0.00%) | 4/5 | 4/5 | 26.67% | 0.644747 | 1.068187 |
| balanced_nonlinear | 6/8 | 1/2 | 1/2 (50.00%) | 5/5 | 5/6 | 50.00% | 0.643678 | 1.066048 |

Nonlinear balanced candidate improves both recall values on these 8 events but has only one correct rise, 2 up calls, 6 down calls, down precision worse than active (5/6 vs 3/3), no flat calls; eight different groups and one observed day, not eligible sample per group. No candidate approval, no tuning, no operational credit or causal improvement, no after-cost quote/delivery evidence, no untouched follow-up. Previously used samples remain used. Existing operational 423/1051, 628 errors, 520 missed moves. Latest substantive independent audit 52376787685 verifies same original arithmetic, 0/40 gates, 21 reissues, 22 overlaps, 56 missing, 76 untimely, 2695/6744 attempt calls. Existing full decomposition for exact blob tuple in forward-direction-error-decomposition-772997e-20261220.md, not duplicated.

Result proof [artifact 18106067140](https://github.com/Ohoredingdong/Notion/actions/runs/52428711999/artifacts/18106067140), SHA256 a238a4e0d3abe573a63f9a937c8302561ee06fb03f7b1dd0fa8aca1283ef438f, 31392 bytes, expires 2027-01-28 01:54:19 UTC. Upload verified; no separate download/permanent proof retention claimed. Later rejected archive 18101209436 not used/scored, expires 2027-01-05 01:04:48 UTC. No new source root-cause evidence: chart 1762dd808556c63c60e45d6e57e78348eb10af98 107 OK, only 471800 zero bars ValueError; latest forecast run 52421710733 fails atomic publish, recovery 52422144229 refused blind retry, dependent audit skipped. Public Dec28 crosscheck in preregistration. No authenticated exchange bars, human receipt, actual executable quotes, or cost validation. No utility notification.

## Independent arithmetic output
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18100003881": {
      "targets": 8,
      "observed": 8,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              3,
              2,
              0
            ],
            [
              0,
              0,
              1
            ],
            [
              0,
              2,
              0
            ]
          ],
          "brier_sum": 5.446033355155557,
          "logloss_sum": 8.940897825309646,
          "correct": 3,
          "accuracy": 0.375,
          "brier": 0.6807541693944447,
          "logloss": 1.1176122281637058,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 3,
              "hits": 3,
              "missed": 2,
              "false_calls": 0,
              "recall": 0.6,
              "precision": 1
            },
            "flat": {
              "actual": 1,
              "calls": 4,
              "hits": 0,
              "missed": 1,
              "false_calls": 4,
              "recall": 0,
              "precision": 0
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
          "balanced_accuracy": 0.19999999999999998
        },
        "frequency": {
          "matrix": [
            [
              1,
              4,
              0
            ],
            [
              0,
              1,
              0
            ],
            [
              0,
              2,
              0
            ]
          ],
          "brier_sum": 5.718659529182421,
          "logloss_sum": 9.33911587552198,
          "correct": 2,
          "accuracy": 0.25,
          "brier": 0.7148324411478026,
          "logloss": 1.1673894844402475,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 1,
              "hits": 1,
              "missed": 4,
              "false_calls": 0,
              "recall": 0.2,
              "precision": 1
            },
            "flat": {
              "actual": 1,
              "calls": 7,
              "hits": 1,
              "missed": 0,
              "false_calls": 6,
              "recall": 1,
              "precision": 0.14285714285714285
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
          "balanced_accuracy": 0.39999999999999997
        },
        "adaptive": {
          "matrix": [
            [
              3,
              2,
              0
            ],
            [
              0,
              1,
              0
            ],
            [
              0,
              2,
              0
            ]
          ],
          "brier_sum": 5.432727214017526,
          "logloss_sum": 8.917961207253486,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6790909017521908,
          "logloss": 1.1147451509066857,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 3,
              "hits": 3,
              "missed": 2,
              "false_calls": 0,
              "recall": 0.6,
              "precision": 1
            },
            "flat": {
              "actual": 1,
              "calls": 5,
              "hits": 1,
              "missed": 0,
              "false_calls": 4,
              "recall": 1,
              "precision": 0.2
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
          "balanced_accuracy": 0.5333333333333333
        },
        "movement_then_direction": {
          "matrix": [
            [
              2,
              3,
              0
            ],
            [
              0,
              1,
              0
            ],
            [
              0,
              2,
              0
            ]
          ],
          "brier_sum": 5.425578747227686,
          "logloss_sum": 8.92720948234576,
          "correct": 3,
          "accuracy": 0.375,
          "brier": 0.6781973434034607,
          "logloss": 1.11590118529322,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 2,
              "hits": 2,
              "missed": 3,
              "false_calls": 0,
              "recall": 0.4,
              "precision": 1
            },
            "flat": {
              "actual": 1,
              "calls": 6,
              "hits": 1,
              "missed": 0,
              "false_calls": 5,
              "recall": 1,
              "precision": 0.16666666666666666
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
          "balanced_accuracy": 0.4666666666666666
        },
        "balanced_linear": {
          "matrix": [
            [
              4,
              1,
              0
            ],
            [
              0,
              0,
              1
            ],
            [
              1,
              1,
              0
            ]
          ],
          "brier_sum": 5.157972226831118,
          "logloss_sum": 8.545495424108248,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6447465283538898,
          "logloss": 1.068186928013531,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 5,
              "hits": 4,
              "missed": 1,
              "false_calls": 1,
              "recall": 0.8,
              "precision": 0.8
            },
            "flat": {
              "actual": 1,
              "calls": 2,
              "hits": 0,
              "missed": 1,
              "false_calls": 2,
              "recall": 0,
              "precision": 0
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
          "balanced_accuracy": 0.26666666666666666
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              5,
              0,
              0
            ],
            [
              0,
              0,
              1
            ],
            [
              1,
              0,
              1
            ]
          ],
          "brier_sum": 5.149427821736816,
          "logloss_sum": 8.528383665032901,
          "correct": 6,
          "accuracy": 0.75,
          "brier": 0.643678477717102,
          "logloss": 1.0660479581291127,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 6,
              "hits": 5,
              "missed": 0,
              "false_calls": 1,
              "recall": 1,
              "precision": 0.8333333333333334
            },
            "flat": {
              "actual": 1,
              "calls": 0,
              "hits": 0,
              "missed": 1,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "up": {
              "actual": 2,
              "calls": 2,
              "hits": 1,
              "missed": 1,
              "false_calls": 1,
              "recall": 0.5,
              "precision": 0.5
            }
          },
          "balanced_accuracy": 0.5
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
