# 2026-12-22 07:48 KST — independent frozen-direction readback

Pinned main 176f022cd705d765a841cd1d32e561f41fe1acc6. Compare de6aa3340390609ad7626bccf8f367248703409d..main: 15 commits, none change core forecast/learning/ledger/chart files. Current source timestamps remain Dec 8; chart 92f52a5e4434df591959bb7791db704a3fb1f8c2 generated Dec21 11:19 UTC, 107 ok/1 unavailable (471800.KQ, bars=[], ValueError). Korea index sessions Dec21; chart US cutoff Dec18, not a Dec21 source. Prior audit ec7325d04cb54cd6766aaa62706d333767a7482a is a stored report, not fresh successful audit. Read three acceptance docs, PR146/147, preregistration and results; 2520 historical trial targets are consumed. November 20 shadow records previously evaluated; no reuse.

## New independent readback of rejected intraday cohort
Source branch commit b7eb39f4e4e3ba64afaa99c10eb6d2920aa77977; source run 50881666631 artifact 17472862117; manifest and actual append files read. 12 intraday predictions, 20 staged outcomes, 40 attempts, 20 staged learning events. These staged outcome/event rows are not newly credited; manifest identifies repeat outcomes. No original append or delivery. All 12 have target 2026-12-21 20:00–20:30 UTC (15:00–15:30 EST), were issued at 19:35:03 UTC with ~24.934 minutes lead, now matured; all pass stored train/calibration/observation/receipt/issuance/target ordering. Nine uncertain, 0/12 delivery verified. Independent JS readback of 72 probability vectors: sums agree within 1e-9; direction counts by argmax below. No actual-direction scores yet.

| Frozen method | Down | Flat | Up | Mean max probability | Mean top-two gap |
|---|---:|---:|---:|---:|---:|
| Incumbent | 1 | 11 | 0 | .42350 | .12014 |
| Adaptive | 2 | 10 | 0 | .43049 | .13158 |
| Frequency baseline | 0 | 12 | 0 | .51954 | .26266 |
| movement_then_direction | 1 | 11 | 0 | .40507 | .08367 |
| balanced_linear | 7 | 3 | 2 | .38363 | .05754 |
| balanced_nonlinear | 0 | 6 | 6 | .41092 | .09807 |

Call dispersion is not accuracy. Linear increases both directional calls but has narrow margins; nonlinear makes no down call on this cohort; cascade also makes no up call. No recipe chosen. Nine uncertainty flags are not dropped forecasts. 

## Stored historical validation decomposition, not new forward evidence
Sum the existing 12 symbol x 129 historical test confusion matrices (1548 rows, correlated across symbols/dates, not unused confirmation). Row/column order down, flat, up. Exact aggregate matrices:
- incumbent [[36,367,64],[33,630,42],[38,300,38]]
- movement_then_direction [[46,378,43],[44,613,48],[30,310,36]]
- balanced_linear [[185,94,188],[225,263,217],[149,88,139]]
- balanced_nonlinear [[162,105,200],[239,265,201],[145,95,136]]

| Method | Accuracy | Down recall | Up recall | Down precision | Up precision | Balanced accuracy | Brier |
|---|---:|---:|---:|---:|---:|---:|---:|
| incumbent | 45.48% | 7.71% | 10.11% | 33.64% | 26.39% | 35.73% | 0.6229 |
| movement_then_direction | 44.90% | 9.85% | 9.57% | 38.33% | 28.35% | 35.46% | 0.6335 |
| balanced_linear | 37.92% | 39.61% | 36.97% | 33.09% | 25.55% | 37.96% | 0.6511 |
| balanced_nonlinear | 36.37% | 34.69% | 36.17% | 29.67% | 25.33% | 36.15% | 0.6576 |

This explains why simply increasing calls is insufficient: both weighted models worsen stored Brier and aggregate up precision relative to incumbent, cascade worsens up recall. Historical aggregation is descriptive only, not a new model experiment, not a promotion gate or statistical test. Do not tune on these rows. Existing operating report 423/1051 unchanged, not recomputed from every original row this run.

## External endpoints and failure
Searched current US daily and exact intraday interval sources; no authenticated matching 15:00–15:30 EST open/close bars obtained. Yahoo AAPL and MSFT history explicitly market-open snapshots, StockAnalysis MSFT also market-open and opening value differs (460.44 vs 460.55); AP confirms Dec21 S&P 7349.16 and Nasdaq 25017.28 but cannot substitute a daily close for intraday 15:30 endpoint. Prior daily maturity note at 680f02df715dd0e77f1fbb90ca68ccc22a46e041 already records the 12 US daily targets and missing verified endpoints. No new accepted daily or intraday result. Sources https://finance.yahoo.com/quote/AAPL/history/ https://finance.yahoo.com/quote/MSFT/history/ https://stockanalysis.com/stocks/msft/history/ https://apnews.com/article/716b4025c51d5d07e58a6dbe9dd2dd18 .
KR public 471800 Dec21 OHLC 25500/25900/23700/25000 agrees Maeil and Investing; AlphaSquare 15:59:29 explicitly after-hours, volume 1379714 vs Maeil 15:33 1376642; earlier Dec9 closes still conflict. Do not import either into missing authenticated history. https://stock.mk.co.kr/price/foreigner/KR7471800003 https://alphasquare.co.kr/home/stock-information?code=471800 https://kr.investing.com/equities/al-robot-co.ltd.-historical-data .
Actual 50881666631 job 157054574686: transaction/UI tests pass, atomic publish fails Invalid stored daily price series, all public verification steps skipped. Independent audit 50856370873 job 156966298368 same failure. Recovery 50806704026 job 156794202178 log reason needs_diagnosis_not_blind_rerun; no retry. Pinned-main schedule lookup returned no runs; generic workflow collection endpoint rejected, not exhaustive latest-run enumeration. Source exception trace still missing; no repeated collector test, no unsafe substitution, no threshold relaxation.

No new model hypotheses, code edits, operating writes, promotion, orders, or new training credit. All 12 intraday results missing verified endpoints, precision/recall unavailable. Korean Dec22 daily target not started at cutoff. Independent recomputation supports only evidence integrity and descriptive diagnostics; no predictive utility proof. Next admissible evidence: original matching regular-session target bars and actual upstream collection response/trace. No user alert under existing acceptance policy.
