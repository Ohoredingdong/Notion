# Paired frozen candidate diagnostic — 2026-12-09

Pinned main e199b21fa985992929f0cf2968871012a99f2d15. Read the three acceptance policies, PR146/147 metadata and patch inventory, both November experiment documents, preservation and prior KR rejected-run results. November 2520 historical targets and 20 already-assessed shadows are consumed. No new model hypothesis or fitting (0 trials); no new target count. This is the missing candidate comparison on the SAME eight matured KR intraday targets, not a new confirmation cohort.

## Exact inputs and independent calculation

Downloaded original forecast artifact 16248720449 (6677980 bytes; SHA256 8e28cef8c55ef9de51915208f448e42dd17e80d70c23f5eea640d3b334a6d3ae) and outcome artifact 16256722381 (2812 bytes; SHA256 7eefad3601b7d98b853e98f031293edab39c3cdce97ef859e49b53273e24bae5). Both digests match prior registry values; both ZIP CRC checks passed. Source runs 48227222255 and 48247177372. Verified first 1226 ledger lines by Git blob SHA1 772997e626f93f3b61f9d175dafb896cfe714e47 against main; selected precisely all 8 KR intraday IDs from the last 20 staged calls. All ID/target/issuance/band/incumbent-probability matches, issuance chronology, outcome receipt after target end and six exact contiguous 5-minute bars per target passed. Decimal open-to-close return classification matched saved observations. No future probabilities synthesized: used original ledger probabilities, frozen_baseline_probabilities, online_learning.challenger_probabilities and directional_specialists.candidates probabilities. All distributions normalized. Independent Node calculation from the two extracted JSON inputs matched all 48 method-target classifications/confusion counts and Brier/log loss to maximum 2.22e-16. No source recollection or model fitting.

## Paired results (same 8 targets, 4 actual up / 4 flat / 0 down)

Matrix order actual rows/predicted columns down, flat, up. U/D/F show hits/calls/actual, retaining all misses and false calls (actual minus hits; calls minus hits). All methods had 8/8 frozen probability distributions, zero missing comparisons; entire staged run coverage 20 calls/40 attempts (50%), 20 no-call, zero proven timely public deliveries or human receipts.

| Method | Correct | U hits/calls/actual | D hits/calls/actual | F hits/calls/actual | Brier | Log loss | Matrix |
|---|---:|---|---|---|---:|---:|---|
| incumbent | 3/8 | 0/0/4 | 0/3/0 | 3/5/4 | .6239956524 | 1.0391590266 | [[0,0,0],[1,3,0],[2,2,0]] |
| frozen frequency | 4/8 | 0/0/4 | 0/0/0 | 4/8/4 | .6215671188 | 1.0465999692 | [[0,0,0],[0,4,0],[0,4,0]] |
| adaptive | 3/8 | 0/0/4 | 0/2/0 | 3/6/4 | .6358785389 | 1.0562230804 | [[0,0,0],[1,3,0],[1,3,0]] |
| movement_then_direction | 3/8 | 0/1/4 | 0/1/0 | 3/6/4 | .6547410142 | 1.0806715467 | [[0,0,0],[0,3,1],[1,3,0]] |
| balanced_linear | 1/8 | 1/3/4 | 0/4/0 | 0/1/4 | .7006683624 | 1.1480954741 | [[0,0,0],[2,0,2],[2,1,1]] |
| balanced_nonlinear | 1/8 | 1/3/4 | 0/5/0 | 0/0/4 | .7437213757 | 1.2260223764 | [[0,0,0],[2,0,2],[3,0,1]] |

Up recall 0/4 for incumbent/frequency/adaptive/cascade, 1/4 for both balanced candidates; up precision null for first three, 0/1 cascade, 1/3 both balanced. Down recall null for every method (no actual falls); down precision 0 for all with down calls, null for frequency. Three-class balanced accuracy is undefined; observed-class descriptive average recalls are .375/.5/.375/.375/.125/.125 respectively, not a substitute gate. Both balanced variants caught one rise but lost three incumbent correct flats; cascade lost 207940.KS and gained 005930.KS. All shadow candidates had worse probability errors than incumbent on this tiny correlated cohort. No paired directional superiority or generalizable causal conclusion.

| Symbol | Actual | Incumbent | Frequency | Adaptive | Cascade | Linear | Nonlinear |
|---|---|---|---|---|---|---|---|
| 000660.KS | up | down | flat | flat | flat | down | up |
| 005380.KS | flat | flat | flat | flat | flat | down | up |
| 005930.KS | flat | down | flat | down | flat | up | up |
| 035420.KS | flat | flat | flat | flat | flat | down | down |
| 207940.KS | flat | flat | flat | flat | up | up | down |
| 403870.KQ | up | down | flat | down | down | down | down |
| ^KQ11 | up | flat | flat | flat | flat | up | down |
| ^KS11 | up | flat | flat | flat | flat | flat | down |

## Operational status and decision

Actual forecast run 48227222255 failed publication (Invalid stored daily price series); bounded recovery 48227557581 explicitly retry=false, needs_diagnosis_not_blind_rerun. Latest independent audit 48248386422 succeeded on previously published data, not new publication: 423/1051 (40.2474%), 628 wrong; up 38/156 calls, 38/263 actual; down 44/122 calls, 44/339 actual; 0/40 groups meet sample gate. Row census 1226: 1051 scored, 21 reissues, 22 overlaps, 56 missing (20 awaiting later source, 36 missing despite later snapshot), 76 not timely public. Same previously reported unpublished mixed-quality extension 431/1071; no added targets or duplicate learning this run.

No new causal software defect demonstrated, no fresh untouched confirmation, no new candidate, no model or collection-code change. No changes to main, policies, strict-green, monitor, orders, credentials or schedules. Preserve this as an additional paired diagnostic only. Official exchange prices, human receipt, executable quotes, after-cost comparison and untouched follow-up remain unverified. timing_utility=not_proven.
