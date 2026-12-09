# Rejected forecast bundle replay and price revisions — 2026-12-09

Pinned main: fd164e55a2d54a2cf56e7066045dae613f4cf14e. Read the timing acceptance, direction specialists, bounded autopilot contracts, PRs 146/147, recent-daily preregistration/results and artifact preservation note. PR 147 remains open; no new recipe or tuning on the already-used 2,520 diagnostic targets. The preserved November shadow evidence was previously scored according to the preservation record; this run does not count it again.

## Evidence and independent reproduction

Downloaded both original rejected-run ZIPs, verified ZIP CRCs and matched the Actions SHA256 metadata:
- run 48173324303, artifact 16223537468: d905d1bbdbe2c6d44b57db9eca955a27344fe61cd9bab29087f62fd8ac628917.
- run 48227222255, artifact 16248720449: 8e28cef8c55ef9de51915208f448e42dd17e80d70c23f5eea640d3b334a6d3ae.

Independent standard-library JSON/Decimal comparison, without importing model or audit code: map rows by id (delivery by verification_id), compare full objects, recompute 100*(close/open-1) against the frozen neutral band, verify original argmax and correctness. The second bundle contains 1246 ledger rows vs 1238; 1226 shared rows identical, 12 earlier rejected calls absent, 20 different new staged calls. Both contain exactly the same 1180 outcome IDs. 1168 outcome rows match, 12 have different evaluation/receipt timestamps, five also have revised opens and arithmetic returns. No new scored outcome ID between the two rejected runs.

| Symbol | Prior return % | Later return % | Frozen band % | Original call / actual |
|---|---:|---:|---:|---|
| AMZN | 1.030040 | 1.004472 | 0.860143 | flat / up |
| META | 0.099243 | 0.098493 | 1.066850 | flat / flat |
| MSFT | 3.246478 | 3.245359 | 0.600613 | down / up |
| NVDA | -0.635092 | -0.695881 | 2.954537 | flat / flat |
| TSLA | 1.433756 | 1.297118 | 1.591632 | flat / flat |

All 12 actual directions unchanged. Independently reproduced confusion matrix in down,flat,up order (actual rows/prediction columns): [[0,1,0],[2,4,1],[2,1,1]], Brier 0.6128624753, 5/12 correct, 7 wrong. Up: 1 hit / 2 calls / 4 actual, precision 50%, recall 25%, 3 missed and 1 false. Down: 0 hits / 4 calls / 1 actual, precision and recall 0%, 1 missed and 4 false. Flat: 4 hits / 6 calls / 7 actual. This is the SAME previously assessed US cohort, not 12 additional future outcomes. These prices are supplier observations, not independently exchange-verified opens or execution prices.

The 1063 learning-event IDs are identical in both rejected bundles. Twelve events have different available_at/learned_at; one (DOCS, event 7a7d5a16bd8e63747f8f4f8efe23e5f79f0adcb8050fc3af21ef89a783d4c2bd) also has a different weights_after hash with the same weights_before hash, actual class and frozen prediction. Compare terminal DOCS weight arrays: five elements differ, maximum absolute difference 6.94e-18; all other group fields identical. This is observed floating-point-scale variability, not demonstrated directional drift; exact cause not established. Preserve both rejected versions, do not recast one as the earlier event or approve relaxed integrity thresholds. No evidence of duplicate committed training: both transactions failed publication.

Verified original prefixes by independently constructing Git blob SHA1 over exact bytes:
- 1226 ledger lines 772997e626f93f3b61f9d175dafb896cfe714e47
- 1168 outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa
- 171 deliveries b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e
- 6744 attempts 31e67864d78bd20af82a5f9b307d3a69e2602cc1
All match the pinned main blobs. Neither archive is an authorized replacement for main. Earlier rejected attempts remain distinct evidence.

## New calls, not results

Second rejected run: 40 attempts, 20 calls (50%), 20 no-call. US daily 12 calls (2 up, 2 down, 8 flat); KR intraday 8 calls (0 up, 3 down, 5 flat), target 2026-12-09 04:30–05:00 UTC. Other 12 US intraday attempts lack regular session time and 8 KR daily targets already started or delivery window too short. All 20 calls satisfy observed_until <= received_at <= issued_at < target.start; zero matching public delivery IDs. At run review the eight KR targets had ended but their independent completed minute data were not obtained; the US targets had not started. No scoring or user-receipt claim for those new staged predictions. Do not publish them retroactively. The 12 earlier rejected calls remain preserved in their original archive.

## Workflow conclusions and decision

Latest 30 runs reviewed. Forecast 48227222255 failed at atomic publication: Invalid stored daily price series. Independent audit 48227557441 skipped. Prior actual independent audit 48177200621 succeeded on old published evidence: 1051 scored / 423 correct, 0/40 groups meet minimum. Recovery 48227557581 completed but explicitly retry=false, needs_diagnosis_not_blind_rerun. A later Stocks Dashboard run 48230290202 and Pages build 48230747725 succeeded, not a successful forecast publication. The pinned main audit's chart timestamp remains 2026-12-08; not evidence of recovery today.

Official historical total remains 423/1051 (40.2474%), 628 errors. Both rejected bundles have the same provisional 428/1063 (40.2634%), 635 errors; no incremental improvement between them. Provisional confusion matrix [[44,231,65],[57,345,54],[25,203,39]]; down precision 44/126, recall 44/340; up precision 39/158, recall 39/267. Published and unpublished cohorts remain separate. No new model experiment (0 this run), no retuning, no production code or model change. The existing chart-diagnosis research already addresses missing source data; the price revisions and sub-1e-17 weight differences do not establish a new causal code defect requiring another patch. No change to strict-green, schedule, monitor, thresholds, orders or secrets.

Limits: original archives verified, but no official exchange raw price/quote or executable quote comparison, actual human receipt, after-cost benefit, new untouched confirmation, supplier root-cause fix, or new published model performance. The two Actions artifacts currently retain their original archive bytes; this note is a comparison, not permanent ZIP backup. Timing utility not proven.
