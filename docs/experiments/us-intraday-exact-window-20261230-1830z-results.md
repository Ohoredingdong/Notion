# Dec30 18:30–19:00 UTC US intraday — exact frozen shadow outcomes, research only

Preregistered before source requests: 70f9519bcc2ebedf3ca6e918d5477db635c746d8; workflow a359f5f29a919643f7b37062a5166cb589032a3e; pinned main 9d5e0e6205e648287118391c43052a65b5b3e2be. The two commits add only registration and one branch-triggered outcome-check workflow, no modifications/deletions. Actual Actions 52837668504 job 163563001594 completed all stages; collection completed 2026-12-30T20:52:55Z, independent calculation at 20:52:55.782131Z. Original pre-target artifact 18264137774 digest/prefix/ID/time/band/probability checks passed. All twelve exact six-bar windows recovered using pinned existing Yahoo reader (same unofficial provider, not independent exchange prices); no alternate interval or new fit. All 12 observed, 0 unavailable, 9 uncertain retained, 0 withheld within this selected frozen cohort; not overall opportunity coverage. Reviewed overlaps limited to 18 archives. No human or public delivery, executable quotes or after-cost trading proof. Independent Python exact interval arithmetic succeeded; separate JS 162 aggregate assertions matched actual job JSON. Same pre-existing 6 frozen methods, one target/day per group.

Rows actual and columns predicted, down/flat/up; actual counts 5/6/1. Precision denominator zero = undefined.

| Method | Confusion matrix | Correct | Down recall / precision | Up recall / precision | Balanced accuracy | Brier | Log loss |
|---|---|---|---|---|---:|---:|---:|
| active | [[1,4,0],[1,4,1],[1,0,0]] | 5/12 | 1/5 / 1/3 | 0/1 / 0/1 | 0.288889 | 0.672316 | 1.094441 |
| frequency | [[0,5,0],[0,6,0],[0,1,0]] | 6/12 | 0/5 / undefined | 0/1 / undefined | 0.333333 | 0.646444 | 1.050531 |
| adaptive | [[1,4,0],[1,4,1],[1,0,0]] | 5/12 | 1/5 / 1/3 | 0/1 / 0/1 | 0.288889 | 0.671676 | 1.093056 |
| movement_then_direction | [[1,4,0],[0,6,0],[1,0,0]] | 7/12 | 1/5 / 1/2 | 0/1 / undefined | 0.400000 | 0.670026 | 1.095437 |
| balanced_linear | [[3,0,2],[5,0,1],[1,0,0]] | 3/12 | 3/5 / 3/9 | 0/1 / 0/3 | 0.200000 | 0.700603 | 1.142275 |
| balanced_nonlinear | [[4,0,1],[2,2,2],[1,0,0]] | 6/12 | 4/5 / 4/7 | 0/1 / 0/3 | 0.377778 | 0.684141 | 1.112445 |

Active missed 5 of 6 material moves (4 down as flat, 1 up as opposite). All six methods miss the sole actual rise. movement_then_direction has 7/12 vs active 5/12 but gains arise from flat hits; up calls zero, same down recall, worse log loss. balanced_nonlinear down recall 4/5 vs 1/5, down precision 4/7 vs 1/3, but up recall zero, Brier/log loss worse; balanced_linear similarly fails. No simultaneous directional improvement. No selection/tuning on this cohort or candidate promotion; this cohort now used, not an untouched confirmation. No new model hypothesis; cumulative #147 recipe count one; 2520 historical and November 20 already used.

Result artifact 18274874464, 46297 bytes, sha256:a1f4857bc51ecfbbef75384a6fe341ee60a42e9c2a5cb8cddc490b5e63c4e769, expires 2027-01-29T20:52:55Z; registry and successful upload verified, not separately downloaded/hashed or permanently retained in this run. https://github.com/Ohoredingdong/Notion/actions/runs/52837668504/artifacts/18274874464. Raw bars/frozen vectors/results retained in artifact. Operational score remains 423/1051, 628 errors; no new operational publication, original learning credit or model replacement. Prior main forecast failed publication, audit skipped, recovery refused blind rerun as recorded in preregistration. 471800 chart unavailable; no new source repair. Actual exchange/receipt/quotes/cost/independent follow-up gates remain unmet, 0/40 minimum groups in latest substantive operating audit. No utility acceptance or safety threshold changes.

