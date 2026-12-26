# Exact matured KR daily shadow results — 2026-12-24
Preregistered at 45167276714920856ad0fb97cbad6061b6bf352a; read-only workflow c9c688af6ab8593a317e36c5b10d98f1b9b4fce6. Main pinned 3bc7d9e061829fbe44d3ec29ce0f50f46024f290. PR146/147, contracts, previous recipe/results and latest exact-intraday preservation read. No new model hypothesis or refit; cumulative PR147 one recipe; historical 2520 and original November 20 already used. No promotion, no new online learning credit.

[Actual read-only run 51530542378](https://github.com/Ohoredingdong/Notion/actions/runs/51530542378), job 159255564914: all collection, exact-window independent arithmetic, artifact upload steps passed. [Artifact 17745193968](https://github.com/Ohoredingdong/Notion/actions/runs/51530542378/artifacts/17745193968), 33079 bytes, SHA256 91b0817c676cfe1037f6b63438074512091b084db88909c663277fbf2988685d. Downloaded and verified digest/CRC, independently matched all eight full frozen records to original ZIP 17641290937 (SHA256 59800dcb7dae22deeb9ac9cf4be8a9110be46696803a97a8dba4ad7bdbf04f12), then independently recomputed chronology, exact OHLC endpoints, fixed bands, 48 original vectors, six matrices and all Brier/logloss sums. Zero discrepancies in same-provider arithmetic. No substitute later issuance. All eight had exact completed regular daily bar (target Dec24 00:00–06:30 UTC, received 06:53:13.508985–06:53:15.041819 UTC); no missing bars. Same unofficial provider, not independent exchange proof or human receipt. No exhaustive across-all-rejected-archives dedup; these are the eight distinct daily target keys from Dec23 original archive and not pooled with overlapping intraday horizons.

|symbol|open|close|fixed band %|actual|active|
|---|---:|---:|---:|---|---|
|000660.KS|1201000|1178000|1.519938490436283|down|down|
|005380.KS|316500|326500|1.3918970653027345|up|flat|
|005930.KS|184100|183700|1.140144061222843|flat|flat|
|035420.KS|158100|158500|0.752243923328044|flat|flat|
|207940.KS|1441000|1426000|0.9119163835798608|down|flat|
|403870.KQ|42950|42000|1.3854707090956346|down|down|
|^KQ11|746.5599975585938|737.22998046875|1.0444217020488233|down|flat|
|^KS11|5293.31982421875|5246.43017578125|1.082850050487465|flat|flat|

Same-provider research-only: actual down/flat/up 4/3/1; original active 5/8, down 2/4 recall, 2/2 precision, up 0/1 recall, 0 calls (precision null), 3 directional misses all flat. Original stage coverage 8/40 calls, 32 no_calls, 7/8 uncertainty; no public/human delivery. Matrices actual/predicted down,flat,up; all frozen methods:
|method|matrix|correct|down recall/precision|up recall/precision|balanced acc|Brier|logloss|
|---|---|---:|---|---|---:|---:|---:|
|active|[[2,2,0],[0,3,0],[0,1,0]]|5|.5/1|0/null|.5|.6401766047533596|1.0567335072995647|
|frequency|[[2,2,0],[0,3,0],[0,1,0]]|5|.5/1|0/null|.5|.6208148164231895|1.030678079293658|
|adaptive|[[1,2,1],[0,3,0],[1,0,0]]|4|.25/.5|0/0|.4166666666666667|.6357270795915299|1.0487060068688996|
|movement_then_direction|[[0,4,0],[0,3,0],[0,1,0]]|3|0/null|0/null|.3333333333333333|.6792148872059618|1.1172216209246408|
|balanced_linear|[[0,3,1],[0,3,0],[0,1,0]]|3|0/null|0/0|.3333333333333333|.665639856209506|1.09305544270694|
|balanced_nonlinear|[[1,2,1],[1,2,0],[0,1,0]]|3|.25/.5|0/0|.3055555555555555|.6343655446775212|1.0499337592445181|

No challenger improves both directions; frequency equals active hard calls and beats probability losses. All six missed the sole upward actual. The group gates, untouched confirmation, after-cost/quote/receipt conditions remain unmet. No inference about model improvement from eight correlated same-day observations.

External cross-check (not used to alter frozen labels): 12/24 KOSPI open 5293.32/close 5246.43 and KOSDAQ open 746.56/close 737.23 independently match rounded provider values (https://www.yna.co.kr/view/AKR20261224123200008 and https://www.mt.co.kr/stock/2026/12/24/2026122409023010146). Public stock snapshots conflict: https://lunchbrief.co.kr/market/kospi/ claims closes 1179000,183450,1430000,326500,159300 for SK hynix, Samsung Electronics, Samsung Biologics, Hyundai, NAVER; only Hyundai matches provider; holding provider opens fixed, substituting that unverified close would flip Biologics down→flat and NAVER flat→up, so score is source-sensitive, not external validation. HPSP Investing 42000 at 03:05:50 (not verified session close), Edaily shows 41850 (https://kr.investing.com/equities/hpsp-historical-data ; https://market.edaily.co.kr/stock/403870/). No exchange-authenticated six-company closes or raw quotes, so external stock verification remains unconfirmed.

New rejected run 51521249923 model/UI succeeded but atomic publish failed Invalid stored daily price series; dependent independent audit 51521641971 skipped; recovery 51521641848 explicitly retry=false needs_diagnosis_not_blind_rerun; accuracy audit 51522729388 failed same guard. Retrieved artifact 17742066046, 6580988 bytes, SHA256 ce8f4d3d65632089f40289cc5b05147e592f1cc671faa298f17efbdffb3f1e81 CRC clean. Verified exact pinned original Git blob prefixes for ledger/outcomes/learning/deliveries/attempts; independently recalculated 1071 distinct learning-linked labels, argmax/Brier/returns with no discrepancies; stage 434/1071, matrix [[44,231,65],[57,350,54],[27,203,40]], Brier .6545417667962562, not published. All 1188 outcome rows match earlier archive 17734761928 except evaluation/receipt recheck time on 20 already-known rows. All ten new US records are reissues of same earlier windows in 17734761928 and 17719981185; versus immediate predecessor max active vector delta 2.457878688910675e-7, max band delta 7.185773243101323e-8, no direction changes; versus earliest compared all bands differ, EXLS flat→up and TSLA down→flat. No new unique future target or repeated learning credit. US target Dec24 14:30–18:00 UTC still future; no early scoring. Stage 10/40, 30 no_calls.

Latest actual independent audit 51501497409 job 159160918196 confirmed published 423/1051, 0/40 group gates, 21 reissues, 22 overlaps, 56 missing, 76 untimely, 2695/6744 calls. Current main core Dec8. Chart blob 2b9043a49805f68edb76005831fed241c9301a93 remains 107/108, 471800 unavailable ValueError; current external prices intraday snapshots or inconsistent, no new upstream trace, no guard relaxation or re-run of previous source-window diagnosis. No main, thresholds, orders, accounts, secrets or other schedules changed. No usefulness alert.
