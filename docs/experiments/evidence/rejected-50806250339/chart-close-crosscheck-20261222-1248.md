# 2026-12-22 12:48 KST — refreshed chart closes crosscheck (research only)

Pinned main 323e51b621a5f60a5d07fd97edf83151a2b9cd29; comparison against de6aa3340390609ad7626bccf8f367248703409d: 39 commits, no core forecast/learning/ledger edits. Read three acceptance documents, PR146 merged and PR147 open, recent-daily preregistration/results and original archive locator correction. Previously used historical 2520 and shadow 20 remain consumed. No new model hypothesis or tuning.

## New machine evidence
Chart blob changed from 92f52a5e4434df591959bb7791db704a3fb1f8c2 (US cutoff Dec18) to b6491fd79825d1d4e213bb674f96d6951702b279 generated 2026-12-22T03:20:50.054291+00:00 (KR and US cutoffs Dec21). Independent JS structural validation of all 108 series: exactly one failure (471800.KQ, ValueError, zero bars); counts 107 ok, zero stale, one unavailable. KOSPI 5290.33984375 and KOSDAQ 759.1900024414062 remain Dec21. Core forecast/learning/source-state still Dec8; unchanged original ledger blob 772997e626f93f3b61f9d175dafb896cfe714e47. Chart update is not core publication recovery.

Compare the newly available chart Dec21 closing fields with the existing 11:48 diagnostic (blob 7fcdb1712bf969fb2d9da97322ec29478af88d02), same frozen targets/bands, no new scoring/learning. Chart stores close/volume, not opening price or precise intraday endpoints. All 11 represented symbols' closes match prior display to two decimals; original mixed-source diagnostic direction is unchanged when holding the prior unverified open fixed. META absent from chart catalogue both before and after update; not a newly failed series or a reason to exclude it from the original 12-target cohort. Do not convert this check into a new accuracy sample or exchange verification.

| Symbol | New stored close | Prior displayed close | Return with unverified prior open (%) | Prior / recomputed diagnostic label |
|---|---:|---:|---:|---|
| AAPL | 342.010009765625 | 342.01 | 1.725115 | up / up |
| AMZN | 269.6199951171875 | 269.62 | 0.581957 | flat / flat |
| DOCS | 30.239999771118164 | 30.24 | 1.681237 | up / up |
| EXLS | 44.400001525878906 | 44.4 | -1.791636 | down / down |
| FN | 375 | 375 | -3.225806 | down / down |
| META | not in chart | 722.49 | unavailable | flat / missing |
| MSFT | 458.760009765625 | 458.76 | -0.364866 | flat / flat |
| NVDA | 141.44000244140625 | 141.44 | -2.461897 | flat / flat |
| ON | 71.06999969482422 | 71.07 | -0.545760 | flat / flat |
| TSLA | 391.5400085449219 | 391.54 | -2.485553 | down / down |
| ^GSPC | 7349.16015625 | 7349.16 | 0.053234 | flat / flat |
| ^IXIC | 25017.283203125 | 25017.28 | -0.206696 | flat / flat |

Fresh public crosscheck: FN Dec21 Investing daily row open 387.50 close 375.00 https://www.investing.com/equities/fabrinet-historical-data ; latest chart close 375 now supports prior ambiguous 15:59 display, but feed lineage/regular endpoint not independently authenticated, volume 531.98K versus stored 609900. META Yahoo explicit 16:00:01 EST close 722.49 and open 725.08 https://finance.yahoo.com/quote/META/history/ ; Investing agrees on open and close but high differs (735.68 vs 735.88) https://kr.investing.com/equities/facebook-inc-historical-data . AP Dec21 US close confirms both index closes https://apnews.com/article/716b4025c51d5d07e58a6dbe9dd2dd18 . 471800 Dec21 O/H/L/C 25500/25900/23700/25000 confirmed again by MK and eToday, regular close snapshot volume 1376642 vs AlphaSquare after-hours 1379714. https://stock12.mk.co.kr/price/foreigner/KR7471800003 https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=471800 https://alphasquare.co.kr/home/stock-information?code=471800 . No authenticated exchange OHLC series, raw exception response, or authorized fallback. Prior collection experiments not repeated.

## Actual execution and decision
Read actual job steps and relevant logs: 50905018072 job 157134866543 atomic publish failed Invalid stored daily price series; 50922964894 job 157196009557 accuracy audit failed same guard; 50806704026 job 156794202178 recovery refused blind retry. Independent evidence audit 50947177310 job 157277413697 actually recomputed 423/1051, zero of 40 groups meet minimum gate; 1226 ledger rows, 1168 outcomes, 21 reissues, 22 overlaps, 56 missing, 76 untimely public. No new scored rows accepted; earlier evidence remains unchanged. 12 matured US intraday targets still lack exact authorized bars; KR Dec22 regular daily targets not mature before 15:30 KST. No user receipt, executable quotes, cost-after-execution edge, or untouched confirmation. Zero new model trials, zero code changes, zero credited learning, zero promotion. Existing safety/approval/schedules unchanged. This additive research note documents the new close-only evidence; no code modification justified by it. Timing usefulness not proven.
