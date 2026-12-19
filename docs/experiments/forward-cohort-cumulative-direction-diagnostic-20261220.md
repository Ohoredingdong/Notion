# 2026-12-20 cumulative frozen-direction diagnosis (research only)

This is a read-only, post-outcome diagnostic, not a new model trial or untouched validation. No new eligible outcome was added. The user requested prioritizing both missed rises and missed falls rather than increasing flat predictions.

## Source and scope

Pinned operating main ff739fabe511e3692095d72af9a3c5fb2acdbc95. Compare to prior 52fb671a75f1b0bfc482c9db4606894f4573fba2: 17 commits, no core forecast/learning or model/policy changes. Read the three acceptance contracts, PR146 (merged), PR147 (open/unpromoted), prior experiment plan/results, chart-session-volume-boundary branch's Dec19 notes, and PR151's previous cohort analyses. Same old 2,520 historical targets already consumed; one prior new recipe trial (PR147), new model hypotheses this run 0/1, refits 0, operating promotion 0. No new performance validation window selected or reused for tuning.

Original blobs:
- ledger 772997e626f93f3b61f9d175dafb896cfe714e47 (1,226 rows)
- outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa (1,168 rows)
- deliveries b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e (171 rows)
- learning events ba61549030d51bf11cff0acf496f02b7c98d6 and attempts 31e67864d78bd20af82a5f9b307d3a69e2602cc1 (sampled this run; full independent Actions audit cited below)
- learning state 167e4038cf5aebaa40752a9790227c17d28bc4f4, direction f2d9fa43e583f60793036bbd4abef75efb18acb6 and autopilot a446e88a9e17e6a55f5edbc21ddf952ac70c4355 still generated Dec8.

Independent JavaScript joined the complete three original ledger/outcome/delivery streams, checked chronology, normalized probabilities, frozen argmax, stored open/close return, original neutral band, stored actual/correct/Brier and outcome time/target/symbol/mode; selected earliest issuance per symbol/market/mode/venue/absolute target, excluded overlaps within that grouping, required timely public proof and completed observed outcome at the fixed Dec19 14:27:04 UTC cutoff. 1,168/1,168 stored outcomes arithmetic matched; zero errors in this narrower check. 1,226 = 1,051 scored + 21 later reissues + 22 overlaps + 56 missing outcomes + 76 untimely-public. All rows retained. Pooled daily and intraday modes or different securities are correlated and can overlap; pooling is descriptive, not an independent-sample or group acceptance claim. No original proof payload fingerprint or learning replay implementation was rerun here; these are separate checks in the existing full independent audit, not claimed as new.

