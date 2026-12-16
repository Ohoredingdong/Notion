# Historical source variance and mutable public rows — 2026-12-16 20:48 KST

Pinned main `f78658fd60ec9ee8ac27ec08e1a6059a461efc65`. Comparison to last run's `f52413ee734e5355094bc6491d23a98f19fca9ab`: one commit, only stock-radar-health.json changed. Three timing policies, PR146 (merged) and PR147 (open; no promotion), both recent-daily experiment documents and prior same-symbol research note were read. Original shadow artifact run 42790476451 currently lists no artifacts; no substitute forecasts created. The historical 2520 targets are consumed.

## New external evidence, not a verified exchange price
The previous note at 4af2c983a1e4a48cdd8ecad26f5c292acd859581 already documents Dec16 cross-provider disagreements. This run compared **prior completed dates**, not just today's row, and found 5 different closing prices out of 10 common dated rows (KRW, AlphaSquare minus Hankyung):

| Date (2026) | AlphaSquare | Hankyung | Difference |
|---|---:|---:|---:|
| Dec02 | 12050 | 12170 | -120 |
| Dec04 | 14350 | 14200 | +150 |
| Dec07 | 14180 | 14170 | +10 |
| Dec08 | 17380 | 17290 | +90 |
| Dec09 | 20550 | 20700 | -150 |

Other five common dates (Dec03,10,11,14,15) match. Sources: https://alphasquare.co.kr/home/stock-information?code=471800 and https://markets.hankyung.com/stock/471800/chart . First source explicitly labels its current snapshot as KRX after-hours closing-price session at Dec16 15:59:07; historical row session semantics are not independently established. The same public Investing.com page https://kr.investing.com/equities/al-robot-co.ltd.-historical-data now displays historical Dec16 high 27150 rather than the 27100 transcribed in the prior note; this is a difference between retrieved displays, not proof of an exchange-side correction or its exact time. No original HTML archive from the prior snapshot is available here. Maeil and Hankyung Dec16 reported volume still differs by 402 (3680984 vs 3681386); https://stock.mk.co.kr/price/foreigner/KR7471800003 . No authenticated KRX raw regular-session file or original Yahoo rejected response was obtained.

Independent JavaScript array comparison and Python Decimal/standard-library calculation agree: 5/10 mismatches, max abs difference 150 KRW, high display difference 50 KRW, volume difference 402, public open-to-close 23600 -> 20900 equals -11.4406779661%. These are transcribed public observations, not original forecast outcomes, not a test of model performance. The sample is one symbol and a fixed common displayed date set; no market-wide inference. Evidence supports retaining session identity/point-in-time provenance requirements, not weakening validation or choosing one vendor by majority. No new underlying failure cause established; no repeated source retry or code change justified. No external price substituted.

## Actual pipeline and unchanged evidence
Main health checked 11:44:43 UTC: forecast age 196.66h, health error. Core forecast/learning/source state still Dec8. Read ledger (1226 rows), outcomes (1168), deliveries (171), learning state and events (1051 events), attempts (6744), forecast, autopilot and source state/events. Existing latest known audit 49706652360 job 153116822862 logs: 423/1051 correct, 628 wrong; actual/calls/hits down 339/122/44, up 263/156/38, flat 449/773/341. Attempt coverage 2695/6744, 4049 no_calls. 56 missing at audit cutoff, 76 public-not-timely, 21 later reissue, 22 overlap. 0/40 minimum groups. Stored audit is not exchange-price verification. No new model performance sample; no repeated full ledger arithmetic audit performed this run. Actual core run 49734869724 job 153209422870 log: staged 434/1071 and 40 no_call, atomic publish failed Invalid stored daily price series; no public release. Actual recovery run 49773719494 job 153338746886 log: retry false, needs_diagnosis_not_blind_rerun. Existing 19:48 catalog mismatch unchanged in main, no claim of latest workflow enumeration beyond queried commit/run logs. Human receipt, executable quotes, after-cost edge and untouched follow-up unverified.

New model recipes 0; reused diagnostic window 0; new eligible learning 0; no production write, threshold/policy change, source replacement or orders. Only this new evidence note on existing research branch; no claim of model improvement or timing acceptance. 
