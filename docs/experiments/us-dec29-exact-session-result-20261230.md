# US Dec29 matured exact-session research result — 2026-12-30 07:48 KST

Pinned main f5fd455dfac42d9f32d0cb395f147dea96692e69. Existing contracts, PR146/147 and previous research reviewed. The 2520 historical and November 20 forward rows remain consumed. No new model hypothesis or training. This records the first completed exact-window research result from run 52621486527, job 162836857808, original freeze 18100003881, output artifact 18186153638 (46120 bytes, sha256 5dfb55b467d9b079d96b81d1e7c9dcee057e65b5ba3b0b4bd2ad026b19649a9e). All 12 requested US daily records resolved with same unofficial provider on Dec29 14:30–21:00 UTC; previous archive and production overlap checks passed in the workflow. Independent arithmetic step succeeded. All 12 actual labels flat, all 12 active forecasts marked uncertain. Movement_then_direction got 12/12 only by calling flat for every record; neither up nor down recall or precision can be estimated, not 100% directional accuracy. Active 9/12; three false up calls. No production/public/human receipt or external authenticated candles. AP close-to-close returns cannot substitute for open-to-close frozen target. No accepted new operating results, no promotion, no eligibility.

Latest core job 162845780987 (run 52624120817) generated 17 staged forecasts and 20 staged learning updates but failed atomic publication: Invalid stored daily price series. Rejected artifact 18188072136 (6839329 bytes, SHA256 e8ddcb0f2575e4f2874fff4200a308f6439cbc314372df1b03fdc0e294c7b925). No staged result credited. Current original ledger/outcomes/learning-events/attempts/deliveries blob IDs remain 772997e626f93f3b61f9d175dafb896cfe714e47, 6639521d9a2adf27f4dfbebc3c417b4fde5460fa, ba61549030d51bf11cff0acf496f02b7c98c38d6, 31e67864d78bd20af82a5f9b307d3a69e2602cc1, b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e. Core forecasts and learning still Dec8, 423/1051 correct, 0/40 groups eligible. Chart blob 49a340a5fc2a6d6b54b6aec4f747bb86f570122a has 107 ok, 1 unavailable (471800, ValueError, zero bars). Existing source experiments not repeated. Latest health checked Dec29 22:31:57 UTC. KR Dec29 index endpoints KOSPI 5238.44 and KOSDAQ 761.80 match https://www.news1.kr/finance/market-exr/6401871 ; this is not a fresh forecast. 471800 Dec29 OHLC 26700/31350/26200/30300 matches https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=471800 and https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; volumes differ across timestamp/scope (1,738,457 vs 1,740,057 https://alphasquare.co.kr/home/stock-information?code=471800). No authenticated exchange series, no fallback insertion. Dec30 KR target not mature; Dec31 holiday per KRX announcement reproduced at https://www.kif.re.kr/KIF/Publication/OthersDetail.aspx?ControlNo=371144&NodeID=402&PageNo=1&ParentNodeID=0&SearchIndex=0&volumeID=0 . US close report https://apnews.com/article/a258be904578b15928e8122c9aebd531 (not open-close). New independent audit/recovery workflow listing endpoint rejected by connector; no claim of inspecting their newest jobs. Current user push receipt unverified. No alert condition met. Raw ZIP preservation separately pending, output artifact remains available until Jan28.

Exact logged independent-check JSON (not new operational credit):
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18100003881": {
      "targets": 12,
      "observed": 12,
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
              0,
              9,
              3
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.239987136099893,
          "logloss_sum": 12.065084698788061,
          "correct": 9,
          "accuracy": 0.75,
          "brier": 0.6033322613416577,
          "logloss": 1.005423724899005,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            },
            "flat": {
              "actual": 12,
              "calls": 9,
              "hits": 9,
              "missed": 3,
              "false_calls": 0,
              "recall": 0.75,
              "precision": 1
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
              6,
              5
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.532313083133454,
          "logloss_sum": 12.480619908105666,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.6276927569277878,
          "logloss": 1.0400516590088056,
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
              "actual": 12,
              "calls": 6,
              "hits": 6,
              "missed": 6,
              "false_calls": 0,
              "recall": 0.5,
              "precision": 1
            },
            "up": {
              "actual": 0,
              "calls": 5,
              "hits": 0,
              "missed": 0,
              "false_calls": 5,
              "recall": null,
              "precision": 0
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
              6,
              2
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.022373215846871,
          "logloss_sum": 11.770678485146389,
          "correct": 6,
          "accuracy": 0.5,
          "brier": 0.5851977679872392,
          "logloss": 0.980889873762199,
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
              "actual": 12,
              "calls": 6,
              "hits": 6,
              "missed": 6,
              "false_calls": 0,
              "recall": 0.5,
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
        },
        "movement_then_direction": {
          "matrix": [
            [
              0,
              0,
              0
            ],
            [
              0,
              12,
              0
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 5.7902180187149295,
          "logloss_sum": 10.047006862468235,
          "correct": 12,
          "accuracy": 1,
          "brier": 0.4825181682262441,
          "logloss": 0.837250571872353,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 0,
              "hits": 0,
              "missed": 0,
              "false_calls": 0,
              "recall": null,
              "precision": null
            },
            "flat": {
              "actual": 12,
              "calls": 12,
              "hits": 12,
              "missed": 0,
              "false_calls": 0,
              "recall": 1,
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
              0,
              0,
              0
            ],
            [
              5,
              5,
              2
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.609416349371932,
          "logloss_sum": 12.590681313322605,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6341180291143277,
          "logloss": 1.0492234427768838,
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
              "actual": 12,
              "calls": 5,
              "hits": 5,
              "missed": 7,
              "false_calls": 0,
              "recall": 0.4166666666666667,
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
              5,
              3
            ],
            [
              0,
              0,
              0
            ]
          ],
          "brier_sum": 7.909677677322801,
          "logloss_sum": 13.035956948623609,
          "correct": 5,
          "accuracy": 0.4166666666666667,
          "brier": 0.6591398064435667,
          "logloss": 1.086329745718634,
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
              "actual": 12,
              "calls": 5,
              "hits": 5,
              "missed": 7,
              "false_calls": 0,
              "recall": 0.4166666666666667,
              "precision": 1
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
