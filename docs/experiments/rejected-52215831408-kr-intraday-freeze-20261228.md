# Exact rejected archive and KR intraday freeze — 2026-12-28 KST

Pinned main 65b5617744e9fd2ef3294baa4729093b1600a0c0; research parent 96a619415fc155098e321eb05c56c1feeed35d28. Actual forecast run 52215831408 job 161470090333 model/UI passed, atomic publication failed Invalid stored daily price series. Dependent audit 52216228740 skipped; recovery 52216228786 job 161471339497 retry=false needs_diagnosis_not_blind_rerun. Independent audit 52202820124 job 161428331411 scored 423/1051, 0/40 groups, 2695/6744 calls, 4049 no_calls, human receipt/quotes/after-cost/follow-up unverified. Core published Dec8 unchanged. All 20 staged appended outcomes are repetitions of old Dec8/9 target evaluations, not fresh learning. Eight KR intraday targets are distinct relative to reference and main, not exhaustive archive census, 5 down/3 flat, all uncertain, frozen at 03:20 UTC before target. At assistant check 03:48 UTC they were not mature; no result or user delivery asserted. Existing Dec28 daily targets also not mature. Chart 107/108, 471800.KQ empty ValueError. Dec28 public quotes intraday, not daily close; prior Dec24 OHLC 25100/26000/23450/25300 corroborated but volumes differ across sources/scope. https://alphasquare.co.kr/home/stock-summary?code=471800 ; https://kr.investing.com/equities/al-robot-co.ltd.-historical-data ; https://markets.hankyung.com/stock/471800/chart . Official T+1 source contract already recorded; no direct authorized raw response or new root cause. No additional recipe or reuse of the 2520 historical/20 November shadow evaluation samples. No production, model, policy, monitoring, schedule, order or credentials changed. No utility alert.

