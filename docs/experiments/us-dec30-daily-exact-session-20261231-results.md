# Dec30 US daily exact-session frozen shadow results — 2026-12-31 KST

Preregistered in us-dec30-daily-exact-session-20261231-preregistered.md before source retrieval. Workflow commit 095bb07232795fbdceed7faca32bb73999a12964; pinned operational source f28e599bf179c4b0b5a44072362ce20837aa4844; evidence c0d0b29db32bf57292f1ffb12bb8fceb93b84180. Actual Actions 52847374918 job 163596067959 completed all stages. Twelve exact completed daily bars were observed using the existing unofficial Yahoo reader, no fallback interval, new fitting or candidate selection. Fixed US regular-session 2026-12-30 14:30–21:00 UTC. Eleven earliest reviewed rows from archive 18188072136 and MSFT from 18189022888; original archived IDs, digest/CRC, prefix, chronology, bands and nonoverlap against reviewed archives checked by the job. Not an exhaustive census of all rejected runs. All 12 uncertain retained, none withheld; 12/12 observed, 0 unavailable in the fixed cohort, not an estimate of all opportunity coverage.

Independent JavaScript rechecked 181 aggregate assertions directly from job JSON. Raw price source is still the same unofficial provider; not independent exchange prices, actual quote or human receipt. Rows actual, columns predicted: down/flat/up; counts 7/4/1.

| Method | Matrix | Correct | Down recall / precision | Up recall / precision | Balanced accuracy | Brier | Log loss |
|---|---|---|---|---|---:|---:|---:|
| active | [[2,4,1],[1,2,1],[0,1,0]] | 4/12 | 2/7 / 2/3 | 0/1 / 0/2 | 0.261905 | 0.678295 | 1.114111 |
| frequency | [[0,3,4],[1,3,0],[0,1,0]] | 3/12 | 0/7 / 0/1 | 0/1 / 0/4 | 0.250000 | 0.696212 | 1.145336 |
| adaptive | [[1,5,1],[0,2,2],[0,1,0]] | 3/12 | 1/7 / 1/1 | 0/1 / 0/3 | 0.214286 | 0.680036 | 1.114962 |
| movement_then_direction | [[0,7,0],[0,4,0],[0,1,0]] | 4/12 | 0/7 / undefined | 0/1 / undefined | 0.333333 | 0.684779 | 1.117826 |
| balanced_linear | [[2,5,0],[2,2,0],[0,0,1]] | 5/12 | 2/7 / 2/4 | 1/1 / 1/1 | 0.595238 | 0.638298 | 1.055001 |
| balanced_nonlinear | [[2,2,3],[0,3,1],[0,0,1]] | 6/12 | 2/7 / 2/2 | 1/1 / 1/5 | 0.678571 | 0.650774 | 1.075512 |

Active missed six of eight material moves: four down as flat, one down as up, one up as flat. Movement_then_direction predicts all flat. Balanced_linear and balanced_nonlinear capture the single up but neither improves down recall (2/7 for all three); linear down precision declines to 2/4 vs 2/3; nonlinear down precision improves to 2/2 but only one actual up and one day per group. No simultaneous directional gate pass, no model promotion. The 12 are now used evaluation targets, not an untouched confirmation. Original 2520 historical and November 20 forward rows also used. New model recipe trials zero; cumulative recent daily recipe count one.

Artifact 18279613349, 46220 bytes, sha256:2e914b7062ba53a6baee1baaccae88d59aa1706abb725f641199e857f6a744d2, registry and upload verified; expires 2027-01-29T21:53:04Z. https://github.com/Ohoredingdong/Notion/actions/runs/52847374918/artifacts/18279613349 . Raw artifact independent retention verification is a separate step; no duplicate credit.

Current main acd91bfab7aab55d6a928698d937a5fe76dbef99, five immutable streams match prior hashes; core forecast/source/learning still Dec8. Substantive independent audit 52851528393 confirmed 423/1051 (628 errors), 6744 attempts, 4049 no-calls, 0/40 groups meet minimum sample gate. Actual forecast 52830551704 rejected atomic publication (staged 434/1071 not operational), accuracy audit 52845479845 failed Invalid stored daily price series. Public Dec30 index closes 7331.44/24729.82 from https://apnews.com/article/452fc0f1432ad4cb4c2f33d1ca5b34a4 are close-only corroboration, not target returns. 471800 same OHLC 29900/34300/29150/30950, public volume varies by scope (https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://alphasquare.co.kr/home/stock-summary?code=471800 ; https://kr.investing.com/equities/al-robot-co.ltd.-historical-data). No authenticated source repair, no production or policy changes. No human receipt, executable quotes, after-cost paper edge or untouched followup. No utility alert.

