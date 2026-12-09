# Post-close source cross-check — 2026-12-09 09:13 KST

Pinned main f020a241eec1ee16d106c9736ed2d33590045587. Compare against previous 63197994335bf87d2ff34001d4bfc3d5f325aac4: one commit, only commodities-data.json. Read all three contracts, PR146 actual patch, PR147 metadata (draft, not merged), preregistration and results, and prior chart-failure diagnostic result at a9815af3946dae99c0cbea595189d9ee76e936e6. Original 2,520 historical targets and 20 shadow records remain used; artifact 13750188846 registry unexpired and digest f8f4592b3437a368377418d926797b519cc6bf943c238dd2ffdf6e13ff176077 unchanged, not downloaded again. No new model hypothesis, no reuse of evaluation set to tune.

## New price evidence and independent check
Prior rejected-run note at bcf101bf6512f1bd5b4b422ba29dd30f42c943ca records the Dec 8 US cohort and EXLS unresolved opening-price discrepancy. New search retrieved Stock Titan EXLS chart showing Open 45.45, Close 45.90, after-hours 45.90, as of 4 PM ET; Stock Titan overview explicitly refreshed December 8. Simply Wall St explicitly dates last close 45.90 to 2026-12-08. This supports the staged EXLS prices, but only one post-close page provides an opening price and sources are not exchange-authenticated raw records. Independent data-vendor ancestry is unverified. ChartExchange's 45.78 opening and 45.95 last price are still explicitly intraday (14:50:56 ET), and Investing 45.42/45.96 lacks definitive closing evidence; neither is substituted as final. Retain discrepancy, no relabel. AAPL Yahoo history query variant explicitly at close 4:00:01 PM EST and Dec 8 row 350.63/354.05 agrees with stage; same provider as collector, not independent exchange verification. Alternate Yahoo history variants have the same date but explicitly market-open observations, including 09:32:18 ET showing a 350.20 partial close.

Python Decimal oracle and separately executed JS using c/o-1 agree on displayed price arithmetic with the original displayed band:
| Case | Open | Close or partial value | Band % | Return % | Label | +/- half-cent worst-case interval % |
|---|---:|---:|---:|---:|---|---|
| EXLS post-close |45.45|45.90|0.605862|0.990099|up|[0.967990,1.012213]|
| EXLS alternate opening, sensitivity only |45.78|45.90|0.605862|0.262123|flat|[0.240253,0.283998]|
| AAPL post-close |350.63|354.05|0.408474|0.975387|up|[0.972521,0.978253]|
| AAPL 09:32 partial, invalid for final target |350.63|350.20|0.408474|-0.122636|flat|[-0.125487,-0.119786]|

EXLS alternative cannot be explained by cents rounding; with close 45.90, the displayed band puts up/flat boundary at open 45.623584. New AAPL contrast reproduces a real *source selection* risk: a same-date early daily row would falsely turn a correct up call into a wrong one. Existing completed-session guards already require final observation, so no claim that this defect exists in the production collector and no duplicate repair. Neither contrast is a new model test or a new target. No actual label change. AMZN, DOCS, ON, MSFT searches still explicitly intraday; FN final pair not established. Do not count missing independent prices as verified. Other prior confirmations META/NVDA/TSLA and index close-only are unchanged.

Sources:
- https://www.stocktitan.net/charts/EXLS/
- https://www.stocktitan.net/overview/EXLS/
- https://simplywall.st/stocks/us/commercial-services/nasdaq-exls/exlservice-holdings/future
- https://chartexchange.com/symbol/nasdaq-exls/historical/
- https://ng.investing.com/equities/exlservice-holdin-historical-data
- https://finance.yahoo.com/quote/AAPL/history/?p=AAPL
- https://finance.yahoo.com/quote/AAPL/history/?ltr=1
- https://finance.yahoo.com/quote/AMZN/history/
- https://stockanalysis.com/stocks/docs/history/
- https://chartexchange.com/symbol/nasdaq-on/historical
- https://finance.yahoo.com/quote/MSFT/history/?ltr=1

## Actual execution and preservation
Latest 30 Actions entries fetched successfully; no newer prospective forecast, independent evidence audit or recovery run than 48173324303, 48177200621, 48173680767 respectively. Re-read their actual job logs: publication failure Invalid stored daily price series; independent audit 423/1051, 628 errors, 0/40 minimal gate; recovery retry=false needs_diagnosis_not_blind_rerun. New canonical UI verification 48189664609 succeeded (actual browser and public page steps); Pages deployment 48193573297 succeeded, but neither publishes new forecast evidence nor demonstrates prediction utility. Last controller still Dec 8 07:05 UTC. Existing blob identities verified unchanged: ledger 772997e626f93f3b61f9d175dafb896cfe714e47; outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa; deliveries b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e; attempts 31e67864d78bd20af82a5f9b307d3a69e2602cc1; learning events ba61549030d51bf11cff0acf496f02b7c98c38d6; learning state 167e4038cf5aebaa40752a9790227c17d28bc4f4. No repeat full ledger scoring; current KR 8 daily targets are in progress, not completed. Previously rejected US 12 remain segregated, staged 428/1063 with 635 wrong, not operating score and not new learning. Official up 38/156 precision, 38/263 recall; down 44/122 precision, 44/339 recall; 2695/6744 attempt calls (4049 no-calls). No source or target alterations.

## Decision
The new evidence strengthens previously examined AAPL/EXLS price checks but is insufficient for final exchange authentication. No new eligible matured target or proven new causal code defect. Diagnostic prototype from prior run remains unmerged; reviewed existing completed-session regression tests but did not rerun original full suite or live provider (local git network unavailable; no new CI workflow or blind rerun). No new model recipe, code modification, manual learning, operating replacement or schedule changes. No official raw bars, executable quotes, human receipt, after-cost advantage or untouched follow-up established. Original safety controls and data monitor remain unchanged. timing_utility=not_proven.