Machine-readable aggregate from actual job log:
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18264137774": {
      "targets": 12,
      "observed": 12,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              1,
              4,
              0
            ],
            [
              1,
              4,
              1
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 8.067791672418332,
          "logloss_sum": 13.13329606312893,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6723159727015277,
          "logloss": 1.0944413385940774,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 3,
              "hits": 1,
              "missed": 4,
              "false_calls": 2,
              "recall": 0.2,
              "precision": 0.3333333333333333
            },
            "flat": {
              "actual": 6,
              "calls": 8,
              "hits": 4,
              "missed": 2,
              "false_calls": 4,
              "recall": 0.6666666666666666,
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
          "balanced_accuracy": 0.2888888888888889
        },
        "frequency": {
          "matrix": [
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
              1,
              0
            ]
          ],
          "brier_sum": 7.757332097487799,
          "logloss_sum": 12.606369381253645,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6464443414573166,
          "logloss": 1.0505307817711371,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 0,
              "hits": 0,
              "missed": 5,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 6,
              "calls": 12,
              "hits": 6,
              "missed": 0,
              "false_calls": 6,
              "recall": 1,
              "precision": 0.5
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
              1,
              4,
              0
            ],
            [
              1,
              4,
              1
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 8.060117148763242,
          "logloss_sum": 13.116669515452976,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6716764290636035,
          "logloss": 1.0930557929544147,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 3,
              "hits": 1,
              "missed": 4,
              "false_calls": 2,
              "recall": 0.2,
              "precision": 0.3333333333333333
            },
            "flat": {
              "actual": 6,
              "calls": 8,
              "hits": 4,
              "missed": 2,
              "false_calls": 4,
              "recall": 0.6666666666666666,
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
          "balanced_accuracy": 0.2888888888888889
        },
        "movement_then_direction": {
          "matrix": [
            [
              1,
              4,
              0
            ],
            [
              0,
              6,
              0
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 8.0403158589338,
          "logloss_sum": 13.145244927822272,
          "correct": 7,
          "accuracy": 0.5833333333333334,
          "brier": 0.6700263215778167,
          "logloss": 1.0954370773185227,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 2,
              "hits": 1,
              "missed": 4,
              "false_calls": 1,
              "recall": 0.2,
              "precision": 0.5
            },
            "flat": {
              "actual": 6,
              "calls": 10,
              "hits": 6,
              "missed": 0,
              "false_calls": 4,
              "recall": 1,
              "precision": 0.6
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
          "balanced_accuracy": 0.39999999999999997
        },
        "balanced_linear": {
          "matrix": [
            [
              3,
              0,
              2
            ],
            [
              5,
              0,
              1
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 8.407234191217373,
          "logloss_sum": 13.707302433934949,
          "correct": 3,
          "accuracy": 0.25,
          "brier": 0.7006028492681144,
          "logloss": 1.1422752028279124,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 9,
              "hits": 3,
              "missed": 2,
              "false_calls": 6,
              "recall": 0.6,
              "precision": 0.3333333333333333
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
              "actual": 1,
              "calls": 3,
              "hits": 0,
              "missed": 1,
              "false_calls": 3,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.19999999999999998
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              4,
              0,
              1
            ],
            [
              2,
              2,
              2
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 8.209689178756525,
          "logloss_sum": 13.349336997999547,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6841407648963771,
          "logloss": 1.1124447498332957,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 7,
              "hits": 4,
              "missed": 1,
              "false_calls": 3,
              "recall": 0.8,
              "precision": 0.5714285714285714
            },
            "flat": {
              "actual": 6,
              "calls": 2,
              "hits": 2,
              "missed": 4,
              "false_calls": 0,
              "recall": 0.3333333333333333,
              "precision": 1
            },
            "up": {
              "actual": 1,
              "calls": 3,
              "hits": 0,
              "missed": 1,
              "false_calls": 3,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.37777777777777777
        }
      },
      "uncertain": 9,
      "coverage": 1
    }
  },
  "human_receipt": false,
  "production_published": false,
  "new_model_trials": 0
}
```
