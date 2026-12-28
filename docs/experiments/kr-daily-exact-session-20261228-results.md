# Dec28 KR exact daily session results (research only)
Preregistration e4e308b235152a903451601188b8edb3bca7da54, workflow e816c63a37da417e0a396720ef9a37d8a9391367. Actual [run 52251405052](https://github.com/Ohoredingdong/Notion/actions/runs/52251405052), job 161583299481 completed all collection, separate arithmetic and upload steps successfully at 07:52 UTC. Original archive digest/CRC, original ledger prefix, eight exact frozen IDs, time ordering, 48 vectors and no same-mode overlap against published ledger verified. Eight exact completed Dec28 session bars fetched once each, none unavailable. Reference checked archives do not exhaust all unpublished reissues. Pre-frozen active 2 down/6 flat/0 up, all 8 uncertain per original freeze record. Actual 3 down/4 flat/1 up. Active 4/8; down recall 1/3, precision 1/2; up recall zero, precision null. All other candidates also miss the one actual rise. Movement_then_direction 4/8 by calling all flat. Balanced nonlinear 4/8 and lower Brier but no direction recall improvement. No model promotion or new recipe; 8 research-only observations, not added to operating ledger or new learning credit. No exchange-authenticated input, human receipt, executable quotes, cost-adjusted edge or untouched confirmation. Same-provider data; one day, small correlated cohort. No selection on this cohort. Raw result artifact [18030119821](https://github.com/Ohoredingdong/Notion/actions/runs/52251405052/artifacts/18030119821), registry SHA256 746c8e3dd0789ad797966f69b589dd4425766d66c5c2ebe99a2dbb3b3df00dce, 32901 bytes; expires 2027-01-27 07:52:25 UTC. Contains frozen.json, results.json, independent-check.json. Registry upload confirmed; no local download or durable binary preservation claimed yet.

Pinned main 5b2b46e41ca4bbfdec6aec6fb756983ce31a789a: independent JS recomputation of 1051 linked rows returned no discrepancies on fixed band/return/argmax/Brier, matrix [[44,230,65],[55,341,53],[23,202,38]], Brier .6562377640302708, 423 correct, 628 incorrect, 2695/6744 calls and 4049 no calls, zero human receipts. Prior independent audit 52202820124 actual log confirms 21 reissues, 22 overlaps, 56 missing, 76 untimely, 0/40 sample-gate groups; dependent audit 52235820009 skipped and recovery 52235820076 job 161533786157 retry=false needs_diagnosis_not_blind_rerun. Latest forecast 52235543665 failed atomic publication, standalone accuracy 52239570281 failed same daily series guard. Chart still 107 ok/1 unavailable (471800 zero bars ValueError), indices Dec24; Dec28 public closes confirmed in Yonhap (5139.09/737.70), AL Robot closing price 26800 corroborated but high discrepancy (29200 historical Investing row vs 29350 headline and EToday). No authorized direct source or new root cause. No unsafe patch, no repeat of prior failed source probes; no original file, policy, monitor or schedule change. US Dec28 future target still pending. Original score retained. No user utility alert.
Sources: https://www.yna.co.kr/view/AKR20261228119600008 ; https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=471800 .

## Independent checker output
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "17748447623": {
      "targets": 8,
      "observed": 8,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              1,
              2,
              0
            ],
            [
              1,
              3,
              0
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 5.4695431354760675,
          "logloss_sum": 9.000677540695818,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6836928919345084,
          "logloss": 1.1250846925869773,
          "directions": {
            "down": {
              "actual": 3,
              "calls": 2,
              "hits": 1,
              "missed": 2,
              "false_calls": 1,
              "recall": 0.3333333333333333,
              "precision": 0.5
            },
            "flat": {
              "actual": 4,
              "calls": 6,
              "hits": 3,
              "missed": 1,
              "false_calls": 3,
              "recall": 0.75,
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
          "balanced_accuracy": 0.3611111111111111
        },
        "frequency": {
          "matrix": [
            [
              0,
              3,
              0
            ],
            [
              1,
              3,
              0
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 5.132792654550021,
          "logloss_sum": 8.475534651473026,
          "correct": 3,
          "accuracy": 0.375,
          "brier": 0.6415990818187526,
          "logloss": 1.0594418314341283,
          "directions": {
            "down": {
              "actual": 3,
              "calls": 2,
              "hits": 0,
              "missed": 3,
              "false_calls": 2,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 4,
              "calls": 6,
              "hits": 3,
              "missed": 1,
              "false_calls": 3,
              "recall": 0.75,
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
          "balanced_accuracy": 0.25
        },
        "adaptive": {
          "matrix": [
            [
              0,
              2,
              1
            ],
            [
              0,
              1,
              3
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 5.443874336825969,
          "logloss_sum": 9.022214618731427,
          "correct": 1,
          "accuracy": 0.125,
          "brier": 0.6804842921032461,
          "logloss": 1.1277768273414284,
          "directions": {
            "down": {
              "actual": 3,
              "calls": 0,
              "hits": 0,
              "missed": 3,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 4,
              "calls": 4,
              "hits": 1,
              "missed": 3,
              "false_calls": 3,
              "recall": 0.25,
              "precision": 0.25
            },
            "up": {
              "actual": 1,
              "calls": 4,
              "hits": 0,
              "missed": 1,
              "false_calls": 4,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.08333333333333333
        },
        "movement_then_direction": {
          "matrix": [
            [
              0,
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
              1,
              0
            ]
          ],
          "brier_sum": 5.2639955915815895,
          "logloss_sum": 8.662440404092443,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6579994489476987,
          "logloss": 1.0828050505115554,
          "directions": {
            "down": {
              "actual": 3,
              "calls": 0,
              "hits": 0,
              "missed": 3,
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
              3,
              0
            ],
            [
              0,
              2,
              2
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 5.38573495294397,
          "logloss_sum": 8.835763719685,
          "correct": 2,
          "accuracy": 0.25,
          "brier": 0.6732168691179963,
          "logloss": 1.104470464960625,
          "directions": {
            "down": {
              "actual": 3,
              "calls": 0,
              "hits": 0,
              "missed": 3,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 4,
              "calls": 6,
              "hits": 2,
              "missed": 2,
              "false_calls": 4,
              "recall": 0.5,
              "precision": 0.3333333333333333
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
          "balanced_accuracy": 0.16666666666666666
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              1,
              2,
              0
            ],
            [
              0,
              3,
              1
            ],
            [
              1,
              0,
              0
            ]
          ],
          "brier_sum": 4.993313136801306,
          "logloss_sum": 8.32141224815126,
          "correct": 4,
          "accuracy": 0.5,
          "brier": 0.6241641421001632,
          "logloss": 1.0401765310189075,
          "directions": {
            "down": {
              "actual": 3,
              "calls": 2,
              "hits": 1,
              "missed": 2,
              "false_calls": 1,
              "recall": 0.3333333333333333,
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
              "actual": 1,
              "calls": 1,
              "hits": 0,
              "missed": 1,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            }
          },
          "balanced_accuracy": 0.3611111111111111
        }
      }
    }
  },
  "human_receipt": false,
  "production_published": false,
  "new_model_trials": 0
}
```
