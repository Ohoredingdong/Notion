# Rejected run 51588569420 — exact archive preservation and independent replay

Pinned main c38cf339a8f10d21550a8b9b4edddeb24b64c978; source run head add1a457e6dab3764f766cb501d2cc91fcef7336. Source job 159447975191 model/UI stages passed, atomic publish failed Invalid stored daily price series. Recovery 51588885162 explicitly retry=false; dependent independent audit 51588885110 skipped. No new candidate, no tuning, no promotion. Historical 2520 and November shadow 20 already used. Compare against exact prior KR archive 17748447623 and US archive 17719981185, not an exhaustive archive census. No new calls treated as first issuance if matched. US Dec24 target closes Dec25 03:00 KST, KR Dec28 target not mature at source issuance. No early scoring. Stage results are NOT public operating results or evidence of user receipt. All original prefixes verified. Chart remains 107/108 with known 471800 ValueError; public Dec24 OHLC corroborated but differing volume and no authenticated complete regular-session source; no fabricated bars or guard changes. No new external raw quotes/cost edge/untouched confirmation.

```json
{
  "source_run": 51588569420,
  "artifact": 17769990429,
  "archive_sha256": "109ae6d86bf593ae51b7d868df1f9752d5642a1869c3ff142baa200eb2381aa7",
  "git_blob": "fd9290fbb53de4b2e5debcde0336f46a41f313de",
  "ledger_rows": 1246,
  "outcome_rows": 1188,
  "new_frozen_rows": 20,
  "new_by_market": {
    "KR": 8,
    "US": 12
  },
  "reissues_against_two_exact_earlier_archives": 20,
  "new_target_keys_vs_checked_archives": [],
  "reissue_direction_changes": [
    {
      "symbol": "EXLS",
      "earliest_direction": "flat",
      "reissue_direction": "up"
    },
    {
      "symbol": "TSLA",
      "earliest_direction": "down",
      "reissue_direction": "flat"
    }
  ],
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
  "verified_probability_vectors": 120,
  "uncertain": 20,
  "stage_only": true
}
```
