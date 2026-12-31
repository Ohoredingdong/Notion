# Dec31 US 19:50–20:20 UTC frozen shadow results — 2027-01-01 KST

Pre-registered 7c15338b2a10365180fb58c399927456a30a3a89; workflow 175f24005401a37f510b143a46b4e4507ae0da66; pinned main c4acf9107e9e2f55ffbfdd2669ee6d75152c8d45. Actions [53036365393](https://github.com/Ohoredingdong/Notion/actions/runs/53036365393), job 164224894303 completed success at 20:51:58 UTC, exact six bars for all 12 symbols. Original archive 18354531244, created before target, manifest reports 25 archive overlap checks (not exhaustive); 8 pending KR reissues not evaluated. All 9 uncertain US rows included, no unavailable or withheld row of this cohort. All 12 actual outcomes rose beyond their own frozen bands. This single highly correlated window is not a representative independent twelve-day sample. Row actual, column predicted: down, flat, up. Down recall and balanced accuracy undefined because no actual down/flat occurred.

| Method | Matrix | Correct | Down recall; precision | Up recall; precision | Brier | Log loss |
|---|---|---:|---|---|---:|---:|
| active | [[0,0,0],[0,0,0],[2,10,0]] | 0/12 | undefined; 0/2 | 0/12; undefined | 0.910694 | 1.466688 |
| frequency | [[0,0,0],[0,0,0],[0,12,0]] | 0/12 | undefined; undefined | 0/12; undefined | 0.908131 | 1.460415 |
| adaptive | [[0,0,0],[0,0,0],[2,10,0]] | 0/12 | undefined; 0/2 | 0/12; undefined | 0.917810 | 1.478285 |
| movement_then_direction | [[0,0,0],[0,0,0],[0,12,0]] | 0/12 | undefined; undefined | 0/12; undefined | 0.898477 | 1.440949 |
| balanced_linear | [[0,0,0],[0,0,0],[5,3,4]] | 4/12 | undefined; 0/5 | 4/12; 4/4 | 0.682019 | 1.116446 |
| balanced_nonlinear | [[0,0,0],[0,0,0],[6,5,1]] | 1/12 | undefined; 0/6 | 1/12; 1/1 | 0.724466 | 1.178308 |

Active misses all 12 actual rises: 10 flat, 2 wrong-way down. Balanced linear captures 4/12, balanced nonlinear 1/12; both show lower probability losses in this window but 100% observed rise-call precision reflects only a one-class actual cohort (4/4 and 1/1, not future accuracy). Down recall not estimable; no two-direction acceptance. Five separate competing variants remain fixed; no re-fitting, new recipe, policy loosening, selection or promotion. Prior 16:15/16:20 US cohort on same day had mixed/failed results; its score stays separate. This cohort now consumed, not untouched confirmation. JS separately checked 170 aggregate assertions; same-source bar arithmetic is not authenticated external exchange verification. Original output artifact [18358078679](https://github.com/Ohoredingdong/Notion/actions/runs/53036365393/artifacts/18358078679), 46574 bytes, SHA256 82074bbc15ef098c316ae7498189d495adf4ff14b21d40fb3f5e500a420b0d8e; expires 2027-01-30T20:51:53Z. Separate original-byte verification and research-only retention workflow commit 7d3b9c179db462b1b63e129531c3ee3fcaa42a44 initiated; do not claim durable success until checked.

Original operating outcome/learning/delivery rows independently joined by prediction ID, 1051 scored, 423 correct, 628 errors, Brier 0.6562377640302708, no missing ID or duplicate outcome/learning IDs, no direction/return arithmetic errors on scored set, zero verified human receipts; original confusion [[44,230,65],[55,341,53],[23,202,38]]. Original source-binding audit 53020845121: 0/40 minimal sample gates, 21 reissues,22 overlaps,56 missing,76 not timely. Core Dec8 unchanged; forecast 53024484714 atomic publication failed, recovery 53024808543 declined blind retry, accuracy audit 53035131333 failed at 20:42. Chart blob 613c282fe3af3d3ee2da68c004daa58c1264d69d vs 3835618bc77b918b6391dab2fa5626b0e42c0913: 108 series in each, added LTH/ARW and removed CHWY/ALGN; five US Dec30 volume revisions only (AAPL 27764800→27779700, MSFT 15191500→15204900, NVDA 157056000→158010000, AMZN 25236700→25279100, TSLA 19676000→19722800); no common-series close changes. KR indices Dec30 expected; 471800 only unavailable zero bars/ValueError. Public Dec30 OHLC 29900/34300/29150/30950 agrees (https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://stock.mk.co.kr/price/foreigner/KR7471800003), differing volume/time scope, no authenticated upstream trace or repair. No main/ledger/learning/strict-green/other schedule changes. Cumulative recent-daily new candidate recipe count one; 2520 historical and November 20 shadow targets already consumed. No new learning credit, user receipt, executable quote, after-cost edge or untouched follow-up. No qualifying usefulness notification.

Original job aggregate:

```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18354531244": {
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
              0,
              0
            ],
            [
              2,
              10,
              0
            ]
          ],
          "brier_sum": 10.928328970310817,
          "logloss_sum": 17.600251456998816,
          "correct": 0,
          "accuracy": 0,
          "brier": 0.9106940808592348,
          "logloss": 1.466687621416568,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 2,
              "hits": 0,
              "missed": 0,
              "false_calls": 2,
              "recall": null,
              "precision": 0
            },
            "flat": {
              "actual": 0,
              "calls": 10,
              "hits": 0,
              "missed": 0,
              "false_calls": 10,
              "recall": null,
              "precision": 0
            },
            "up": {
              "actual": 12,
              "calls": 0,
              "hits": 0,
              "missed": 12,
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
              0,
              0,
              0
            ],
            [
              0,
              12,
              0
            ]
          ],
          "brier_sum": 10.897566003657582,
          "logloss_sum": 17.52497608050369,
          "correct": 0,
          "accuracy": 0,
          "brier": 0.9081305003047985,
          "logloss": 1.4604146733753076,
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
              "actual": 0,
              "calls": 12,
              "hits": 0,
              "missed": 0,
              "false_calls": 12,
              "recall": null,
              "precision": 0
            },
            "up": {
              "actual": 12,
              "calls": 0,
              "hits": 0,
              "missed": 12,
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
              0,
              0,
              0
            ],
            [
              2,
              10,
              0
            ]
          ],
          "brier_sum": 11.013714939439238,
          "logloss_sum": 17.739420085904783,
          "correct": 0,
          "accuracy": 0,
          "brier": 0.9178095782866031,
          "logloss": 1.478285007158732,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 2,
              "hits": 0,
              "missed": 0,
              "false_calls": 2,
              "recall": null,
              "precision": 0
            },
            "flat": {
              "actual": 0,
              "calls": 10,
              "hits": 0,
              "missed": 0,
              "false_calls": 10,
              "recall": null,
              "precision": 0
            },
            "up": {
              "actual": 12,
              "calls": 0,
              "hits": 0,
              "missed": 12,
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
              0,
              0,
              0
            ],
            [
              0,
              12,
              0
            ]
          ],
          "brier_sum": 10.781721730170288,
          "logloss_sum": 17.291387434622514,
          "correct": 0,
          "accuracy": 0,
          "brier": 0.898476810847524,
          "logloss": 1.4409489528852095,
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
              "actual": 0,
              "calls": 12,
              "hits": 0,
              "missed": 0,
              "false_calls": 12,
              "recall": null,
              "precision": 0
            },
            "up": {
              "actual": 12,
              "calls": 0,
              "hits": 0,
              "missed": 12,
              "false_calls": 0,
              "recall": 0,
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
              0,
              0,
              0
            ],
            [
              5,
              3,
              4
            ]
          ],
          "brier_sum": 8.184233716158248,
          "logloss_sum": 13.397346574673493,
          "correct": 4,
          "accuracy": 0.3333333333333333,
          "brier": 0.6820194763465207,
          "logloss": 1.1164455478894577,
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
              "actual": 0,
              "calls": 3,
              "hits": 0,
              "missed": 0,
              "false_calls": 3,
              "recall": null,
              "precision": 0
            },
            "up": {
              "actual": 12,
              "calls": 4,
              "hits": 4,
              "missed": 8,
              "false_calls": 0,
              "recall": 0.3333333333333333,
              "precision": 1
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
              0,
              0,
              0
            ],
            [
              6,
              5,
              1
            ]
          ],
          "brier_sum": 8.69359303572241,
          "logloss_sum": 14.139695251714473,
          "correct": 1,
          "accuracy": 0.08333333333333333,
          "brier": 0.7244660863102008,
          "logloss": 1.1783079376428727,
          "directions": {
            "down": {
              "actual": 0,
              "calls": 6,
              "hits": 0,
              "missed": 0,
              "false_calls": 6,
              "recall": null,
              "precision": 0
            },
            "flat": {
              "actual": 0,
              "calls": 5,
              "hits": 0,
              "missed": 0,
              "false_calls": 5,
              "recall": null,
              "precision": 0
            },
            "up": {
              "actual": 12,
              "calls": 1,
              "hits": 1,
              "missed": 11,
              "false_calls": 0,
              "recall": 0.08333333333333333,
              "precision": 1
            }
          },
          "balanced_accuracy": null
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

## Durable archive verification — follow-up in same run

Actions 53036530347, job 164225434567 completed successfully. Verified original ZIP SHA256 82074bbc15ef098c316ae7498189d495adf4ff14b21d40fb3f5e500a420b0d8e, 12 original records, 72 probability vectors, 72 exact intraday bars, six matrices, 18 direction metrics, 12 probability losses. Readback of research tree at b6648f22c2eaf78aff1f9e5cf639f75a5c437428 confirms retained `docs/experiments/evidence/us-exact-result-18358078679.zip`, 46574 bytes, Git blob 1433343950576e18a4fd91f8c4631258809ab8f9. This is research-only preservation, not a second sample or operational score. No usefulness notification.
