# Newly matured KR intraday cohort — 2026-12-07, outcome run 47750461167

Research-only read-only diagnostic, not a new model trial. Pinned main `22073eecad8cb7c990272d25d7df971ac434f400`; compared prior `d0c5adceec4720500cf40b460dc0a64855f41cf5`. The following five original UTF-8 streams were fetched at both commits and all previous complete contents were exact prefixes (no deletion or rewrite): ledger 1190→1198 (`8a8528087af58323dc8ec9f1493271fe4bb3d30a`); outcomes 1124→1132 (`2129f307dc84d62e98c1c9261ef6da5de8363e4e`); deliveries 166→167 (`4aa3ea679571f6f713453ba1a434131f5a09af24`); learning events 1007→1015 (`37a03a66a141138b0f06f2758e61e7db794a77f8`); attempts 6544→6584 (`1b971d86458618321bd6dc58738b96c60d3fda62`).

[Original issuance run 47729290600](https://github.com/Ohoredingdong/Notion/actions/runs/47729290600): original issue 01:30:18 UTC (10:30 KST), public check 01:31:19.353508 UTC, target 01:40–02:10 or 01:45–02:15 UTC. [Outcome run 47750461167](https://github.com/Ohoredingdong/Notion/actions/runs/47750461167) job 146401856340: actual logs show 40 groups, 8 new frozen predictions and 8 new eligible learning updates; 0 promotions. The eight old outcomes were observed in stored provider results at 04:38:24.102675 UTC, not at the target end. [Independent audit 47750914339](https://github.com/Ohoredingdong/Notion/actions/runs/47750914339), job 146403287816: original log confirms ledger arithmetic, chronology, census, learning and coverage checks consistent; 1015 scored/404 correct, zero integrity errors, 0/40 groups reach the minimum. [Recovery 47750914229](https://github.com/Ohoredingdong/Notion/actions/runs/47750914229) skipped, job log 404. Separate independent JS joined all 1015 learning IDs to original ledger/outcome/earliest public proof, recalculated target return, original band labels, argmax, Brier, log loss and observation/receipt/issue/public/target/evaluation/learning time order: 0 mismatches, 1015 unique learning event keys. This is internal stored-price verification, not venue-certified raw prices; actual Korean venue distinction, human receipt and executable quote remain unverified.

## New cohort, 8 frozen targets only
All eight original incumbent calls flat; actual up 4, flat 4, down 0. Same frozen probabilities for all four existing challengers and frequency baseline; no backfilled candidate probabilities. Confusion matrices rows actual down/flat/up, columns predicted down/flat/up.

| Frozen method | Correct / 8 | Confusion | Brier | Log loss |
|---|---:|---|---:|---:|
| Incumbent | 4 | [[0,0,0],[0,4,0],[0,4,0]] | 0.5711945030 | 0.9646093455 |
| Frequency | 4 | same | 0.6491666454 | 1.0836186759 |
| Adaptive | 4 | same | 0.5718616225 | 0.9669973943 |
| Movement then direction | 4 | same | 0.5865961856 | 0.9780601563 |
| Balanced linear | 5 | [[0,0,0],[0,4,0],[0,3,1]] | 0.6045843215 | 1.0020802705 |
| Balanced nonlinear | 3 | [[0,0,0],[1,2,1],[0,3,1]] | 0.5767510165 | 0.9660825725 |

Up recall 0/4 for incumbent, frequency, adaptive and movement; 1/4 for each balanced method. Up precision undefined when no up calls, 1/1 linear, 1/2 nonlinear. Down recall undefined for every method (no actual down); down precision undefined except nonlinear 0/1. Flat precision/recall incumbent et al 4/8 and 4/4; linear 4/7 and 4/4; nonlinear 2/5 and 2/4. Nonlinear false-up and false-down each one. The one extra correct linear call comes with worse Brier/log loss and cannot demonstrate both directions. All eight constitute overlapping market-clock exposures on one observation day, not eight independent market regimes.

| Symbol | Return % | Original band ±% | Actual | Incumbent | Movement | Linear | Nonlinear |
|---|---:|---:|---|---|---|---|---|
| 000660.KS | 1.342009 | .630812 | up | flat | flat | flat | flat |
| 005380.KS | .746269 | .249624 | up | flat | flat | flat | flat |
| 005930.KS | .158983 | .589156 | flat | flat | flat | flat | up |
| 035420.KS | -.366077 | .412507 | flat | flat | flat | flat | flat |
| 207940.KS | -.150716 | .371184 | flat | flat | flat | flat | flat |
| 403870.KQ | .848485 | .821328 | up | flat | flat | flat | up |
| ^KQ11 | -.131620 | .619535 | flat | flat | flat | flat | down |
| ^KS11 | .440370 | .438546 | up | flat | flat | up | flat |

Displayed decimals rounded only; computations used original precision. Flat dominance is reproduced, not a newly established causal mechanism. No new hypothesis justified on this examined one-day cohort. No candidate fitting, promotion or threshold/coverage changes. This cohort is now used and cannot be treated as untouched final confirmation.

## Cumulative original forward ledger
404/1015 = 39.802956%; 611 errors, compared with 400/1007 previously. Version 1.0 69/208; 1.1 335/807, different time periods. Matrix [[42,228,61],[52,330,51],[23,196,32]], balanced accuracy 0.3388343229, Brier 0.6566091722. Up hits/calls 32/144; hits/actual 32/251; false 112, missed 219. Down 42/117 and 42/331; false 75, missed 289. Flat 330/754 and 330/433. Attempt coverage 2631/6584 (39.9605%), no-call 3953 (session deferred 2563, missed delivery window 1384, source lock 2, rate limit 4); not eligible opportunity coverage. Census at audit snapshot 21 later issues, 22 overlaps, 36 missing, 76 untimely public, 28 pending. Eight new calls for 04:50–05:20 UTC (13:50–14:20 KST), 2 down/6 flat, published 04:39:27.692179 UTC; not scored until new outcome source actually arrives.

The existing #147 one-recipe trial remains held: 2520 used historical targets (39.56% candidate history versus 37.5% original prospective score are distinct); 20 already evaluated shadows (2/20 candidate, both directional recalls 0; documented in 20261123 replay). Artifact 13750188846 metadata still reports unexpired through 2026-12-10 09:25:39 UTC; no new extraction this run. No reuse for selection or learning. New model trials 0, original experiment cumulative recipe trials 1.

Separate existing display audit [47750914307](https://github.com/Ohoredingdong/Notion/actions/runs/47750914307) failed catalog_forecast_identity_set_mismatch; health [47750997583](https://github.com/Ohoredingdong/Notion/actions/runs/47750997583) reported existing full-universe mismatch and stale extended forecast, plus financial data freshness. These are separate monitoring scope, not a new directional model fix. No changes to monitor, original records, approval rules or operating model. No external raw-minute/quote evidence, receipt, cost/risk superiority, untouched confirmation or timing utility established. `timing_utility=not_proven`. No orders, accounts, fees or secrets changed.
