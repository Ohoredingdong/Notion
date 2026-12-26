# Rejected run 51612842463 — exact pre-target US intraday archive and independent replay

Pinned main 79c298201f9eae749fbf847b54fcc53942bfda79; run head 926b5ff08780c87d5535a5f364a37efc42b2bef9. Source job 159529129425: model/UI succeeded, atomic publication failed Invalid stored daily price series, dependent audit 51613305833 skipped, recovery 51613305871 explicitly retry=false. Original stage ZIP was uploaded at 15:19:06 UTC, before target start 15:45 UTC; local download occurred after target start but before maturity. Digest/CRC verified locally. This is freeze evidence, not public delivery. This branch action preserves original archive, validates immutable prefixes and recomputes stored-price arithmetic; no model refit, tuning, promotion, orders or production changes. Historical 2520 and November 20 already used. US 12 target windows 2026-12-24 15:45–16:15 UTC (Dec25 00:45–01:15 KST); all frozen at 15:18:41 UTC. This run at 00:48 KST did not see matured outcomes; no early scoring or future-label selection. NYSE Dec24 early close 18:00 UTC (03:00 KST), official calendar https://www.nyse.com/trade/hours-calendars. Compare against two exact earlier preserved archives 17748447623 and 17769990429 only, not exhaustive rejected-run census; new windows must not be counted alongside overlapping daily targets toward the independent gate. Stage active calls 11 flat, 1 up, 0 down; 9 uncertain, 12/40 calls, 28 no_calls. No new stored outcomes versus prior stage or independent trading evidence. Existing published score 423/1051, groups passing minimum 0/40 per independent audit 51578682523, no actual user receipt, executable quotes, after-cost edge or untouched followup. Chart 107/108; 471800 unavailable ValueError. Public Dec24 OHLC 25100/26000/23450/25300 matches across MK and Investing, differing volumes 808724/811172; Hankyung 810243 and AlphaSquare 15:58:41 after-hours context. No authenticated complete regular-session source or new upstream trace, no guard relaxation. Sources https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://markets.hankyung.com/stock/471800/chart ; https://alphasquare.co.kr/home/stock-summary?code=471800. No user usefulness alert.

```json
{
  "source_run": 51612842463,
  "artifact": 17778869679,
  "archive_sha256": "cf4293743c3bcd37d43095814b1d6ca164ac25a3a7a202ada6971d32f1cd8172",
  "git_blob": "e54d0ae44dad65a22098ee83eb0110e2c236e99f",
  "ledger_rows": 1238,
  "outcome_rows": 1188,
  "new_frozen_rows": 12,
  "new_by_market": {
    "US": 12
  },
  "reissues_against_two_exact_earlier_archives": 0,
  "new_target_keys_vs_checked_archives": [
    [
      "US",
      "AAPL",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "AMZN",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "DOCS",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "EXLS",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "FN",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "META",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "MSFT",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "NVDA",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "ON",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "TSLA",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "^GSPC",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ],
    [
      "US",
      "^IXIC",
      "intraday",
      "2026-12-24T15:45:00+00:00",
      "2026-12-24T16:15:00+00:00"
    ]
  ],
  "reissue_direction_changes": [],
  "new_outcome_ids_vs_earlier_stage": [],
  "changed_outcome_arithmetic_ids": [],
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
  "uncertain": 9,
  "stage_only": true,
  "target_start": "2026-12-24T15:45:00+00:00",
  "target_end": "2026-12-24T16:15:00+00:00",
  "direction_counts": {
    "flat": 11,
    "up": 1
  },
  "attempt_status_counts": {
    "no_call": 28,
    "research_prediction": 12
  }
}
```
