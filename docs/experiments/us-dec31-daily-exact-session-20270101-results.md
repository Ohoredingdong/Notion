# Dec31 US daily exact-session frozen shadow results — Jan1 2027 KST

Preregistered 46e6874d814bc6076186d3808f03e41ff53ed740; workflow a79bc5e510cc369d6273a3a453666a41618d7099; pinned main 6abd479c01eb0e40adc449ebe2d94b250ee4cbee. [Actions 53058032513](https://github.com/Ohoredingdong/Notion/actions/runs/53058032513) job 164295923300 completed successfully, all 12 exact Dec31 US daily regular-session OHLC records retrieved from existing unofficial provider. Artifact 18287272819 was frozen before target (2026-12-30T23:34:04Z). All original prediction IDs, six vectors and thresholds preserved; archived overlap scan and immutable ledger prefix checks passed. All 12 uncertain calls counted, no unavailable rows. This is one correlated session, not twelve independent days, and daily/intraday modes are not pooled. No new model experiment, refit or production credit. Row actual/column predicted = down, flat, up.

| Method | Matrix | Correct | Down recall; precision | Up recall; precision | Brier | Log loss |
|---|---|---:|---|---|---:|---:|
| active | [[1,3,1],[2,4,1],[0,0,0]] | 5/12 | 1/5; 1/3 | undefined; 0/2 | 0.661690 | 1.092530 |
| frequency | [[0,3,2],[1,4,2],[0,0,0]] | 4/12 | 0/5; 0/1 | undefined; 0/4 | 0.672382 | 1.109973 |
| adaptive | [[1,4,0],[1,4,2],[0,0,0]] | 5/12 | 1/5; 1/2 | undefined; 0/2 | 0.622974 | 1.033492 |
| movement_then_direction | [[0,5,0],[0,7,0],[0,0,0]] | 7/12 | 0/5; undefined | undefined; undefined | 0.621398 | 1.031453 |
| balanced_linear | [[2,3,0],[2,3,2],[0,0,0]] | 5/12 | 2/5; 2/4 | undefined; 0/2 | 0.650460 | 1.074921 |
| balanced_nonlinear | [[2,2,1],[3,2,2],[0,0,0]] | 4/12 | 2/5; 2/5 | undefined; 0/3 | 0.684571 | 1.124754 |

Actual distribution 5 down/7 flat/0 up: up recall and balanced accuracy undefined. Active misses four of five declines (three flat and one opposite up). Cascade's 7/12 vs active 5/12 is all flat, capturing no declines. Balanced linear catches two of five downs versus one for active, same total accuracy, both probability losses lower; but two false up calls and no actual rise for validation. Balanced nonlinear probability losses worsen and accuracy falls. No dual-direction pass, no promotion, no selection. This cohort is consumed and cannot become untouched follow-up. Previously used 2520 historical and November 20 prospective targets, prior daily/intraday cohorts remain separate. Cumulative recent-daily candidate recipe count one; new recipe trials zero. Independent JS rechecked 162 aggregate assertions; same-source OHLC arithmetic is not authenticated external exchange prices. Original proof artifact [18367178983](https://github.com/Ohoredingdong/Notion/actions/runs/53058032513/artifacts/18367178983), 46219 bytes, SHA256 e06346dea2c92d178eebfd671697b064a787506a9c97d0982d92907ba7989fe2, expires 2027-01-30T23:52:10Z. Durable archive retention separate, not yet claimed.

Independent original ledger outcome/learning/first-public join: 1051 scored, 423 correct, 628 wrong, no missing or duplicate learning IDs or tested chronology failures. Brier 0.6562377640302708. Actual/forecast matrices: KR intraday [[8,101,3],[4,118,3],[2,72,2]]; US intraday [[6,48,6],[10,121,11],[2,57,3]]; US daily [[19,42,43],[33,44,32],[15,32,22]]; KR daily [[11,39,13],[8,58,7],[4,41,11]]. Sum [[44,230,65],[55,341,53],[23,202,38]]. Up recall 38/263 precision 38/156; down recall 44/339 precision 44/122. 6744 attempts, 4049 no-calls, 2695 prediction attempts (39.9614%); zero verified human receipt rows. Independent 53020845121 audit reports 0/40 group gates, 21 reissues, 22 overlaps, 56 missing, 76 not timely. 53042116711 failed atomic publication Invalid stored daily price series, 53042477348 declined blind retry, dependent 53042477211 skipped; staged 434/1071 not operating credit. Current chart blob 3ce033555cc77bb9b4a5e32533743d9e3b08dd0d unchanged versus preceding recorded 9092688544ccc16567c3df93899503de6064c8c6, 107 OK and only 471800 unavailable zero bars/ValueError; independent JS confirms no chart changes and no other malformed bars in tested conditions. New authorized upstream trace unavailable; no source repair or weakened checks. External 471800 Dec30 OHLC 29900/34300/29150/30950 agrees (https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://alphasquare.co.kr/home/stock-summary?code=471800 ); different volume scopes explicitly noted. KRX Dec30 closes 5177.80/779.11 corroborated https://www.news1.kr/photos/8288343 ; US Dec31 closes S&P 7265.61 and Nasdaq 24493.17 reported https://apnews.com/article/5100e06c7dfd3bae4fc2b18021c0b273 (prior-close changes not open-to-close returns; external closing levels only). KRX Jan4 regular 10:00–15:30 KST https://kind.krx.co.kr/external/2026/12/17/000119/20261216003059/99303.htm ; NYSE Jan1 holiday https://www.nyse.com/trade/hours-calendars. Jan4 future rows not yet mature. Core Dec8 unchanged, existing scores and originals unchanged, no authenticated exchange OHLC, real receipt, executable quotes, costs or untouched confirmation. No qualifying usefulness notification.

```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "fixed_dec31_us_daily": {
      "targets": 12,
      "observed": 12,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              1,
              3,
              1
            ],
            [
              2,
              4,
              1
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.940283499330062,
          "logloss_sum": 13.110364067926167,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6616902916108385,
          "logloss": 1.0925303389938472,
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
              "actual": 7,
              "calls": 7,
              "hits": 4,
              "missed": 3,
              "false_calls": 3,
              "recall": 0.5714285714285714,
              "precision": 0.5714285714285714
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
        },
        "frequency": {
          "matrix": [
            [
              0,
              3,
              2
            ],
            [
              1,
              4,
              2
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 8.068580045567048,
          "logloss_sum": 13.31967112317239,
          "correct": 4,
          "accuracy": 0.3333333333333333,
          "brier": 0.6723816704639206,
          "logloss": 1.1099725935976992,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 1,
              "hits": 0,
              "missed": 5,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 7,
              "calls": 7,
              "hits": 4,
              "missed": 3,
              "false_calls": 3,
              "recall": 0.5714285714285714,
              "precision": 0.5714285714285714
            },
            "up": {
              "actual": 0,
              "calls": 4,
              "hits": 0,
              "missed": 0,
              "false_calls": 4,
              "recall": null,
              "precision": 0
            }
          },
          "balanced_accuracy": null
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
              2
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.4756885136620514,
          "logloss_sum": 12.40190271753414,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.622974042805171,
          "logloss": 1.033491893127845,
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
              "actual": 7,
              "calls": 8,
              "hits": 4,
              "missed": 3,
              "false_calls": 4,
              "recall": 0.5714285714285714,
              "precision": 0.5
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
        },
        "movement_then_direction": {
          "matrix": [
            [
              0,
              5,
              0
            ],
            [
              0,
              7,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.456780422074486,
          "logloss_sum": 12.377439070206542,
          "correct": 7,
          "accuracy": 0.5833333333333334,
          "brier": 0.6213983685062071,
          "logloss": 1.0314532558505451,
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
              "actual": 7,
              "calls": 12,
              "hits": 7,
              "missed": 0,
              "false_calls": 5,
              "recall": 1,
              "precision": 0.5833333333333334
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
              2,
              3,
              0
            ],
            [
              2,
              3,
              2
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.805525153176288,
          "logloss_sum": 12.89905114435722,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6504604294313573,
          "logloss": 1.074920928696435,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 4,
              "hits": 2,
              "missed": 3,
              "false_calls": 2,
              "recall": 0.4,
              "precision": 0.5
            },
            "flat": {
              "actual": 7,
              "calls": 6,
              "hits": 3,
              "missed": 4,
              "false_calls": 3,
              "recall": 0.42857142857142855,
              "precision": 0.5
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
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              2,
              2,
              1
            ],
            [
              3,
              2,
              2
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 8.21485731354548,
          "logloss_sum": 13.49704359314986,
          "correct": 4,
          "accuracy": 0.3333333333333333,
          "brier": 0.6845714427954567,
          "logloss": 1.1247536327624883,
          "directions": {
            "down": {
              "actual": 5,
              "calls": 5,
              "hits": 2,
              "missed": 3,
              "false_calls": 3,
              "recall": 0.4,
              "precision": 0.4
            },
            "flat": {
              "actual": 7,
              "calls": 4,
              "hits": 2,
              "missed": 5,
              "false_calls": 2,
              "recall": 0.2857142857142857,
              "precision": 0.5
            },
            "up": {
              "actual": 0,
              "calls": 3,
              "hits": 0,
              "missed": 0,
              "false_calls": 3,
              "recall": null,
              "precision": 0
            }
          },
          "balanced_accuracy": null
        }
      },
      "uncertain": 12
    }
  },
  "human_receipt": false,
  "production_published": false,
  "new_model_trials": 0
}
```
