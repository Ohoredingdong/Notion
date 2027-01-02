# Rejected 49859322795 — US intraday evidence retention (2026-12-17 KST)

Pinned current main 99b61b95524d6b1939c5af74e9acc95c9c4a8c3a; previous comparator f2ecfb5bf5fe545f0ec6f97a35a93d4043a10066. Acceptance, specialist and bounded-autopilot contracts, PR146 (merged), PR147 (open/non-promotion), and both recent-daily experiment documents read. The 2,520 historical diagnostic targets are already used; no new recipe or tuning trial.

## New evidence and failure reproduction

[Actions 49859322795](https://github.com/Ohoredingdong/Notion/actions/runs/49859322795), job 153639508702, 2026-12-16 17:27–17:29 UTC: actual research and UI tests succeeded, stage reported 40 collected groups, 12 frozen predictions, 20 temporary learning updates, 0 promotions; publishing failed at publish_stock_forecasts.py:72 with Invalid stored daily price series. Read the publisher: accuracy_report(work) is evaluated against the merged worktree and latest other feeds before commit, rejecting on data_integrity.check_passed false. [Independent audit 49859755800](https://github.com/Ohoredingdong/Notion/actions/runs/49859755800) skipped; [recovery 49859755650](https://github.com/Ohoredingdong/Notion/actions/runs/49859755650) actually logged needs_diagnosis_not_blind_rerun. Latest health still records 471800 missing_or_invalid_price. No new root cause or authorized source substitution. Do not change this guard.

Downloaded [artifact 17029171434](https://github.com/Ohoredingdong/Notion/actions/runs/49859322795/artifacts/17029171434), 6,156,771 bytes. SHA256 bdd60c2c0f8ddeea28e5150d47f659bde85a968dfb934b20ddd2f66f2eae08fb matched listed digest; ZIP testzip returned no errors. It contains the failed stage, not proof of publication. Its included stock-radar-accuracy-audit.json is still dated to the Dec 8 original forecast/learning snapshot; it is NOT evidence of a successful current publish audit.

Independent Python standard-library Decimal check: all 1,188 stored stage outcomes recalculated from original target_open/close, original frozen band and direction; zero discrepancies (return tolerance 1e-8 percentage points). Original main rows remain exact byte prefixes of stage files; git blob SHA1 independently recomputed against pinned main tree:
- ledger 1,226 original / 1,238 stage; 772997e626f93f3b61f9d175dafb896cfe714e47
- outcomes 1,168 / 1,188; 6639521d9a2adf27f4dfbebc3c417b4fde5460fa
- learning events 1,051 / 1,071; ba61549030d51bf11cff0acf496f02b7c98c38d6
- attempts 6,744 / 6,784; 31e67864d78bd20af82a5f9b307d3a69e2602cc1
- deliveries 171 / 171; b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e

The staged 20 outcome rows relate to original already-issued targets; not 20 new independent shadow outcomes or new official results. No stage learning adopted. Stage reports 434/1,071; official unchanged 423/1,051 (628 wrong). Stage arithmetic is not exchange certification, executable quotes, or human receipt.

## New 12-row research-only cohort

All US regular intraday, observation 17:25 UTC, receipt 17:28:44–17:29:03, issue 17:29:06, archive created 17:29:28, targets 17:55–18:25 UTC (12:55–13:25 EST) on Dec 16. Independently verified chronology including online label-availability <= issue, no target overlaps versus the 1,226 original rows, no matching deliveries or outcomes in artifact, all 72 probability vectors sum to one within 1e-12. No cross-artifact overlap guarantee. At run cutoff these target windows matured but no exact external regular-session boundary bars were obtained; 12 unavailable, zero scored, precision/recall/accuracy undefined. The regular daily session was still open. Do not substitute intraday quote snapshots or daily bars.

Frozen call counts, ordered down/flat/up:
- incumbent 0/12/0
- frequency 0/12/0
- adaptive 0/12/0
- movement_then_direction 0/11/1
- balanced_linear 2/7/3
- balanced_nonlinear 4/5/3

All calls are shadow artifact records; official public delivery and human receipt are not established. All 12 incumbent calls flat, an observable concentration, not a measured loss or improvement. Preserved exact original id, receipt/issue, band, fixed observation and target, six vectors in [projection](./rejected-49859322795-us-intraday-frozen-20261217.psv), commit 0b584585d5791c26b5c57610fa553faa61771cc9, blob 0cea9c406e446474401093529a4675d126179d15. Connector re-read matched original submitted text, and separately generated Decimal projection from verified ZIP matched Git blob SHA exactly. Original full ZIP remains in Actions; permanent full archive not completed, projection omits other provenance fields, no original records overwritten.

External lookup: https://kr.investing.com/equities/al-robot-co.ltd.-historical-data shows Dec 16 close 20,900, open 23,600, high 27,150, low 20,100. https://alphasquare.co.kr/home/stock-information?code=471800 shows same values but time-after-close label (15:59:07). Not exchange-authenticated. Direct public Yahoo chart requests for AAPL 5m and 471800.KQ daily not accessible through web; daily/in-progress quote snapshots https://finance.yahoo.com/quote/AAPL/history/ do not prove the required minute boundaries or upstream exception. No raw source repair established.

## Decision
Zero new model recipes, no repeat training, no promotion, no operational changes or acceptance relaxation. Retention and independent source-prefix/vector checks only. No need for duplicate historical tuning or rerun of the unchanged failure. Timing usefulness not proven; executable quote/receipt/cost and untouched confirmation absent. No orders, funds, credentials, account or other schedule changes.
