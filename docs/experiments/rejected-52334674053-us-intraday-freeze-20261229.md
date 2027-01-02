# US intraday rejected archive preservation, December 29 KST

Pinned main b194b3ae6c4edd888e4aa32afcff35b90df75e70. Read acceptance policies, PR146/147 and recent research including Dec28 KR daily/intraday results. Latest forecast 52334674053 job 161862317484 passed research and UI, failed atomic publication Invalid stored daily price series; audit 52335047520 skipped, recovery 52335047651 job 161863592862 refused blind rerun. Last substantive independent audit 52259139983 job 161608448720 confirms 423/1051, 0/40 sample gates, 21 reissues, 22 overlaps, 56 missing, 76 untimely, 2695/6744 attempt calls, 4049 no calls. No exchange-authenticated prices, actual receipts, executable quotes, after-cost edge or untouched confirmation. Core files Dec8, 107 valid charts and 471800 unavailable; Dec28 public OHLC and differing volume already documented in chart-volume-scope-20261228-1240z.md. No new upstream failure trace. No repeated source probe or relaxation. Original ZIP downloaded and SHA/CRC checked locally before target end; this separate CI rechecks it and retains it. Twelve US intraday targets 16:45–17:15 UTC, all flat, eight uncertain; at initial check they were not mature. No result, publication or receipt asserted. 20 staged outcomes exactly repeat reference, not fresh learning; staged 434/1071 is uncommitted. Existing original 2520 historical/20 November shadow samples already used. No new recipe, retuning, production/monitor/policy change, or promotion. No utility notification.

