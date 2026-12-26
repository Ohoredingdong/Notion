# Rejected run 51652915437 — pre-target archive preservation and independent replay

Pinned main b60f6b47c13b7321138100205bb275b509a425fb; source head 002bd53cd6f99367f60d92f4a9f85bcb0840fb4f, job 159663128069, original registry upload 2026-12-24 19:30:16 UTC. Model/UI passed; atomic publication failed Invalid stored daily price series; dependent audit 51653213961 skipped, recovery 51653214065 retry=false. Independent audit 51649357728 actual log unchanged 423/1051, 0/40 groups, 2695/6744 calls, 56 missing and 76 untimely. Prior exact early-close daily and intraday results already evaluated and archives preserved; no repeat scoring. Compare only three prior exact rejected archives, not exhaustive. Stage calculations are not public predictions, human receipt, exchange authentication or new learning credit. 471800 remains zero bars ValueError; Dec24 OHLC corroborated by MK/Investing, different volume snapshots; earlier window experiments not repeated. No model hypothesis, training, tuning, promotion, main or safety change. No utility alert.

```json
{
  "source_run": 51652915437,
  "artifact": 17795112924,
  "archive_sha256": "f4784f394050ae91a30bce4d1af4bb66db5da1ee2335d6bbd1c62cfce0f07c06",
  "git_blob": "96b4bff3efff2cbe23291b4aa94942d04b481728",
  "ledger_rows": 1238,
  "outcome_rows": 1188,
  "new_frozen_rows": 12,
  "new_by_market": {
    "US": 12
  },
  "reissues_against_three_exact_earlier_archives": 0,
  "nonexact_same_mode_overlaps": 0,
  "new_target_keys_vs_checked_archives": [
    [
      "US",
      "AAPL",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "AMZN",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "DOCS",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "EXLS",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "FN",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "META",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "MSFT",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "NVDA",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "ON",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "TSLA",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "^GSPC",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ],
    [
      "US",
      "^IXIC",
      "daily",
      "2026-12-28 14:30:00+00:00",
      "2026-12-28 21:00:00+00:00"
    ]
  ],
  "reissue_direction_changes": [],
  "new_outcome_ids_vs_earlier_stage": [],
  "changed_outcome_arithmetic_ids": [],
  "missing_outcome_ids": [],
  "stage_learning_rows": 1071,
  "stage_confusion_matrix": [
    [
      44,
      231,
      65
    ],
    [
      57,
      350,
      54
    ],
    [
      27,
      203,
      40
    ]
  ],
  "stage_correct": 434,
  "stage_brier": 0.6545417667962564,
  "published_score_unchanged": "423/1051",
  "verified_probability_vectors": 72,
  "uncertain": 11,
  "stage_only": true,
  "target_windows": [
    [
      "2026-12-28T14:30:00+00:00",
      "2026-12-28T21:00:00+00:00"
    ]
  ],
  "direction_counts": {
    "up": 5,
    "flat": 6,
    "down": 1
  },
  "attempt_status_counts": {
    "no_call": 28,
    "research_prediction": 12
  }
}
```

## Verified preservation and next maturity

Actual [Actions 51656205251](https://github.com/Ohoredingdong/Notion/actions/runs/51656205251), job 159674081005, completed successfully. Registry digest and CRC, five immutable production prefixes, 72 vectors, chronological ordering and 1,071 staged learning-event outcomes independently recomputed. No new/changed/missing outcome relative to preceding checked rejected stage. All 12 US daily targets Dec 28 14:30–21:00 UTC (Dec 28 23:30–Dec 29 06:00 KST); 5 up, 1 down, 6 flat, 11 uncertain, 28/40 no calls. Zero same-mode overlaps against the three compared archives, not exhaustive across every rejected run. The artifact was uploaded before target start. No mature new outcomes and no claim of public delivery, performance or new learning. Source-stage score 434/1071 is not the published score. The exact original ZIP and report were the only two added files in c36c7bc2ff11b2fce70e5781397c635f4987d146; report formatting corrected separately. Historical 2520 and original November shadow 20 remain used, cumulative candidate recipe count one. New recipe experiments zero. External Dec24 closing context: https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://markets.hankyung.com/stock/471800/chart ; https://alphasquare.co.kr/home/stock-summary?code=471800 ; https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://www.yna.co.kr/view/AKR20261224123200008 . No new authenticated source, executable quotes, receipt, or after-cost confirmation. The chart window failure was already reproduced and further alternative tested in previous research; no repeated trial or guard bypass.
