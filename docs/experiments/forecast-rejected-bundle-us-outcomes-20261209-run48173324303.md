# Newly matured US cohort: rejected transaction evidence (2026-12-09 KST)

Pinned main 63197994335bf87d2ff34001d4bfc3d5f325aac4. Read acceptance, specialists, bounded-autopilot, merged PR146, unmerged PR147, preregistration/results and preceding 2131z note. The original 2,520 historical targets and previously evaluated 20 shadow targets remain consumed; no new model recipe, refit by assistant, or tuning. No replacement or change to evaluation rules.

## New observation, not operational promotion
Stock Prospective Forecasts [48173324303](https://github.com/Ohoredingdong/Notion/actions/runs/48173324303), job 147856719719, completed collection of 40 groups, 18 research calls/22 no-calls, 12 new frozen forecasts, 12 new learning events and staged 428/1063; atomic publication then failed with `forecast_bundle_accuracy_audit_failed: Invalid stored daily price series`. No new public verification. Recovery [48173680767](https://github.com/Ohoredingdong/Notion/actions/runs/48173680767) explicitly returned retry=false, needs_diagnosis_not_blind_rerun. Independent audit [48177200621](https://github.com/Ohoredingdong/Notion/actions/runs/48177200621) succeeded at 22:31 UTC on unchanged published main: 423/1051, 628 wrong, 0/40 sample gates, timing utility not proven. This is internal accounting consistency, not prediction success. 48 outcome-missing (36 despite later observation, 12 awaiting later observation in main snapshot), 8 pending, 21 later reissues, 22 overlapping, 76 untimely public; 2695/6744 raw attempt calls, 4049 no-calls. Published controller last verified Dec 8 07:05 UTC.

Downloaded rejected-run artifact 16223537468 (6,854,056 bytes); actual SHA256 d905d1bbdbe2c6d44b57db9eca955a27344fe61cd9bab29087f62fd8ac628917 matches registry. ZIP contains 1238 ledger, 1180 outcome, 171 delivery, 1063 learning rows. Independently computed Git blob SHA1 of original line-prefix bytes in staged ZIP: ledger (1226 rows) 772997e626f93f3b61f9d175dafb896cfe714e47, outcomes (1168) 6639521d9a2adf27f4dfbebc3c417b4fde5460fa, deliveries (171) b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e, learning (1051) ba61549030d51bf11cff0acf496f02b7c98c38d6. All match pinned main; no changed originals. New 12 learning prediction IDs unique/disjoint from prior IDs; new 12 *future* calls have no public verification. Do not count those calls as delivered; do not manually merge or replay rejected training.

## Independent recomputation of all 12 previously issued US calls
December 8 regular session 14:30–21:00 UTC; issued Dec 7 21:05:02 UTC, earliest stored public proof Dec 7 21:06:05.136488 UTC, observed outcomes Dec 8 22:11:15.293318 UTC. Python independently joins IDs, checks observation <= receipt <= issue <= public < start < end <= evaluation, sums probabilities, calculates open-to-close percent, frozen band, direction, correctness and multiclass Brier. Separate JS computes return by difference/open and all six frozen probability methods, matching counts/matrices/errors. Not official exchange authenticated candles or human receipt.

| Symbol | Stage open | Stage close | Original band % | Return % | Call | Actual |
|---|---:|---:|---:|---:|---|---|
| AAPL |350.6300|354.0500|0.408474|0.975382|up|up|
| AMZN |256.7850|259.4300|0.860143|1.030040|flat|up|
| DOCS |30.1100|30.1600|0.884768|0.166055|up|flat|
| EXLS |45.4500|45.9000|0.605862|0.990101|down|up|
| FN |316.3600|311.5000|2.586002|-1.536220|flat|flat|
| META |659.9650|660.6200|1.066850|0.099243|flat|flat|
| MSFT |461.8850|476.8800|0.600613|3.246478|down|up|
| NVDA |130.6900|129.8600|2.954537|-0.635092|flat|flat|
| ON |65.3700|62.2200|1.822275|-4.818726|flat|down|
| TSLA |359.5450|364.7000|1.591632|1.433756|flat|flat|
| ^GSPC |7235.2900|7257.0801|0.603907|0.301163|down|flat|
| ^IXIC |23899.2715|24026.1055|0.833330|0.530702|down|flat|

All 12 scored in rejected transaction only; active 5/12, 7 wrong; actual down/flat/up 1/7/4, predicted 4/6/2. Up precision 1/2, recall 1/4, missed 3, false 1; down precision 0/4, recall 0/1, missed 1, false 4; flat precision 4/6, recall 4/7. Matrices below rows actual, columns predicted down/flat/up; no new probabilities created.

| Frozen method | Correct/12 | Matrix | Brier | Log loss |
|---|---:|---|---:|---:|
| active |5|[[0,1,0],[2,4,1],[2,1,1]]|0.6128624753|1.0253243199|
| baseline |7|[[0,0,1],[0,5,2],[0,2,2]]|0.6300916137|1.0440931205|
| adaptive |6|[[0,1,0],[1,5,1],[2,1,1]]|0.5911923350|0.9999993793|
| movement_then_direction |7|[[0,1,0],[0,7,0],[0,4,0]]|0.5865098428|0.9861617991|
| balanced_linear |4|[[0,1,0],[2,4,1],[3,1,0]]|0.6411828640|1.0632352122|
| balanced_nonlinear |4|[[0,0,1],[4,2,1],[0,2,2]]|0.6682464445|1.1049031084|

Always-flat also 7/12. Cascade higher accuracy with zero directional capture is not a pass. Staged aggregate (not published) 428/1063=40.2634%, 635 errors; matrix [[44,231,65],[57,345,54],[25,203,39]]. Up precision 39/158=24.68%, recall 39/267=14.61%; down precision 44/126=34.92%, recall 44/340=12.94%. Versus published down precision 36.07% and recall 12.98%, both worsen. Always-flat 456/1063, lead 28. Published 423/1051 remains authoritative; staged data cannot be a new eligible training batch if already persisted by later legitimate run. No per-group gate established, no promotion, no confidence claim; this cohort is now inspected, not untouched confirmation.

## External price validation, limits
Retrieved post-close Yahoo historical entries META (659.97,660.62) and NVDA (130.69,129.86) agree at displayed precision; same provider as collector, not independent exchange source. TSLA (360.03,364.70) differs in opening price from stage 359.5450; both flat at fixed 1.591632% band. AP closing S&P/Nasdaq 7257.08/24026.10 agree to display precision with stage closes, but no independently verified opening price. Sources:
- https://finance.yahoo.com/quote/META/history/
- https://finance.yahoo.com/quote/NVDA/history/?trk=public_post_comment-text
- https://finance.yahoo.com/quote/TSLA/history/?.tsrc=fin-srch&p=TSLA
- https://apnews.com/article/6070d27fec8b7d8d78c399395771e57e

Other retrieved pages for AMZN, DOCS, EXLS, FN, MSFT, ON, index variants either explicitly intraday/previous close or lack final-session evidence; reject as final. In particular EXLS ChartExchange intraday open 45.78 differs from stage 45.45 and illustrates sensitivity: if 45.78 opening and staged 45.90 closing were assumed (not established), return would be 0.2621%, flat rather than up. Do not silently resolve the discrepancy or change the recorded actual. Source https://chartexchange.com/symbol/nasdaq-exls/historical/. Official source, actual tradeable quotes, all 12 independent final OHLC, user receipt and costs remain unverified.

## Decision
No new causal chart repair established beyond the existing recurring global publication gate failure. Do not bypass it, rerun blindly, publish the rejected ZIP, or retune on these now-inspected results. No additional source-code change or new model trial; this run performed new artifact retrieval, original-byte verification, independent measured cohort comparison and limited external checks. Existing strict-green, monitoring, policies, main and original forecast ledger unchanged. Eight KR daily targets not yet closed. timing_utility=not_proven.