```json
{
  "artifact": 18065808087,
  "source_run": 52334674053,
  "reference_run": 52237242746,
  "archive_sha256": "b81578cc85964bbb37178398b488eb4a7e52f63f622251ce09c3f61e6e1797fa",
  "crc_ok": true,
  "original_prefix_hashes_verified": 5,
  "frozen_raw_lines_sha256": "28295bd3c23bbe034927afdf68cdc75c094f8859365c400bc464b0a5bfb5e0f4",
  "distinct_vs_reviewed_reference": 12,
  "scope": "not exhaustive archive census; check earliest target and overlap before future scoring",
  "vectors_checked": 72,
  "frozen": [
    {
      "symbol": "AAPL",
      "id": "fc1ea32a34baaff278d9f7a70e909c1cfba24a26f046e1e7fffafeb161c1c4ff",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:11.456145+00:00",
      "issued_at": "2026-12-28T16:17:23.892052+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.15,
      "model_sha256": "64ea35b5cd5227da0e77dca1ab04ad5f99354330653d6f42ad12aa1b34ca91ef",
      "history_sha256": "2d50c17dc1c85db23d59404f4f5658c63467f963e9a26bbdb3757e8027f1fdbb",
      "directional_signal": {
        "uncertain": false,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "AMZN",
      "id": "34b6354865c999ce56e419b8351afe68b9fd16f8ae224c6f30ce2ef35f3e8a74",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:18.535573+00:00",
      "issued_at": "2026-12-28T16:17:23.895027+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.15,
      "model_sha256": "c35b2965d0ea981c12686378a2f00e735526b6272ed7ab44af23df20fb63da3f",
      "history_sha256": "87761f938fa7909c53dc7dc2d990c46d89545fbefedb703173b600131b5c9dbb",
      "directional_signal": {
        "uncertain": true,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "DOCS",
      "id": "bbaaef03df2c4fadddb9d93476ea82dafa50321a9fa3e458f4dc8f43f45d4bd4",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:16.850578+00:00",
      "issued_at": "2026-12-28T16:17:23.893974+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.20152428910210382,
      "model_sha256": "3019bb42137a53f3cff38211d3b642259858f6b7ed47240367a3dc0a6413c8f6",
      "history_sha256": "efdb4e2db446df91ca8c47910d6fa09c4691fe247714f9fd871cd6cc153f5fc8",
      "directional_signal": {
        "uncertain": true,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "EXLS",
      "id": "e0e0648ce368bbfb41125fc482437ab378bdfc9ade3be5f805aff41d229682cd",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:17.640773+00:00",
      "issued_at": "2026-12-28T16:17:23.894543+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.15,
      "model_sha256": "05c6bc679d1f84ab36083d8da4c83fc1a13986ca194356ef706c2a94e8dff9c7",
      "history_sha256": "9c3ea21f46a8721bca65815fea59feb5e43665efed6cfbf5ebacd32f5924a493",
      "directional_signal": {
        "uncertain": true,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "FN",
      "id": "ce6155c587cc4ebbc6442915232f6abe2238f9b8dc941a467260473766a92db3",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:15.643620+00:00",
      "issued_at": "2026-12-28T16:17:23.893486+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.2885387406813285,
      "model_sha256": "17005f29c18193903192a8e7db03c344413fb463ade229a61e650c80f462a295",
      "history_sha256": "780d5f0ee1a916d119cd1fef0cd25b6b4d7e0421691bc9ee0de9e25ba4f3fea4",
      "directional_signal": {
        "uncertain": true,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "META",
      "id": "c3ba512be474096c4113f8aa5808cd0abd0fe9c08f210953fbd105d1376a090c",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:20.569382+00:00",
      "issued_at": "2026-12-28T16:17:23.895968+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.1900207959913769,
      "model_sha256": "9771ee9510b957eceaa39ce452d89f119b582a34c97f7724ad64bd5b13740d37",
      "history_sha256": "2c7730d659d7cc4f733698ce28caa54c9c9238e00c21a13db8973091bedc7e34",
      "directional_signal": {
        "uncertain": true,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "MSFT",
      "id": "1dd8e86b44ed5679e092dd77c1df0db84795fcd6e06ca1a65609a3ba35b75876",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:12.083831+00:00",
      "issued_at": "2026-12-28T16:17:23.891558+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.15,
      "model_sha256": "41e054792e495268971321182bb5ea07d0cffb6cd0f0a06125191da6cba3d15e",
      "history_sha256": "084cfa670defccd5a38b4a876809a34bb20a0475d4bf10179f32e4065e9073b1",
      "directional_signal": {
        "uncertain": true,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "NVDA",
      "id": "95183ab8365acc59b2297e9c7ef4f95bb18e9bbbb34c8c993edd496af6614d04",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:13.576418+00:00",
      "issued_at": "2026-12-28T16:17:23.892538+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.21974225793566404,
      "model_sha256": "cba0c044b8688784239878c23b0e4f28d6127114074a0c4db1121c5841214bb3",
      "history_sha256": "970e96ab74c24cdc3f48e21e12626820680b978a56abc0e2bd6e2b8b10147967",
      "directional_signal": {
        "uncertain": true,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "ON",
      "id": "1d6e26dc53d038f9c464e90b3fdebed179a9401b79a53544540c45762f1b3d66",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:14.279870+00:00",
      "issued_at": "2026-12-28T16:17:23.893014+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.25695665963145814,
      "model_sha256": "235eb0eac77dc9faf55e490e70d6d2a71a8ebc0330f100a541aca6d6451f6d86",
      "history_sha256": "143f607ca667915853f10ce70df88c545174585e4d07e865dfd92e8b545ae7ba",
      "directional_signal": {
        "uncertain": true,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "TSLA",
      "id": "3507c93df95b9fa4b118e2e001dee4b9bdc42a708cbbaf551579aaf282c63b4a",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:19.886553+00:00",
      "issued_at": "2026-12-28T16:17:23.895497+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.31535486264170853,
      "model_sha256": "e8415c949b0fe559cce277ea8e175dd266130d91321dfcfca41728ddf90af4e3",
      "history_sha256": "e517e8f2c94c6faef6322ccec3c4394e9615ba42c823c5ff86ccb07192a0b816",
      "directional_signal": {
        "uncertain": false,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "^GSPC",
      "id": "bd63c33d7525663a8acc6c35366fb983e2844a3d74ab7d180596973deec1bbfb",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:05.594610+00:00",
      "issued_at": "2026-12-28T16:17:23.890316+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.15,
      "model_sha256": "a172c170918037be2dc1e78ed81eeebe47a5a4d74aea16e4dcf3966760345f40",
      "history_sha256": "a69c36c8a3eb4d03b5fe58ec95fa3ef6c6c210fd5938ae3df23d029faa7d9644",
      "directional_signal": {
        "uncertain": false,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    },
    {
      "symbol": "^IXIC",
      "id": "2324f8709494f32c0f3d2d644123a157c4fe65882c608514186137833105d1cc",
      "observed_until": "2026-12-28T16:15:00+00:00",
      "received_at": "2026-12-28T16:17:06.527689+00:00",
      "issued_at": "2026-12-28T16:17:23.891001+00:00",
      "target": {
        "start": "2026-12-28T16:45:00+00:00",
        "end": "2026-12-28T17:15:00+00:00"
      },
      "direction": "flat",
      "neutral_band_pct": 0.15,
      "model_sha256": "3877a0b95059112573660c9e1002e60b7610eb0f57e384d21afbdd3b2dab4659",
      "history_sha256": "92e7e835b5c53bc2fde2b5109c5686f781bca6aeeb2509c6bd40d219f2eb90f8",
      "directional_signal": {
        "uncertain": false,
        "uncertainty_is_not_flat": true,
        "all_original_predictions_still_scored": true,
        "thresholds_are_policy_not_success_probabilities": true
      }
    }
  ],
  "published_matrix": [
    [
      44,
      230,
      65
    ],
    [
      55,
      341,
      53
    ],
    [
      23,
      202,
      38
    ]
  ],
  "published_correct": 423,
  "published_samples": 1051,
  "published_brier": 0.656237764030271,
  "staged_outcomes_repeated": 20,
  "new_learning_credit": 0,
  "new_model_trials": 0
}
```
