# Rejected 49230077590: evidence retention and matured KR research diagnostic — 2026-12-14 KST

Pinned main 419f8615d31f018dab0a0cddde2ce7bba1cb9d35. Reviewed acceptance, direction-specialists, bounded-autopilot, PR146 merged, PR147 still open/unmerged, preregistration/results, prior branch record 9ea356b6426f1c7cdc5a7b4971cf22bc89df522f. Two commits since prior main 5f38f62ee8733577d0a6a3a89ee1a53a495c2028 change only news-link-data.json and stock-radar-health.json. No core forecast/model change. The 2,520 historical targets and original November shadow cohort are already consumed. No new model hypothesis/trial, no reused historical tuning.

## New rejected run and independent verification

- Actions 49230077590 / job 151451699752: actual collection 40 groups, 20 frozen daily predictions, 20 intraday no-calls, 20 staged learning updates; regression and desktop/mobile checks passed. Atomic publication failed at 06:51:19Z on Invalid stored daily price series. Public verification/delivery skipped. Independent audit 49230367299 skipped; recovery 49230367277 / job 151452628531 returned retry=false, needs_diagnosis_not_blind_rerun. This is not recovery or prediction performance success.
- Downloaded actual ZIP artifact 16725170984 (6,954,776 bytes, registry expiry 2026-12-21T06:51:19Z), SHA256 2965ca1d68eeca06659d20dc574cd8ec1fb75fa6ceb212f70e9c8c231d29b7ea, verified SHA and ZIP CRC. Previous rejected ZIP 16606265957 also downloaded, SHA256 06cd6b9514ff382c77746935cf8633ab243b453ede157e9ec9880d15cf363a38, CRC passed.
- Exact original-prefix Git blob hashes from new ZIP match pinned main: ledger 1226 rows 772997e626f93f3b61f9d175dafb896cfe714e47; outcomes 1168 rows 6639521d9a2adf27f4dfbebc3c417b4fde5460fa; learning-events 1051 rows ba61549030d51bf11cff0acf496f02b7c98c38d6; attempts 6744 rows 31e67864d78bd20af82a5f9b307d3a69e2602cc1; deliveries 171 rows b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e; autopilot-events original 182 rows a41c956e28f9c6af8ede6f57c3374e0e793ea91e. All original bytes preserved.
- Prior vs current rejected ZIP: ledger 20 replaced *staged* IDs (no shared row changes); identical 1188 outcome IDs, 20 rows differ only evaluated_at/source_checked_at; identical 1071 learning IDs, 20 differ only learned_at/available_at; attempts 40 staged IDs replaced; deliveries identical; shared scripts byte-identical. The repeated Dec 8 US/Dec 9 KR observed labels and learning keys are **not new outcomes or new accepted learning**.
- Independently ran the archived audit script against the actual new ZIP at 2026-12-14T07:48:30Z. Status ledger_arithmetic_consistent, zero errors; all 1188 stored outcome rows verified arithmetically, 1246 predictions, 1225 unique events, 1203 nonoverlapping, 21 duplicate issuances, 22 overlaps excluded, 36 missing, 76 untimely-public, 20 pending. Stage 434/1071 correct (40.5229%), 637 wrong; up actual/calls/hits/misses/false 270/159/40/230/119 (recall 14.81%, precision 25.16%); down 340/128/44/296/84 (recall 12.94%, precision 34.38%); flat 461/784/350/111/434. Brier .6545417668, log loss 1.0881672201, balanced accuracy .3455930006. Stage coverage 2715/6784 (40.02%), no-calls 4069. Previously rejected cohort 11/20 correct; no new performance credit. In the repeated 20 labels, incumbent matrix (actual rows, call columns down/flat/up) [[0,1,0],[2,9,1],[4,1,2]]; baseline [[0,0,1],[1,9,2],[1,4,2]]; online [[0,1,0],[1,6,5],[2,1,4]]; movement_then_direction [[0,1,0],[0,12,0],[0,7,0]]; balanced_linear same matrix as incumbent; balanced_nonlinear [[0,0,1],[4,5,3],[1,2,4]]. Cascade 12/20 is all-flat, not directional progress.
- Main official score stays 423/1051 (40.2474%), 628 wrong; up precision 24.36%, recall 14.45%; down precision 36.07%, recall 12.98%; coverage 2695/6744 (39.96%); no promotion. Stage results not merged. Prior minimum-sample audit 0/40 groups. Raw exchange data, executable quotes and human delivery unverified.
- Pinned chart blob 2f0f9ccf473e6377b6a13c9757cd32dc8e984327 still contains 471800.KQ, unavailable, zero bars, ValueError. Audit code blob 4377fd62dd9c1ef61a8b62aa6ce8e9b68ffabf01 still rejects invalid stored series; publisher re-audits merged current main. Chart generated 2026-12-13T18:38:54Z; not fresh Dec 14 daily close. Existing request-window and alternate-provider attempts already failed; no new authorized exact-session raw OHLC response/exception detail to justify another repair. Do not change validation or invent bars. ZIP's bundled old audit pass is not the failed publication audit. No repeated source hypothesis.

## New frozen research-only cohort: actual preservation repair

