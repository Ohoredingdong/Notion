# US public price field integrity — 2026-12-15 KST

Research-only source exclusion, not a new forecast experiment. Pinned main 372c80e8cf58324142c9cf33fb52021d4cf86d22; PR147 head before note db7b5f1ce8ed0d95fefcbbb8acf39ce836f8b5a8. Read PR146 provenance fix, PR147 and both original experiment documents, three acceptance policies and current core evidence identifiers. Prior sensitivity record rejected-us-source-sensitivity-20261215.md already covers the 12 US conditional outcomes. Do not count them again.

## New reproducible source defect
MarketBeat historical tables accessed on Dec 15 label a column Opening Price. The selected contiguous displayed rows below have 20/20 adjacent comparisons in which that field equals the prior displayed session's close exactly. In 11/23 rows the labeled open is outside the same row's reported high-low range. This rules out treating these tables as internally consistent same-session OHLC. It does not establish the provider's internal implementation or whether other pages are affected. No assumption that all previous-close equality is an error in isolation. DOCS page ends Dec 11 and supplies no Dec 14 regular-session close.

Rows below are displayed dates newest first, values in USD in order open/close/high/low, transcribed for the reproducible field test (not operational price data):
- EXLS dates Dec 14,11,10,9,8,7: 44.25/43.89/44.69/43.84; 44.63/44.25/44.82/44.01; 45.46/44.63/45.30/44.55; 45.90/45.46/46.13/45.27; 45.47/45.90/45.97/45.44; 45.97/45.47/45.57/45.29.
- FN dates Dec 14,11,10,9,8,7,4,3,2,1,Nov 30: 332.90/315.82/346.77/314.85; 325.80/332.90/339.15/320.45; 336.56/325.80/338.22/322.44; 311.50/336.56/337.09/302.99; 312.71/311.50/316.36/305.68; 323.13/312.71/312.85/293.52; 360.91/323.13/344.00/320.51; 351.54/360.91/374.04/352.34; 361.99/351.54/359.70/342.25; 326.07/361.99/369.30/328.00; 307.59/326.07/332.76/308.92.
- DOCS dates Dec 11,10,9,8,7,4: 29.23/30.37/30.87/29.83; 29.75/29.23/29.61/28.79; 30.16/29.75/30.40/29.25; 30.10/30.16/30.54/29.57; 29.31/30.10/30.50/29.34; 28.03/29.31/29.45/28.01.

Independent JavaScript and Python Decimal implementations agree: for each newest-first sequence a, count a[i].open == a[i+1].close and separately count open < low or open > high. EXLS 5/5 equal, 2/6 invalid; FN 10/10 equal, 6/11 invalid; DOCS 5/5 equal, 3/6 invalid. This is a fixed source diagnostic, not model selection or an exchange-price verification.

Quantellect explicitly labels EXLS Dec 14 as a completed session with 44.50/43.89 open/close, consistent with one prior scenario; ChartExchange shows 44.66/43.90. MarketBeat displays 44.25/43.89 (44.25 also Dec 11 close). Same-close open-to-close arithmetic differs: -1.3707865% vs -0.8135593%; the original EXLS band 0.5934724198312743% is not changed. Both imply down conditionally, neither makes MarketBeat an accepted open source. Reject these MarketBeat opening columns for this cohort and keep all three unresolved US exact outcomes unverified. No adjustment, backfill, or use of this source as training input. This note does not establish a defect in the operational Yahoo collector.

Sources:
- https://www.marketbeat.com/stocks/NASDAQ/EXLS/chart/
- https://www.marketbeat.com/stocks/NYSE/FN/chart/
- https://www.marketbeat.com/stocks/NYSE/DOCS/chart/
- https://quantellect.ai/us/stocks/nasdaq/exls/price-history/2026-12
- https://chartexchange.com/symbol/nasdaq-exls/historical
- https://www.newspim.com/news/view/20261215000421 (KR 471800 explicitly intraday at 10:15 KST Dec 15, not closing evidence)

## Operational disposition
Checked actual job logs 151739374638 (49314133309), 151694501769 (49301434415), 151518193816 (49250243586), 151452628531 (bounded recovery). Publication/accuracy failure remains Invalid stored daily price series in those runs; independent audit execution succeeded, not prediction utility. Core ledger blob 772997e626f93f3b61f9d175dafb896cfe714e47 and outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa unchanged from prior note. No new accepted results, 423/1051 official correct, 628 wrong; 0/40 groups reach minimum gate. Nov 10 run 42790476451 artifact listing empty; prior preserved evaluation not repeated. 2520 historical targets already consumed. KR Dec 15 session not yet mature at this run's cutoff. Source repair not claimed: upstream 471800 failure remains unisolated, no repeated failed supplier experiment. No new model hypothesis, learning, code change, deployment, policy change, or promotion; no new independent exchange price, quote, user receipt, cost/risk or untouched confirmation. Source exclusion is an evidence-handling decision only. Preserve all original probabilities, bands, timestamps and prior metrics. No approval.
