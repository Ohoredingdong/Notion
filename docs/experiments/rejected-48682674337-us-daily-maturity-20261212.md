# US daily frozen cohort maturity — Dec 12 2026 KST

Cutoff 2026-12-11T21:48:20Z. Pinned main 1d4c1b9c7f468795481258b4ec3dc2fe9f687a88, identical to preceding no-call replay record. Read acceptance, direction specialists, bounded autopilot, PR146 (merged), PR147 (open/unmerged), recent-daily preregistration/results. Artifact 13750188846 absent from original run listing; no new evaluation of its already used cohort. Historical 2520 targets remain consumed; extra recipe trials cumulative 1, this run 0/1.

## New matured target, not new scored evidence

Read research branch frozen file rejected-48682674337-us-daily-frozen-20261211.txt, blob 0dd038bf102f67cbb1731db30690a6b395695541, independently checked against previous preservation record. JavaScript checked 12 unique symbols and IDs, all 72 normalized finite probability vectors, positive original bands, active argmax matches stored direction, and observed <= received <= issued < target start < target end. Zero invalid rows. Fixed US regular session 2026-12-11 14:30–21:00 UTC is now over. No score before verified target end.

Predicted distributions (down/flat/up), not actual results:
active 4/7/1; frequency 0/8/4; adaptive 3/7/2; movement_then_direction 2/10/0; balanced_linear 7/4/1; balanced_nonlinear 4/5/3. All 12 targets retained; none omitted for difficulty. Actual labels, correctness, direction precision/recall, Brier and log loss remain null; 12 unscored, no new calls or training in official ledger.

## Reproduced source-finality problem with external evidence

The public history search results available in this run contain the target date but are demonstrably still intraday snapshots. Do not accept a row just because the column is labelled Close or the local clock is after target end.
- https://finance.yahoo.com/quote/AAPL/history/ : Dec 11 row open 341.13 / Close 340.81; page says Market Open, 2:12:53 PM EST. Alternate https://finance.yahoo.com/quote/AAPL/history/?ltr=1 gives Close 341.00, Market Open 2:34:38 PM EST.
- https://chartexchange.com/symbol/nasdaq-aapl/historical/ : open 341.42 / Close 340.79, Market Open 2:15:10 PM EST; provider open differs as well.
- https://finance.yahoo.com/quote/AMZN/history/ : open 251.00 / Close 252.40, Market Open 2:05:26 PM EST.
- https://chartexchange.com/symbol/nasdaq-exls/historical/ : open 44.49 / Close 44.35, Market Open 3:34 PM EST.
- https://finance.yahoo.com/quote/META/history/ and https://finance.yahoo.com/quote/NVDA/history/ explicitly Market Open 2:16:59 and 2:38:37 PM EST respectively.
- https://finance.yahoo.com/quote/%5EGSPC/history/?p=%5Egspc : open 7035.73 / Close 7089.06, Market Open 2:41:25 PM EST. AP's final index report https://apnews.com/article/33be69a04075b597a0b49321d8698ea1 gives S&P 500 7066.17, Nasdaq 23587.96, but does not establish both exact paired regular-session opens and closes. The partial Yahoo index close differs from reported final by 22.89 points. Do not substitute either intraday close or prior-session change.
- Direct retrieval of Yahoo DOCS, FN, MSFT, ON, TSLA and ^IXIC history URLs was unsuccessful; no verified final OHLC pair obtained. Searches did not establish a complete comparable cohort. No inferred final values or partial cohort selection.

This independently reproduces the danger of time-of-observation mismatches, not the cause of the production missing-bar failure. No new source/model patch: already known daily finality problem, no verified replacement input. No changes to original records or thresholds. Exact post-session price pair and exchange-source verification remain missing; future comparison pending source evidence, not future market time.

## Existing gate remains enforced

Read latest actual workflow logs: 48866529375 failed atomic publication (Invalid stored daily price series); recovery 48866919716 refused blind rerun; audit 48866919976 skipped. Same runs as preceding record, not new evidence. Stored ledger 772997e626f93f3b61f9d175dafb896cfe714e47, outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa, deliveries b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e, learning events ba61549030d51bf11cff0acf496f02b7c98c38d6 remain unchanged. Last independent score 423/1051 (628 wrong); 0/40 groups at minimum gate. Do not replace with rejected staged 434/1071. Current chart audit code rejects missing/invalid bars; do not bypass. No trading, model promotion, duplicate learning, code modification or change to strict-green or separate error monitoring. Actual user receipt, executable quote, after-cost utility and independent confirmation remain unverified.