Exact selected fields from the new ZIP saved as [rejected-49230077590-frozen-research-only.tsv](https://github.com/Ohoredingdong/Notion/blob/136b8b6d0a89f34071c2e4ac361c53a14f72a7e4/docs/experiments/rejected-49230077590-frozen-research-only.tsv). Read back actual Git blob 8f6ad4df5c945ad2ad254cffd13d93bf864f1263 matched the independently computed local Git hash; content identical. TSV SHA256 a797290af8a9d97a0746494834d6abc9928c63b0950f9e6846e45f981b423968. Original last 20 JSONL rows SHA256 880738ff3a370754c1c30d1d2a05a4ee52523a29904e7c5a56c0375178d1e690. All 20 IDs, timestamps, original bands, directions and 120 probability vectors (six methods per target; incumbent equals issued, verified against ZIP). All probabilities normalized; observations <= receipts <= issues < targets. No new candidate. KR 8 target 2026-12-15T00:00:00Z–06:30:00Z, US 12 target 2026-12-14T14:30:00Z–21:00:00Z; all still future at preservation. Regular-session open-to-close fixed. The 12 US targets overlap the earlier Dec 12 frozen cohort exactly: compare as repeated forecasts of the same events, never 24 independent outcomes. No public/human delivery, no backdated issuance, no official ledger append. This is a selected-field retention intervention, NOT full permanent ZIP archive. Original ZIP still available until registry expiration.

## New provisional Dec 14 KR outcomes (earlier frozen cohort 48949142410)

The eight KR targets from the Dec 12 freeze ended at 15:30 KST. Previously two indices provisionally checked; six new secondary-source closing observations now available. Etoday pages explicitly show 장종료 2026.12.14, with open and final price:
https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=000660
https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=005380
https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=005930
https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=035420
https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=207940
https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=403870
Samsung close/open corroborated by https://stock.mk.co.kr/price/home (15:31 snapshot). SK Hynix final close corroborated by https://stock.mk.co.kr/news/view/1216841 (16:09), open also seen in earlier data but other data sites have inconsistent intraday/close values, not used as final. HPSP third-party closing page agrees on close but has inconsistent previous-day reference, so do not treat it as raw corroboration. Indices unchanged from prior note https://www.yna.co.kr/view/AKR20261214127900008. Other four stock open/close pairs are single secondary source only; ALL eight are provisional, not exchange-authenticated. Never use as execution or training labels. No NXT or previous-close substitution.

| Symbol | Open | Close | Open-to-close % | Original band % | Actual | Issued |
|---|---:|---:|---:|---:|---|---|
| 000660.KS |1202000|1191000|-0.915141431|1.9616342954442472|flat|flat|
| 005380.KS |274000|271000|-1.094890511|1.2740542165041695|flat|down|
| 005930.KS |179700|175500|-2.337228715|1.5585507441804525|down|flat|
| 035420.KS |159300|159600|0.188323917|0.8951800639528926|flat|flat|
| 207940.KS |1446000|1520000|5.117565698|0.8631741574741715|up|down|
| 403870.KQ |40000|40950|2.375|2.161217403412859|up|flat|
| ^KQ11 |722.30|734.17|1.643361484|1.261016506513735|up|flat|
| ^KS11 |5163.16|5131.24|-0.618226048|1.2959183799213527|flat|flat|

Python independently scored original ZIP rows; JS scored the previously saved exact TSV blob eccbbc212b45ff3a40d179b8d2d527561942f97f with difference/ratio calculation and all 56 probability vectors. Both matched matrices and loss values. The same 2 prior index results are included once in the complete KR provisional cohort, not 10 outcomes.

| Frozen method | Correct/8 | Confusion matrix (down,flat,up) | Brier | Log loss |
|---|---:|---|---:|---:|
| issued/incumbent |3|[[0,1,0],[1,3,0],[1,2,0]]|.744321278|1.208693767|
| baseline |4|[[0,1,0],[0,4,0],[2,1,0]]|.640544683|1.058075702|
| online |2|[[0,1,0],[2,2,0],[1,2,0]]|.784596728|1.294626936|
| movement_then_direction |4|[[0,1,0],[0,4,0],[0,3,0]]|.683225160|1.124832731|
| balanced_linear |3|[[0,1,0],[1,3,0],[1,2,0]]|.729074359|1.188435849|
| balanced_nonlinear |5|[[0,1,0],[0,4,0],[1,1,1]]|.664850717|1.097419698|

Actual down/flat/up counts 1/4/3. Incumbent down calls2/hits0/missed1/false2 precision0 recall0; up calls0/hits0/missed3/false0 precision null recall0; flat calls6/hits3/missed1/false3 precision .5 recall .75. Nonlinear down calls1/hits0/missed1/false1 precision0 recall0; up calls1/hits1/missed2/false0 precision1 recall1/3; flat calls6/hits4/missed0/false2 precision 2/3 recall1. Cascade is all flat. All eight daily predictions offered in research, no abstentions; 12 US targets pending. Nonlinear provisional 5/8 is not a demonstrated two-direction improvement, below minimum sample counts, Brier worse than baseline, and no promotion. No source quality improvement established, no official update, no new model trial, no retraining by assistant, no duplicate accepted learning. No code/policy/strict-green/monitor/schedule change. Timing usefulness remains unproven.
