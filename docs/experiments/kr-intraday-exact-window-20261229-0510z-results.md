# Dec29 KR intraday 05:10–05:40 UTC matured shadow results — no promotion

Preregistration: docs/experiments/kr-intraday-exact-window-20261229-0510z-preregistered.md. Pinned main 737fa2a124b4dfe8fc2bfed8a93c6105bc52a721; research head checked 188c8d82f27a0f9ec0d100d2617bc474236c7919. Read original acceptance/specialists/bounded policies, PR146/147, original November preregistration/results, Dec27 authorized-source boundary and latest Dec29 cohort records. November 2520 historical and 20 prospective rows already used; no re-fitting or repeated test on those targets.

New result: [Actions 52460327493](https://github.com/Ohoredingdong/Notion/actions/runs/52460327493), job 162287398202, all steps completed successfully including archive retention, exact collection, independent arithmetic and upload. Original archive 18116765416 preserved in research-only commit 188c8d82f27a0f9ec0d100d2617bc474236c7919; SHA256 4e65c84c1429395f9b8d53bd6815bb28c4e01690e5bff853b489c8f53822fd2a, 6661217 bytes, checked in workflow. Eight fixed Korean intraday targets (14:10–14:40 KST), previously frozen IDs, original bands and six five-minute bars per event, all observed once via existing unofficial reader. The independent Python checker ran successfully; this run additionally recomputed 162 matrix/count/rate and loss-normalization checks in JavaScript from its logged JSON, zero differences. This second calculation is an aggregate consistency check, not an independent price feed or independent row-level re-download. Original archived chronology/prefix/overlap checks ran in workflow; overlap scope is prior reviewed archives, not exhaustive rejected-run census.

Actual directions: down 0, flat 5, up 3; 8/8 uncertain. Stage 20 predictions/40 attempts, 20 no_calls; 12 US daily reissues excluded earlier and not scored here. All methods miss all three rises. Active false down calls 5/5; balanced linear and nonlinear each 0/8; frequency and cascade each 5/8 without capturing a rise. Because no actual down occurred, down recall and three-class balanced accuracy are undefined, not zero or 100%. 0/0 precision also undefined. Candidate scores from earlier 00:50–01:20 window are not pooled or selected; nonlinear's earlier 6/8 and this 0/8 show variation, not a causal performance estimate. No bidirectional improvement, no new model trial, no tuning, no production credit.

| Method | Correct | Up recall | Up precision | Down recall | Down precision | Brier | Logloss |
|---|---:|---:|---:|---:|---:|---:|---:|
| active | 3/8 | 0/3 | 0/0 | 0/0 | 0/5 | 0.655791 | 1.080575 |
| frequency | 5/8 | 0/3 | 0/0 | 0/0 | 0/1 | 0.601642 | 1.012841 |
| adaptive | 3/8 | 0/3 | 0/0 | 0/0 | 0/5 | 0.662818 | 1.089295 |
| movement_then_direction | 5/8 | 0/3 | 0/0 | 0/0 | 0/0 | 0.668388 | 1.104070 |
| balanced_linear | 0/8 | 0/3 | 0/2 | 0/0 | 0/6 | 0.723649 | 1.188188 |
| balanced_nonlinear | 0/8 | 0/3 | 0/2 | 0/0 | 0/5 | 0.734311 | 1.193937 |
Ratios with zero denominators are undefined. All six balanced accuracies undefined. Full matrix, misses, false calls, class counts and uncertainty preserved below.

New proof artifact [18119476275](https://github.com/Ohoredingdong/Notion/actions/runs/52460327493/artifacts/18119476275), registry SHA256 e985f30872a53112a57db50b5bb4806b88c34888aa65394cde98258707fe70ef, 31304 bytes, expires 2027-01-28 05:57:28 UTC. Upload and registry checked, not separately downloaded/retained indefinitely in this run. Original frozen ZIP is retained separately; no user receipt or production publication.

Operational main remains unchanged at last verified snapshot: core generated Dec8; ledger 772997e626f93f3b61f9d175dafb896cfe714e47, outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa, deliveries b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e, learning events ba61549030d51bf11cff0acf496f02b7c98c38d6. Actual core run 52452566096 log: stage 434/1071 but atomic publication rejected Invalid stored daily price series; do not credit staged learning. Dependent audit 52452810272 skipped, log unavailable (404); recovery 52452810258 actual log retry=false needs_diagnosis_not_blind_rerun. Accuracy audit 52452335951 actual log same guard. Substantive independent audit 52438414315 actual logs: 423/1051, 628 errors, 21 later reissues, 22 overlap exclusions, 56 missing (20 awaiting later source at snapshot/36 despite later snapshot), 76 untimely, 2695/6744 scheduler attempts with calls and 4049 no_calls, 0/40 groups meet minimum sample gate. Actual receipt/quote/after-cost/untouched confirmation unverified. The original full error decomposition was previously recorded and is not changed. No new upstream cause: direct pinned chart blob 7bc77964f4fb26b969c0eb4725875db041e65eac, 108 series, 471800 unavailable, ValueError, zero bars; indices end Dec28 5139.09/737.70. Current public Dec28 471800 close 26800 corroborated by MK, AlphaSquare, Investing; reported volume differs across sources. Dec29 fetched snapshots are timestamped before close (MK 14:07, AlphaSquare 14:40:39, Investing 14:38:37, EToday 14:58); do not treat as confirmed Dec29 session close. https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://alphasquare.co.kr/home/stock-information?code=471800 ; https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=471800 . No authenticated raw exchange series or executable quotes, no new source probe or policy relaxation. Existing thresholds, strict-green, ledger, other monitors and schedules unchanged. No utility notification.

## Exact independent output
```json
{
  "status": "research_only_not_external_verification",
  "cohorts": {
    "18116765416": {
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
              2,
              3,
              0
            ],
            [
              3,
              0,
              0
            ]
          ],
          "brier_sum": 5.246326654127876,
          "logloss_sum": 8.644601539010853,
          "correct": 3,
          "accuracy": 0.375,
          "brier": 0.6557908317659845,
          "logloss": 1.0805751923763567,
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
              "actual": 5,
              "calls": 3,
              "hits": 3,
              "missed": 2,
              "false_calls": 0,
              "recall": 0.6,
              "precision": 1
            },
            "up": {
              "actual": 3,
              "calls": 0,
              "hits": 0,
              "missed": 3,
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
              5,
              0
            ],
            [
              1,
              2,
              0
            ]
          ],
          "brier_sum": 4.813139085898175,
          "logloss_sum": 8.10273105383279,
          "correct": 5,
          "accuracy": 0.625,
          "brier": 0.6016423857372719,
          "logloss": 1.0128413817290987,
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
              "actual": 5,
              "calls": 7,
              "hits": 5,
              "missed": 0,
              "false_calls": 2,
              "recall": 1,
              "precision": 0.7142857142857143
            },
            "up": {
              "actual": 3,
              "calls": 0,
              "hits": 0,
              "missed": 3,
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
              2,
              3,
              0
            ],
            [
              3,
              0,
              0
            ]
          ],
          "brier_sum": 5.302544244283886,
          "logloss_sum": 8.71436366803997,
          "correct": 3,
          "accuracy": 0.375,
          "brier": 0.6628180305354857,
          "logloss": 1.0892954585049963,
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
              "actual": 5,
              "calls": 3,
              "hits": 3,
              "missed": 2,
              "false_calls": 0,
              "recall": 0.6,
              "precision": 1
            },
            "up": {
              "actual": 3,
              "calls": 0,
              "hits": 0,
              "missed": 3,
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
              5,
              0
            ],
            [
              0,
              3,
              0
            ]
          ],
          "brier_sum": 5.3471004305799825,
          "logloss_sum": 8.832558994274779,
          "correct": 5,
          "accuracy": 0.625,
          "brier": 0.6683875538224978,
          "logloss": 1.1040698742843473,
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
              "actual": 5,
              "calls": 8,
              "hits": 5,
              "missed": 0,
              "false_calls": 3,
              "recall": 1,
              "precision": 0.625
            },
            "up": {
              "actual": 3,
              "calls": 0,
              "hits": 0,
              "missed": 3,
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
              3,
              0,
              2
            ],
            [
              3,
              0,
              0
            ]
          ],
          "brier_sum": 5.78919361749554,
          "logloss_sum": 9.505507716981544,
          "correct": 0,
          "accuracy": 0,
          "brier": 0.7236492021869425,
          "logloss": 1.188188464622693,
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
              "actual": 5,
              "calls": 0,
              "hits": 0,
              "missed": 5,
              "false_calls": 0,
              "recall": 0,
              "precision": null
            },
            "up": {
              "actual": 3,
              "calls": 2,
              "hits": 0,
              "missed": 3,
              "false_calls": 2,
              "recall": 0,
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
              3,
              0,
              2
            ],
            [
              2,
              1,
              0
            ]
          ],
          "brier_sum": 5.874487367729251,
          "logloss_sum": 9.551494662655683,
          "correct": 0,
          "accuracy": 0,
          "brier": 0.7343109209661564,
          "logloss": 1.1939368328319604,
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
              "actual": 5,
              "calls": 1,
              "hits": 0,
              "missed": 5,
              "false_calls": 1,
              "recall": 0,
              "precision": 0
            },
            "up": {
              "actual": 3,
              "calls": 2,
              "hits": 0,
              "missed": 3,
              "false_calls": 2,
              "recall": 0,
              "precision": 0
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