The Dec19 [independent audit 50498799457](https://github.com/Ohoredingdong/Notion/actions/runs/50498799457) actual log independently agrees on exact totals, directions, 1,051 learning events, 0/40 minimum groups, and 6,744 attempts (2,695 prediction attempts, 4,049 no-call, raw attempt rate 39.96%, not market opportunity coverage). Missing outcomes split 20 awaiting later source and 36 missing despite later snapshot. No verified human receipt, authenticated executable quotes, after-cost forward edge or untouched follow-up.

## Failure decomposition (actual rows, initial frozen calls)

Rows actual down/flat/up; columns predicted down/flat/up. Complete matrix:
```
[[44,230,65],[55,341,53],[23,202,38]]
```
Correct 423/1,051 (40.2474%), wrong 628, balanced accuracy .3445818937, Brier .6562377640, log loss 1.0906554022. Actual down 339 / calls 122 / hits 44 / misses 295 / false calls 78, recall 12.9794%, precision 36.0656%. Actual up 263 / calls 156 / hits 38 / misses 225 / false calls 118, recall 14.4487%, precision 24.3590%. Actual flat 449 / calls 773 / hits 341 / misses 108 / false calls 432. Of 520 missed material direction moves, 432 were called flat (83.08%) and 88 were called the opposite direction. The flat-prediction prevalence is 773/1,051 versus actual flat 449/1,051. Always-flat retrospective arithmetic comparator 449/1,051=42.72% is not a newly preregistered benchmark.

| Scope | n | Correct | Matrix (down/flat/up) |
|---|---:|---:|---|
| US | 546 | 215 | [[25,90,49],[43,165,43],[17,89,25]] |
| KR | 505 | 208 | [[19,140,16],[12,176,10],[6,113,13]] |
| daily | 474 | 165 | [[30,81,56],[41,102,39],[19,73,33]] |
| intraday | 577 | 258 | [[14,149,9],[14,239,14],[4,129,5]] |
| direction-forecast-1.0 | 208 | 69 | [[13,44,24],[9,45,14],[7,41,11]] |
| direction-forecast-1.1 | 843 | 354 | [[31,186,41],[46,296,39],[16,161,27]] |

Intraday in particular missed 291/310 actual moves, of which 278 were called flat; daily missed 229/292, of which 154 were called flat. The applied model's argmax matched the original frozen probabilities; this reproduces a class-prediction bias, not proof of a software bug, underlying causal feature deficiency or an authorization to change class bands. The difference between version cohorts is not a controlled causal performance gain (different events and dates). Input observation/receipt/issuance order, training/calibration end versus observation and outcome source-check versus evaluation checked with no ordering violation on scored records; this is not authenticated point-in-time source provenance.

## Existing frozen candidate comparisons only (no refit, no candidate selection)

Each row compares exactly the available original frozen probabilities on the same eligible IDs against the applied forecast. Candidate and reference matrices have the same class totals within each row, but cohort sizes differ across rows. Absent original probabilities were not backfilled.

| Method | n | candidate correct / applied correct | candidate matrix | candidate Brier / applied Brier | candidate balanced / applied balanced |
|---|---:|---:|---|---|---|
| training-frequency | 1039 | 424 / 419 | [[33,257,45],[32,364,45],[24,212,27]] | .651111 / .656264 | .342189 / .346667 |
| adaptive | 1039 | 413 / 419 | [[61,226,48],[73,322,46],[37,196,30]] | .668161 / .656264 | .342106 / .346667 |
| balanced_linear | 1033 | 394 / 416 | [[111,125,96],[128,213,97],[76,117,70]] | .666476 / .656510 | .362266 / .346282 |
| balanced_nonlinear | 1033 | 367 / 416 | [[100,120,112],[124,181,133],[80,97,86]] | .663347 / .656510 | .347148 / .346282 |
| movement_then_direction | 1033 | 423 / 416 | [[27,282,23],[30,382,26],[16,233,14]] | .663141 / .656510 | .335568 / .346282 |

Applied matrix on 1039 rows: [[44,227,64],[53,337,51],[23,202,38]], applied on 1033: [[43,225,64],[52,335,51],[23,202,38]]. Balanced linear captures 111/332 falls and 70/263 rises, but precision 111/315 falls and 70/263 rises, 35.24% down precision versus pooled down prevalence 32.14% (+3.10pp), and 26.62% up precision versus pooled up prevalence 25.46% (+1.16pp). Up fails the original prevalence+2pp comparison even on these descriptive pooled rows; down clears that descriptive comparison only, not a per-group gate; Brier and log loss worsen (.666476 and 1.105045 vs .656510 and 1.091137). Its pooled balanced-accuracy gain ~1.60pp is below the original +3pp group threshold even as a descriptive comparison. Balanced nonlinear also increases directional calls but worsens probability loss; cascade increases raw correct count by predicting more flats while reducing up/down capture. No direction/cost/risk acceptance or selection is justified by these consumed observations.

## Publication bottleneck and evidence boundaries

The newer [forecast 50525895367](https://github.com/Ohoredingdong/Notion/actions/runs/50525895367) was a gate-only news run, all research/publication steps skipped. [Audit 50525911219](https://github.com/Ohoredingdong/Notion/actions/runs/50525911219) logged audit_required:false (observed_news_gate_only_noop); recovery 50525911052 skipped. These are not new performance runs. [Original 48949142410](https://github.com/Ohoredingdong/Notion/actions/runs/48949142410) actual log still identifies atomic publication rejection "Invalid stored daily price series" after research and UI checks. Pinned latest chart blob 35767f2a97c82b25896f76163bc484d18e82168d: 107 normal, 1 unavailable (471800.KQ, zero bars, ValueError); KOSPI/KOSDAQ both Dec18. Prior research already tested provider windows and session/volume scope; no new raw upstream response or qualified alternative. Dec18 close 25,000 matches public MK/Hankyung/AlphaSquare but volumes differ 3,811,704 / 3,813,968 / 3,816,291. See https://stock.mk.co.kr/price/foreigner/KR7471800003 , https://markets.hankyung.com/stock/471800/chart , https://alphasquare.co.kr/home/stock-summary?code=471800 . These are displayed prices with differing collection/session scopes, not authenticated session-specific raw prices or a causal explanation of ValueError. No duplicate collection trial or unsafe validator relaxation.

Original Actions 42790476451 artifact list now empty. Prior verified research-only complete shadow transcription remains readable at Git blob d053527f704921b0a7ce5c9ba7487483183f37d1 (20 records), and prior Nov13/Dec4 recorded candidate 2/20, no rise/fall captured; not a new evaluation or original ZIP retrieval. No new shadow score or issuance here. Original 37.5% and historical trial 39.56% retain separate meanings.

## Decision
Prioritize restoring valid new forecast publication without weakening gates; then acquire independently qualified regular-session input and future frozen comparisons, focusing on intraday directional misses, but do not change a model based on this consumed cohort. No unused confirmation data established, no safe new collection fix demonstrated, no new recipe trial, no candidate selection, no duplicate training, no original-data change. Retain prior errors and compare all original candidates including movement_then_direction. The timing acceptance conditions remain unproven. No live orders, account/auth changes, paid contracts, or unrelated monitors/schedules. This is a documentation-only research addendum; no new CI or deployment result claimed.