Machine-readable original aggregate:
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "fixed_dec30_us_daily": {
      "targets": 12,
      "observed": 12,
      "unavailable": 0,
      "methods": {
        "active": {
          "matrix": [
            [
              2,
              4,
              1
            ],
            [
              1,
              2,
              1
            ],
            [
              0,
              1,
              0
            ]
          ],
          "brier_sum": 8.13954384257987,
          "logloss_sum": 13.369326171251329,
          "correct": 4,
          "accuracy": 0.3333333333333333,
          "brier": 0.6782953202149892,
          "logloss": 1.114110514270944,
          "directions": {
            "down": {
              "actual": 7,
              "calls": 3,
              "hits": 2,
              "missed": 5,
              "false_calls": 1,
              "recall": 0.2857142857142857,
              "precision": 0.6666666666666666
            },
            "flat": {
              "actual": 4,
              "calls": 7,
              "hits": 2,
              "missed": 2,
              "false_calls": 5,
              "recall": 0.5,
              "precision": 0.2857142857142857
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
          "balanced_accuracy": 0.2619047619047619
        },
        "frequency": {
          "matrix": [
            [
              0,
              3,
              4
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
          "brier_sum": 8.35454878242008,
          "logloss_sum": 13.744030745733582,
          "correct": 3,
          "accuracy": 0.25,
          "brier": 0.6962123985350067,
          "logloss": 1.1453358954777986,
          "directions": {
            "down": {
              "actual": 7,
              "calls": 1,
              "hits": 0,
              "missed": 7,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "flat": {
              "actual": 4,
              "calls": 7,
              "hits": 3,
              "missed": 1,
              "false_calls": 4,
              "recall": 0.75,
              "precision": 0.42857142857142855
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
          "balanced_accuracy": 0.25
        },
        "adaptive": {
          "matrix": [
            [
              1,
              5,
              1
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
          "brier_sum": 8.16043191516165,
          "logloss_sum": 13.379545800670511,
          "correct": 3,
          "accuracy": 0.25,
          "brier": 0.6800359929301375,
          "logloss": 1.114962150055876,
          "directions": {
            "down": {
              "actual": 7,
              "calls": 1,
              "hits": 1,
              "missed": 6,
              "false_calls": 0,
              "recall": 0.14285714285714285,
              "precision": 1
            },
            "flat": {
              "actual": 4,
              "calls": 8,
              "hits": 2,
              "missed": 2,
              "false_calls": 6,
              "recall": 0.5,
              "precision": 0.25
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
          "balanced_accuracy": 0.21428571428571427
        },
        "movement_then_direction": {
          "matrix": [
            [
              0,
              7,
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
          "brier_sum": 8.217346601353471,
          "logloss_sum": 13.413906999024102,
          "correct": 4,
          "accuracy": 0.3333333333333333,
          "brier": 0.6847788834461226,
          "logloss": 1.1178255832520085,
          "directions": {
            "down": {
              "actual": 7,
              "calls": 0,
              "hits": 0,
              "missed": 7,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "flat": {
              "actual": 4,
              "calls": 12,
              "hits": 4,
              "missed": 0,
              "false_calls": 8,
              "recall": 1,
              "precision": 0.3333333333333333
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
              2,
              5,
              0
            ],
            [
              2,
              2,
              0
            ],
            [
              0,
              0,
              1
            ]
          ],
          "brier_sum": 7.659573517496756,
          "logloss_sum": 12.66001129871079,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6382977931247297,
          "logloss": 1.0550009415592325,
          "directions": {
            "down": {
              "actual": 7,
              "calls": 4,
              "hits": 2,
              "missed": 5,
              "false_calls": 2,
              "recall": 0.2857142857142857,
              "precision": 0.5
            },
            "flat": {
              "actual": 4,
              "calls": 7,
              "hits": 2,
              "missed": 2,
              "false_calls": 5,
              "recall": 0.5,
              "precision": 0.2857142857142857
            },
            "up": {
              "actual": 1,
              "calls": 1,
              "hits": 1,
              "missed": 0,
              "false_calls": 0,
              "recall": 1,
              "precision": 1
            }
          },
          "balanced_accuracy": 0.5952380952380952
        },
        "balanced_nonlinear": {
          "matrix": [
            [
              2,
              2,
              3
            ],
            [
              0,
              3,
              1
            ],
            [
              0,
              0,
              1
            ]
          ],
          "brier_sum": 7.8092903416574435,
          "logloss_sum": 12.906143732317,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6507741951381203,
          "logloss": 1.0755119776930833,
          "directions": {
            "down": {
              "actual": 7,
              "calls": 2,
              "hits": 2,
              "missed": 5,
              "false_calls": 0,
              "recall": 0.2857142857142857,
              "precision": 1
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
              "calls": 5,
              "hits": 1,
              "missed": 0,
              "false_calls": 4,
              "recall": 1,
              "precision": 0.2
            }
          },
          "balanced_accuracy": 0.6785714285714285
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
