# Rejected-bundle KR daily maturity and evidence preservation — 2026-12-11

Pinned main 886e931f4504dc4c202ae30bf68c0b2d5a5564b2; reviewed acceptance, direction specialists, bounded autopilot, PR146 (merged), PR147 (draft), original hypothesis/results and subsequent branch records. No candidate experiment this cycle, no additional use of the 2,520 diagnostic targets. New model hypothesis trials 0; no change to existing research recipe trial count. Original artifact 13750188846 no longer listed; existing preservation remains, not a new cohort.

## New run and duplicate reproduction
[Forecast 48781279007](https://github.com/Ohoredingdong/Notion/actions/runs/48781279007), job 149970070925: research cycle and UI checks passed, atomic publication failed with "forecast_bundle_accuracy_audit_failed: Invalid stored daily price series". Public build skipped; [recovery 48781605684](https://github.com/Ohoredingdong/Notion/actions/runs/48781605684) explicitly refused blind retry (needs_diagnosis_not_blind_rerun). Triggered independent audit 48781605810 skipped. Prior [independent audit 48714204466](https://github.com/Ohoredingdong/Notion/actions/runs/48714204466) verified 1,051 scored, 423 correct, 628 wrong, zero groups meeting minimal gate, no useful timing proof. Main comparison against 7cd08c2aeabe536017d9a5baa3954cc22e5b69be showed no changes to forecast/evidence/learning files. No main write.

Downloaded original ZIPs; Python CRC and SHA256:
- 16339207083: bd17c77932c27475d05e0f69bdfa152bf24274854c586b260bdf612344533e3b
- 16376049580 (run 48496290030): c917db8059bf3059cc92a93c36361c8e02328ae9361cb47b123446667d3ed69d
- 16473890415: cc76242333e31fe5914a901307385f91ac64f6f1ba4609ff03727ad067c5c1aa
- 16484885124: 90f94001592d9572ec6f824d383b76f329a5fec4210b5ac7ef3660298ee7d934
- 16521573392 (run 48781279007): c244533c90aa1293f4f1f1cbadb06471b11085c8d8e709aade7373cda599bfc2
All match artifact metadata for those runs; CRC passed. New staged US daily 12 targets repeat 16473890415; 10 operating probability vectors differ. Do not replace earliest evidence. Comparing last two rejected bundles, all 1188 outcome IDs and 1071 learning prediction IDs identical; 20 outcomes changed only evaluated_at/source_checked_at, 20 learning records changed only available_at/learned_at. Zero newly eligible staged learning events; no duplicate applied to main.

## New provisional maturity: KR regular daily December 11
Eight unique KR records from 16376049580, issued 2026-12-10 ~07:32:54Z; target 2026-12-11 00:00–06:30Z. No duplicate in earlier 16339207083; full set, no cherry-picking. All original observation <= receipt <= issuance < target start. Earliest among inspected archives, not published/user-received evidence. Source prices manually captured from Korean Investing daily historical tables marked closed 15:29:59 on Dec 11; no assumption of official exchange authentication or actual executable fills. Open to close, NOT previous close to close. Results calculated after maturity, no use in candidate fitting. Provisional supplier-based diagnostic only. 2026-12-11 retrieval.

| Symbol | Open | Close | Original band % | Actual | Source |
|---|---:|---:|---:|---|---|
| 000660.KS | 1189000 | 1165000 | 1.8696572027283218 | down | https://kr.investing.com/equities/sk-hynix-inc-historical-data |
| 005380.KS | 268000 | 271500 | 1.2607609856866209 | up | https://kr.investing.com/equities/hyundai-motor-historical-data |
| 005930.KS | 178300 | 175900 | 1.5021795856729783 | flat | https://kr.investing.com/equities/samsung-electronics-co-ltd-historical-data |
| 035420.KS | 160000 | 159000 | 0.9402635782827462 | flat | https://kr.investing.com/equities/nhn-corp-historical-data |
| 207940.KS | 1461000 | 1447000 | 0.8858535081186744 | down | https://kr.investing.com/equities/samsung-biologics-co-ltd-historical-data |
| 403870.KQ | 39000 | 39150 | 2.1276301518970238 | flat | https://kr.investing.com/equities/hpsp-historical-data |
| ^KQ11 | 709.22 | 707.88 | 1.2264754013470875 | flat | https://kr.investing.com/indices/kosdaq-historical-data |
| ^KS11 | 5139.76 | 5064.32 | 1.2294258768295179 | down | https://kr.investing.com/indices/kospi-historical-data |

Cross-check: https://markets.hankyung.com/index-info/marketcap and https://todaystk.kr/market/2026-12-11 agree on several closing prices including SK hynix, Samsung, Hyundai and Samsung Biologics; https://www.biocal.co.kr/market/kospi/ disagrees (SK hynix 1170000 would make flat holding the selected open fixed, so this is classification-sensitive). Different source snapshot/session mix cannot be resolved without exchange data. English Investing HPSP 39000 versus Korean 39150 does not change flat; Korean close corroborated by https://markets.hankyung.com/stock/403870/chart. Do not silently switch prices or claim external exchange verification. All eight remain provisional, no production scoring.

Actual counts down=3, flat=4, up=1. All models provided 8/8 shadow probabilities, zero no-calls within this fixed cohort, not coverage of all opportunities. All missed Hyundai rise; all missed SK hynix and KOSPI downs. Rows actual and columns predicted ordered down,flat,up. Python and independent Node JS reproduced all 48 pairs and Brier/log losses to tolerance 1e-12, calculated only from original frozen vectors; no model code imported.

| Model | Confusion matrix | Correct/8 | Up precision/recall | Down precision/recall | Brier | Log loss |
|---|---|---:|---|---|---:|---:|
| operating | [[1,2,0],[0,4,0],[0,1,0]] | 5 | null / 0 | 1 / 1/3 | .5961076513486607 | 1.0183180507770633 |
| frequency | [[1,2,0],[1,3,0],[0,1,0]] | 4 | null / 0 | 1/2 / 1/3 | .656564182225494 | 1.0818293715264908 |
| adaptive | [[1,1,1],[0,3,1],[0,1,0]] | 4 | 0 / 0 | 1 / 1/3 | .6583372287503786 | 1.091507238882045 |
| movement_then_direction | [[1,2,0],[0,4,0],[0,1,0]] | 5 | null / 0 | 1 / 1/3 | .6257901257011755 | 1.04366877941086 |
| balanced_linear | [[1,2,0],[0,4,0],[0,1,0]] | 5 | null / 0 | 1 / 1/3 | .6002404027994004 | 1.0059254718101165 |
| balanced_nonlinear | [[1,2,0],[0,3,1],[1,0,0]] | 4 | 0 / 0 | 1/2 / 1/3 | .5879427076317811 | .9877663308681168 |

Adaptive false up: SK hynix, HPSP. Nonlinear false up: NAVER; false down: Hyundai. Frequency false down: HPSP. Balanced accuracy operating/cascade/linear 4/9, frequency/adaptive/nonlinear 13/36. Wrong counts 3,4,4,3,3,4. No two-direction improvement; no promotion. Nonlinear smaller probability error does not outweigh accuracy/direction limitations. One actual rise and three actual downs not adequate independent sample.

## Evidence retention
Stored reduced vectors of both cohorts, 16 unique rows, 96 three-class vectors, not full archive; original artifact bytes remain untouched. File fields: symbol|id|observed_until|received_at|issued_at|target.start|target.end|neutral_band_pct|direction|six semicolon-separated probability vectors, each down,flat,up; order operating,frequency,adaptive,movement_then_direction,balanced_linear,balanced_nonlinear.

- rejected-48496290030-kr-daily-frozen-20261211.psv SHA256 632b7f9df8464beaf188c089359c241ffc68037b5b6c949e671a522aa720401f Git blob 8201ebd2886f7c43db88ac143e44167f2bf5b070. First derived copy had a decimal transcription mismatch, corrected immediately from ZIP (commit 2ee90bc6fda0dbea60393d52067b3cde5b3ef96a), exact hash matches; original archive unmodified.
- rejected-48781279007-kr-daily-frozen-20261211.psv SHA256 6184339b35b67befccd950fa92fb2ee4b0e047a5f446f31c39ac500d6af5745c Git blob 0b6dbbb878e5a70ecb62e6bb0f264869af09ea55, readback matches. New 8 KR daily targets for Dec 14 00:00–06:30Z frozen Dec 11 before target; absent from earlier inspected Dec 11 archives. Do not score until matured. US Dec 11 12 targets also pending at evaluation. Prior 16 KR intraday cases lack exact target bars. No invented observations.

Original 423/1051 official score unchanged; provisional 8 cases separate. No new model experiment, no repeated tuning, no learning, no production changes, no data-monitor change. Existing daily-series publication issue persists; root cause not newly established. No official exchange raw bars, executable quote evidence, human receipt, after-cost benefit, independent untouched follow-up or approval. No timing usefulness completion.
