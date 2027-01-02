# Paired prospective KR daily evidence — 2026-12-08
Pinned main: dfb795ed28683bf6a066c221719f68d36b4a210b. Previous pinned main: 72e724b7ef413e9db744ef836df9a08edead40bb.
[Forecast run 48007333680](https://github.com/Ohoredingdong/Notion/actions/runs/48007333680), job 147276606051; [Independent audit 48007821622](https://github.com/Ohoredingdong/Notion/actions/runs/48007821622), job 147278189791. Both original logs read, success. Recovery 48007824602 skipped, job log unavailable (404).
## New evidence, not another fitted candidate
8 original KR daily targets for Dec 8 09:00–15:30 KST, issued Dec 7 16:49:49 KST and first publicly verified Dec 7 16:50:53.713792 KST; evaluated Dec 8 16:04:57.950589 KST. Human receipt false/unverified. Original frozen records and outcomes: [ledger](https://github.com/Ohoredingdong/Notion/blob/dfb795ed28683bf6a066c221719f68d36b4a210b/stock-forecast-ledger.jsonl), [outcomes](https://github.com/Ohoredingdong/Notion/blob/dfb795ed28683bf6a066c221719f68d36b4a210b/stock-forecast-outcomes.jsonl). No new historical probabilities fabricated. Original cutoff bands unchanged; open-to-close returns, not close-to-close.
| Symbol | Open | Close | Return % | Frozen band % | Actual | Active | Frequency | Adaptive | Movement then direction | Balanced linear | Balanced nonlinear |
|---|---:|---:|---:|---:|---|---|---|---|---|---|---|
|000660.KS|1190000|1270000|6.722689|1.937368|up|flat|flat|down|flat|down|up|
|005380.KS|263500|270500|2.656546|1.270828|up|flat|flat|flat|flat|flat|up|
|005930.KS|180500|187000|3.601108|1.556686|up|flat|flat|flat|flat|flat|flat|
|035420.KS|160200|162900|1.685393|1.077031|up|up|flat|down|flat|up|up|
|207940.KS|1333000|1364000|2.325581|0.806469|up|up|down|up|flat|up|down|
|403870.KQ|39900|41600|4.260652|2.267246|up|up|down|up|flat|flat|up|
|^KQ11|695.8400268554688|729.530029296875|4.841630|1.314494|up|up|flat|up|flat|up|down|
|^KS11|5113.64013671875|5328.41015625|4.199944|1.269925|up|flat|flat|flat|flat|flat|flat|

Rows of confusion matrix (actual down,flat,up; columns down,flat,up) for each method: first two rows all zero, last row as follows. Brier and log losses are sums divided by 8, with no artificial baseline. Each method has 8/8 paired predictions and no abstention within this cohort.
| Method | Up row | Correct | Up recall | Up precision | Down precision | Brier | Log loss |
|---|---|---|---|---|---|---|---|
|Active|0,4,4|4/8|4/8|4/4|null|0.677516655|1.104288710|
|Frequency|2,6,0|0/8|0/8|null|0/2|0.754965428|1.235689947|
|Adaptive|2,3,3|3/8|3/8|3/3|0/2|0.726218632|1.187623693|
|Movement then direction|0,8,0|0/8|0/8|null|null|0.743722678|1.204734299|
|Balanced linear|1,4,3|3/8|3/8|3/3|0/1|0.651904757|1.078785106|
|Balanced nonlinear|2,2,4|4/8|4/8|4/4|0/2|0.642982732|1.064216179|
Down and flat recall absent (zero actual examples); balanced accuracy across all three classes unavailable. Up precision 100% on this one all-up block is not evidence of general precision. All six methods missed Samsung Electronics and KOSPI, and cascade called flat on every target. Nonlinear recovered two active misses but lost two active hits; two false down calls, no net gain. Reproduced concentration of errors in missed up movements; no demonstrated causal software defect, no model selection. One correlated market session, not eight independent days.
## Cumulative evidence (stored price arithmetic, not external authenticity)
Separate JS recalculation on 1051 learning-event-identified scored rows from frozen ledger/outcomes/deliveries: price return, fixed band, probability sum, argmax, Brier, observation<=receipt<=issue<=first-public<start and end<=evaluation all checked, zero discrepancies. Unique learning prediction IDs 1051/1051. Eligibility set taken from learning event IDs; independent workflow separately checked eligibility/exclusions. Cumulative 423/1051 correct (40.2474%), 628 wrong. Version 1.0 69/208, 1.1 354/843. Confusion matrices version 1.0 [[13,44,24],[9,45,14],[7,41,11]], version 1.1 [[31,186,41],[46,296,39],[16,161,27]]. Aggregate down 44/339 recall, 44/122 precision, 295 missed,78 false; up 38/259 recall,38/156 precision,221 missed,118 false; flat 341/449 recall,341/773 precision,108 missed,432 false. Brier sum 689.7058899958154 /1051. Independent audit: 1226 ledger rows, 1168 outcome rows, 21 later reissue,22 overlap excluded,36 missing,76 not timely public,20 pending, 0/40 groups meet minimum. Coverage independent log: 2695/6744 prediction attempts,4049 no calls,1191 distinct referenced forecasts. New run: 40 collections, 20 provided (8 new,12 references),20 no-call insufficient_regular_session_time,8 learning updates,0 promotions. Six append-only evidence files checked line-by-line old prefix unchanged (ledger, outcomes, deliveries, learning events, attempts, autopilot events).
## Partial independent market-source corroboration, no raw exchange certification
2026-12-08 16:12 Yonhap reports KOSPI open 5113.64 and close 5328.41, matching stored endpoints at quoted precision, KOSDAQ close 729.53. https://www.yna.co.kr/view/AKR20261208136551008
16:02 MoneyToday reports matching regular-session closes for Samsung Electronics 187000, SK Hynix 1270000, Hyundai Motor 270500, Samsung Biologics 1364000, and both indices. https://www.mt.co.kr/stock/2026/12/08/2026120815252393399
AlphaSquare time-stamped 12:50:25 regular-session SK Hynix quote lists open 1190000; 14:07:59 regular-session Samsung quote lists open 180500. https://alphasquare.co.kr/home/stock-information?code=000660 ; https://alphasquare.co.kr/home/stock-summary%3Fcode%3D001820
Yonhap 15:58 separately confirms both closes, but Samsung open narrative 185000 conflicts with explicit open field 180500 and its own stated -2.7%; SK Hynix 1185000 is a post-open trade, not necessarily the open. https://www.yna.co.kr/view/AKR20261208046251008
HPSP Investing.com shows open 39900 and explicitly intraday 12:30:30 delayed quote 40950; not a closing-price contradiction. Another snapshot reports 41100 without reliable close timestamp; do not relabel as final. https://kr.investing.com/equities/hpsp-historical-data ; https://pflow.keywordegg.com/domestic/403870
Some date-labelled third-party rows conflict with the later session report; session/source/time not established, do not replace official or original prices. Raw exchange bars, all eight endpoints independently verified, executable quotes and actual human delivery remain unverified. Cross-source report is corroboration only. Same market-day events not independent.
## Decision and experiment budget
PR146 source binding/protection and PR147 prior hypothesis/results inspected; no reuse of already consumed 2520 diagnostic rows or previously evaluated 20-shadow cohort. No new model hypothesis trial (0 this execution, prior recent-daily experiment 1), no tuning, no research pipeline code change or production change. No new independently unused confirmation block with both classes. New frozen 8 forecasts target Dec 9; not scored early. Existing criteria, historical failures and all originals preserved. Previously missing scheduled run issue not assigned a root cause; actual research resumed 16:03 KST. Paper audit and actual receipt/quote/cost/untouched confirmation remain not proven. No orders, no approvals modified. timing_utility=not_proven.
