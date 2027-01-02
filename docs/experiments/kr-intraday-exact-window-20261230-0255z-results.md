# KR Dec30 02:55–03:25 UTC exact-window result (research only)
Preregistered in 59b265efd5f570d5390aa302f78facec93ace4dc, exact-window read-only workflow 91fd53a93ac6170b5ec6b2c006c4d3202fb3ff4f, Actions 52674160533 job 163012304046 success, independent arithmetic at 03:51:11 UTC. Output artifact 18208268379, 31511 bytes, SHA256 cd33e476efc22e93fdde6b27b5d44abb7b7e698dc6308dae11b10109b937b486. Source archive 18203769331, eight fixed target IDs, all eight exact six-bar windows recovered using same unofficial provider, no unavailable, all uncertain. Earliest among reviewed retained archives, not exhaustive. No exchange authenticated bar, quote, human receipt or production publication. No new candidate, no refitting, no tuning or selection, cumulative recent-daily trial one. No credit to operational ledger.
Actual six up, one down, one flat. Active 0/8, 5 down calls all false, 3 flat calls all false; actual ups missed 6/6 (4 down, 2 flat), actual down missed 1/1 (flat). Up precision undefined, down precision 0%. Adaptive same confusion. Frequency and movement_then_direction each 1/8, both captured zero material moves. Balanced linear 1/8, up 1/6 and down 0/1; balanced nonlinear 2/8, up 2/6 and down 0/1. Small correlated single-window sample, not independent per-group eligibility or proof of improvement. No method catches the one actual down. Do not promote a candidate on these results; do not reuse for selection then call confirmation. This is another concrete miss pattern, not a causal feature diagnosis. Core operational score unchanged at last verified 423/1051. No user usefulness alert. Result ZIP still in Actions, permanent retention not yet verified.
Full independent-check:
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18203769331": {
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
              1,
              0,
              0
            ],
            [
              4,
              2,
              0
            ]
          ],
          "brier_sum": 6.0444321703981405,
          "logloss_sum": 9.799165375415912,
          "correct": 0,
          "accuracy": 0,
          "brier": 0.7555540212997676,
          "logloss": 1.224895671926989,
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
              "actual": 1,
              "calls": 3,
              "hits": 0,
              "missed": 1,
              "false_calls": 3,
              "recall": 0,
              "precision": 0
            },
            "up": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": 0
        },
        "frequency": {
          "matrix": [
            [
              0,
              1,
              0
            ],
            [
              0,
              1,
              0
            ],
            [
              1,
              5,
              0
            ]
          ],
          "brier_sum": 6.099880315574288,
          "logloss_sum": 9.927248547156724,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.762485039446786,
          "logloss": 1.2409060683945905,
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
              "actual": 1,
              "calls": 7,
              "hits": 1,
              "missed": 0,
              "false_calls": 6,
              "recall": 1,
              "precision": 0.14285714285714285
            },
            "up": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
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
              1,
              0
            ],
            [
              1,
              0,
              0
            ],
            [
              4,
              2,
              0
            ]
          ],
          "brier_sum": 6.093582902409694,
          "logloss_sum": 9.89784520927152,
          "correct": 0,
          "accuracy": 0,
          "brier": 0.7616978628012118,
          "logloss": 1.23723065115894,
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
              "actual": 1,
              "calls": 3,
              "hits": 0,
              "missed": 1,
              "false_calls": 3,
              "recall": 0,
              "precision": 0
            },
            "up": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            }
          },
          "balanced_accuracy": 0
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
              1,
              0
            ],
            [
              0,
              6,
              0
            ]
          ],
          "brier_sum": 5.792071180003051,
          "logloss_sum": 9.509665209946892,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.7240088975003813,
          "logloss": 1.1887081512433615,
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
              "actual": 1,
              "calls": 8,
              "hits": 1,
              "missed": 0,
              "false_calls": 7,
              "recall": 1,
              "precision": 0.125
            },
            "up": {
              "actual": 6,
              "calls": 0,
              "hits": 0,
              "missed": 6,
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
              1,
              0,
              0
            ],
            [
              5,
              0,
              1
            ]
          ],
          "brier_sum": 5.767896549765161,
          "logloss_sum": 9.442980537141317,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.7209870687206451,
          "logloss": 1.1803725671426646,
          "directions": {
            "down": {
              "actual": 1,
              "calls": 6,
              "hits": 0,
              "missed": 1,
              "false_calls": 6,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 1,
              "calls": 1,
              "hits": 0,
              "missed": 1,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "up": {
              "actual": 6,
              "calls": 1,
              "hits": 1,
              "missed": 5,
              "false_calls": 0,
              "recall": 0.16666666666666666,
              "precision": 1
            }
          },
          "balanced_accuracy": 0.05555555555555555
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              0,
              1,
              0
            ],
            [
              1,
              0,
              0
            ],
            [
              4,
              0,
              2
            ]
          ],
          "brier_sum": 5.625458827912674,
          "logloss_sum": 9.194475060714415,
          "correct": 2,
          "accuracy": 0.25,
          "brier": 0.7031823534890842,
          "logloss": 1.149309382589302,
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
              "actual": 1,
              "calls": 1,
              "hits": 0,
              "missed": 1,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "up": {
              "actual": 6,
              "calls": 2,
              "hits": 2,
              "missed": 4,
              "false_calls": 0,
              "recall": 0.3333333333333333,
              "precision": 1
            }
          },
          "balanced_accuracy": 0.1111111111111111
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
