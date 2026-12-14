# US index provisional maturity — 2026-12-15 KST

Pinned main 4a7125071b2fcfe2e90f017bf43cb7ad2b57f763; 8 commits since 7c845617a6b16e2f886259508244432cace50e76, no forecast inputs changed. Reviewed acceptance, direction-specialists, bounded-autopilot, PR146/147 and original experiment notes. Used historical 2520 targets and November shadow cohort are not new holdouts. Actual logs: audit 49314133309 failed Invalid stored daily price series; research 49301434415 failed publication after staged 20 forecasts/20 learning updates; independent audit 49250243586 scored 423/1051, 628 wrong. No new model trial or accepted learning. No source repair without new evidence.

Dec 14 US regular session ended 21:00 UTC (06:00 KST Dec 15). Reuters opening report https://www.fidelity.com/news/article/us-markets/202612140932RTRSNEWSCOMBINED_L3N47P16B_1 ; AP final index levels https://apnews.com/article/e3bcc15def76e6735c90f45b11f08d9e . These are secondary-source, not exchange-origin prices. S&P open corroborated by Yahoo history (intraday snapshot; not used for close). Nasdaq open reported at 23623.198. No previous-close substitution. Other 10 US symbols AAPL AMZN DOCS EXLS FN META MSFT NVDA ON TSLA matured but exact final open/close unavailable in checked sources; Yahoo and StockAnalysis results still showed pre-close timestamps, excluded. Do not count these as no-calls or failures. The 8 Dec 15 KR targets have not started. Two freezes refer to the same two index events, never four independent targets. No delivery or live trade inference.

## Freeze 48949142410 (eccbbc212b45ff3a40d179b8d2d527561942f97f)

| Symbol | ID | Open | Close | Return % | Band % | Actual | Issued |
|---|---|---:|---:|---:|---:|---|---|
| ^GSPC | a437bf7ffe9b9dac14512606e1d9da8058036b68e6c4f35054ffb04231d08afc | 7081.46 | 6984.58 | -1.368079464 | 0.5993558729712217 | down | up |
| ^IXIC | c642d84bcdc3fd2c7e1b5484c9173ada4f9a626285f182c4f3a69081f677840e | 23623.198 | 23308.75 | -1.331098355 | 0.8274362983208392 | down | up |

| Method | Correct/2 | Matrix (actual rows down/flat/up) | Brier | Log loss | Down calls/hits/misses/false | Down recall/precision | Up calls/hits/misses/false | Up recall/precision |
|---|---:|---|---:|---:|---|---|---|---|
| issued_d/f/u | 0 | [[0,0,2],[0,0,0],[0,0,0]] | 0.614928761 | 1.009476319 | 0/0/2/0 | 0/null | 2/0/0/2 | null/0 |
| baseline_d/f/u | 0 | [[0,1,1],[0,0,0],[0,0,0]] | 0.764285351 | 1.251407563 | 0/0/2/0 | 0/null | 1/0/0/1 | null/0 |
| incumbent_d/f/u | 0 | [[0,0,2],[0,0,0],[0,0,0]] | 0.614928761 | 1.009476319 | 0/0/2/0 | 0/null | 2/0/0/2 | null/0 |
| online_d/f/u | 1 | [[1,1,0],[0,0,0],[0,0,0]] | 0.711608228 | 1.163351132 | 1/1/1/0 | 0.5/1 | 0/0/0/0 | null/null |
| movement_then_direction_d/f/u | 0 | [[0,2,0],[0,0,0],[0,0,0]] | 0.688984971 | 1.130511539 | 0/0/2/0 | 0/null | 0/0/0/0 | null/null |
| balanced_linear_d/f/u | 2 | [[2,0,0],[0,0,0],[0,0,0]] | 0.600845973 | 0.997556960 | 2/2/0/0 | 1/1 | 0/0/0/0 | null/null |
| balanced_nonlinear_d/f/u | 0 | [[0,0,2],[0,0,0],[0,0,0]] | 0.625853758 | 1.021414413 | 0/0/2/0 | 0/null | 2/0/0/2 | null/0 |

Both events were down; no actual rises or flat outcomes in the checked subset. Three-class balanced accuracy is not estimable. All 12 US daily calls frozen, 2/12 provisional outcomes checked, 10/12 unverified, no abstentions; separate intraday no-calls not reclassified. No promotion or model selection.

## Freeze 49230077590 (8f6ad4df5c945ad2ad254cffd13d93bf864f1263)

| Symbol | ID | Open | Close | Return % | Band % | Actual | Issued |
|---|---|---:|---:|---:|---:|---|---|
| ^GSPC | 8d7308bd89fa3837f9002ad235db457d6e2cc6a7ec192f85b7e8a9c3310c8b6b | 7081.46 | 6984.58 | -1.368079464 | 0.5993558729712217 | down | up |
| ^IXIC | af45f656a066c358ca9672cd7c2738b277ac0b3d07b236740e561a051481e5e9 | 23623.198 | 23308.75 | -1.331098355 | 0.8274362983208392 | down | up |

| Method | Correct/2 | Matrix (actual rows down/flat/up) | Brier | Log loss | Down calls/hits/misses/false | Down recall/precision | Up calls/hits/misses/false | Up recall/precision |
|---|---:|---|---:|---:|---|---|---|---|
| issued_d/f/u | 0 | [[0,0,2],[0,0,0],[0,0,0]] | 0.614928761 | 1.009476319 | 0/0/2/0 | 0/null | 2/0/0/2 | null/0 |
| baseline_d/f/u | 0 | [[0,1,1],[0,0,0],[0,0,0]] | 0.764285351 | 1.251407563 | 0/0/2/0 | 0/null | 1/0/0/1 | null/0 |
| online_d/f/u | 1 | [[1,1,0],[0,0,0],[0,0,0]] | 0.711608228 | 1.163351132 | 1/1/1/0 | 0.5/1 | 0/0/0/0 | null/null |
| movement_then_direction_d/f/u | 0 | [[0,2,0],[0,0,0],[0,0,0]] | 0.688984971 | 1.130511539 | 0/0/2/0 | 0/null | 0/0/0/0 | null/null |
| balanced_linear_d/f/u | 2 | [[2,0,0],[0,0,0],[0,0,0]] | 0.600845973 | 0.997556960 | 2/2/0/0 | 1/1 | 0/0/0/0 | null/null |
| balanced_nonlinear_d/f/u | 0 | [[0,0,2],[0,0,0],[0,0,0]] | 0.625853758 | 1.021414413 | 0/0/2/0 | 0/null | 2/0/0/2 | null/0 |

Both events were down; no actual rises or flat outcomes in the checked subset. Three-class balanced accuracy is not estimable. All 12 US daily calls frozen, 2/12 provisional outcomes checked, 10/12 unverified, no abstentions; separate intraday no-calls not reclassified. No promotion or model selection.

Independent-of-model JS calculated return in ratio and difference forms, verified chronology, identity, unique rows and normalized original probabilities; Brier direct and algebraic forms agree. This is arithmetic cross-check, not independent exchange data or separate implementation CI. All original bytes, official score, thresholds and safety controls preserved. No new model hypothesis, no reused evaluation window, no operational writes, no user receipt, quote or cost evidence. Two-event diagnostic cannot establish timing usefulness.