```json
{
  "archive_sha256": "1939014652bf46a86268b86d364582eb3c071911e3628d7bdbbf1c7f0b7ae7fa",
  "crc_ok": true,
  "original_prefix_hashes_verified": 5,
  "source_run": 52215831408,
  "previous_run": 52192108133,
  "reissued_targets": 12,
  "distinct_vs_reference_targets": 8,
  "novel_scope": "not exhaustive archive census; first target identity must be checked before scoring",
  "vectors_checked": 120,
  "KR_intraday_directions": {
    "down": 5,
    "flat": 3
  },
  "KR_intraday_uncertain": 8,
  "KR_intraday": [
    {
      "symbol": "000660.KS",
      "id": "9a9a384c1902dfa0b7ccde73f541869d08ef7fd2455d97a67b9335ad5e0f319d",
      "observed_until": "2026-12-28T03:05:00+00:00",
      "received_at": "2026-12-28T03:20:09.037705+00:00",
      "issued_at": "2026-12-28T03:20:43.362963+00:00",
      "target": {
        "start": "2026-12-28T03:35:00+00:00",
        "end": "2026-12-28T04:05:00+00:00"
      },
      "direction": "down",
      "neutral_band_pct": 0.22686580947319715,
      "model_sha256": "b6f852351b691586b64028b7950e43fa5f2d1c6c7d826f0c44cd5fcb07f3414b",
      "history_sha256": "e4d104162b1f594450db40ffaff3bfb58b6a25cb8b668ad28efb563aef9b0231"
    },
    {
      "symbol": "005380.KS",
      "id": "f239e88efc5d44aee0e843655c896e4dd173b7297f3d1f458deab9a99a9a9d98",
      "observed_until": "2026-12-28T03:05:00+00:00",
      "received_at": "2026-12-28T03:20:41.520353+00:00",
      "issued_at": "2026-12-28T03:20:43.376214+00:00",
      "target": {
        "start": "2026-12-28T03:35:00+00:00",
        "end": "2026-12-28T04:05:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.2628460426645418,
      "model_sha256": "8bebbccca9a279f7c8f10a3ab31dd0105f758f5f94d54b698a21f2a1b1f4daf6",
      "history_sha256": "6547e5efa81a9f46f30e971a30b0f7bb89005054d61934bcbe2a79142682a33c"
    },
    {
      "symbol": "005930.KS",
      "id": "35c2aa07e1642003ce4809e47f10b100adae5c931ff0ab423e10f8d02a76068c",
      "observed_until": "2026-12-28T03:05:00+00:00",
      "received_at": "2026-12-28T03:20:07.247128+00:00",
      "issued_at": "2026-12-28T03:20:43.361949+00:00",
      "target": {
        "start": "2026-12-28T03:35:00+00:00",
        "end": "2026-12-28T04:05:00+00:00"
      },
      "direction": "down",
      "neutral_band_pct": 0.1799598220731827,
      "model_sha256": "96b62fa5edebbd30f9c5e164dd2ae2bf5c026b5a023cff4f15280e1ff2021f30",
      "history_sha256": "3ec8a15efa4b501042b15e8b464330a0ebe7dbc973e45a8b1705223cbbdbad28"
    },
    {
      "symbol": "035420.KS",
      "id": "0e324d556c34225f21a019a9c6104e473a19253205c765a4a4cdba48921a687b",
      "observed_until": "2026-12-28T03:05:00+00:00",
      "received_at": "2026-12-28T03:20:11.485398+00:00",
      "issued_at": "2026-12-28T03:20:43.363916+00:00",
      "target": {
        "start": "2026-12-28T03:35:00+00:00",
        "end": "2026-12-28T04:05:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.15,
      "model_sha256": "ef3e27cc3aa575d8efe3483c02f73ea07dfc271303aec4a0c116f0ecce22ac96",
      "history_sha256": "a31508efe3d479c43c77be4b9e1575f6b2ef243281cd21b49d9fdad4196ae426"
    },
    {
      "symbol": "207940.KS",
      "id": "6eb868fab769fe02e167e8ac5f410853ecb0e2762788b963bb219155f272f5a9",
      "observed_until": "2026-12-28T03:05:00+00:00",
      "received_at": "2026-12-28T03:20:39.238206+00:00",
      "issued_at": "2026-12-28T03:20:43.375296+00:00",
      "target": {
        "start": "2026-12-28T03:35:00+00:00",
        "end": "2026-12-28T04:05:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.20512087787400796,
      "model_sha256": "117c8624f5c25624d7ff58ffc4e572fdcc5079c7467466dc26a41c2e26334f1b",
      "history_sha256": "c6c8170b2b9fa05b86a42cd17c722b93e240ab9e993b9b44b447b11bf9c7fb84"
    },
    {
      "symbol": "403870.KQ",
      "id": "ac82a2d9e6c7bf9304852685f8efd5a644b1eb0996cf02f57f16945dd633d8ae",
      "observed_until": "2026-12-28T03:05:00+00:00",
      "received_at": "2026-12-28T03:20:13.909940+00:00",
      "issued_at": "2026-12-28T03:20:43.364849+00:00",
      "target": {
        "start": "2026-12-28T03:35:00+00:00",
        "end": "2026-12-28T04:05:00+00:00"
      },
      "direction": "down",
      "neutral_band_pct": 0.21275007162398135,
      "model_sha256": "e08aa6d2d46f85d11dc5f75983975ee938f208d66e636920ad18c0ad74e6735a",
      "history_sha256": "17ecd47af4b548b2eb62031efe278bf168660be1aefab7f07ce151f2414ba718"
    },
    {
      "symbol": "^KQ11",
      "id": "e2934a608b2f341800687f6889c2c43167bcbf08d8f13b399ea4a8e2b73c4c90",
      "observed_until": "2026-12-28T03:00:00+00:00",
      "received_at": "2026-12-28T03:20:00.488443+00:00",
      "issued_at": "2026-12-28T03:20:43.359103+00:00",
      "target": {
        "start": "2026-12-28T03:30:00+00:00",
        "end": "2026-12-28T04:00:00+00:00"
      },
      "direction": "down",
      "neutral_band_pct": 0.15,
      "model_sha256": "27d5fbfc3eddb347eac3f0690a8471abab8804d0247431265bb8f5d534670bcf",
      "history_sha256": "6407415bec078e8352bbaee8f9269f0044ea8f8b8506fee8ecb08beb9c0f9867"
    },
    {
      "symbol": "^KS11",
      "id": "006bd8c0fbb3d1f0f2f6ace96fdf0fa6224cb7f4d0a5134440bc91411f65a099",
      "observed_until": "2026-12-28T03:00:00+00:00",
      "received_at": "2026-12-28T03:19:58.043947+00:00",
      "issued_at": "2026-12-28T03:20:43.358098+00:00",
      "target": {
        "start": "2026-12-28T03:30:00+00:00",
        "end": "2026-12-28T04:00:00+00:00"
      },
      "direction": "down",
      "neutral_band_pct": 0.15,
      "model_sha256": "48bad0ae46a05e094d1c347d13dd452572db54dddf92ebe14dbef95834809709",
      "history_sha256": "a3b1ac48b43037cd683dcf5966e3c218b2ad0a5a6cefe75330594bb0028c40ea"
    }
  ],
  "stage_attempt_counts": {
    "no_call": 20,
    "research_prediction": 20
  },
  "stage_learning_rows": 1071,
  "stage_correct": 434,
  "stage_matrix": [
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
  "stage_brier": 0.6545417667962564,
  "published_correct": "423/1051",
  "new_learning_credit": 0,
  "new_model_trials": 0
}
```
