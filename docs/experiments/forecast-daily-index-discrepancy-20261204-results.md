# 2026-12-04 16:41 KST — new prospective evidence and stopped diagnostic

Pinned main ea19bd16ec1d5287d940ab5768c9d6695ef05821; immediately prior model-run source 56ffac04601fe3d4ce2b32ad1a83e82eeaa0a7fd.
Actual forecast Actions https://github.com/Ohoredingdong/Notion/actions/runs/47289217059, job 144893261550: success; 40 groups collected, 9 new frozen predictions, 8 newly eligible outcome updates, 0 promotions/rollbacks. Public verification 07:29:37.861053Z, seven new timely paper publication checks at 07:30:16Z, zero human receipts. Independent audit https://github.com/Ohoredingdong/Notion/actions/runs/47289751727 job 144895025554 success; recovery https://github.com/Ohoredingdong/Notion/actions/runs/47289751553 skipped, not a repair. Current source cooldowns empty.

Independent JavaScript rejoin of exact pinned ledger/outcomes/deliveries/learning events/attempts: original five JSONL byte strings preserved as exact prefixes. Counts old→new: ledger 1149→1158, outcomes 1092→1100, learning 975→983, deliveries 159→160, attempts 6264→6304. Checked stored price arithmetic and frozen band, outcome labels, probability sums, issuance chronology, matching IDs and learning/public timing; zero discrepancies in those internal checks. Separate existing Python audit confirms 983 scored, 385 correct, 598 incorrect; 21 reissue, 22 overlap, 36 missing matured outcome, 76 untimely public, 20 pending. Groups qualified 0/40. Source authentication remains absent.

The eight new matched targets are 2 KR indices on **Dec 3** and 6 KR stocks on **Dec 4**. Actual classes down=5, flat=1, up=2. Applied incumbent got 1/8, seven misses. No new candidate trial; all comparisons use probabilities frozen on the same original eight events.

| Method | Correct/8 | Up hits/calls/actual | Down hits/calls/actual | Flat hits/calls/actual | Brier | Log loss | Balanced accuracy |
|---|---:|---|---|---|---:|---:|---:|
| Applied incumbent | 1 | 0/1/2 | 1/1/5 | 0/6/1 | .822312 | 1.291804 | .066667 |
| Adaptive | 1 | 0/1/2 | 1/2/5 | 0/5/1 | .849068 | 1.355312 | .066667 |
| Frozen frequency baseline | 1 | 0/0/2 | 1/2/5 | 0/6/1 | .679584 | 1.116590 | .066667 |
| Balanced linear | 0 | 0/2/2 | 0/0/5 | 0/6/1 | .733794 | 1.165395 | 0 |
| Balanced nonlinear | 3 | 0/1/2 | 3/4/5 | 0/3/1 | .665769 | 1.095911 | .2 |
| Movement then direction | 1 | 0/0/2 | 0/0/5 | 1/8/1 | .757031 | 1.201589 | .333333 |

For each direction precision=hits/calls (zero calls is null), recall=hits/actual, false calls=calls-hits, misses=actual-hits. All candidates captured zero rises; balanced nonlinear's stronger down detection and probability errors do not establish a two-sided improvement. Movement-then-direction predicts all flat. All eight original active variants incumbent. Cumulative score 384/975→385/983 (39.38%→39.17%); up precision 31/142, recall 31/244, 111 false calls/213 missed; down precision 40/114, recall 40/322, 74 false calls/282 missed; flat precision 314/727, recall 314/417. Attempt call rate 2508/6304 =39.78%, no calls 3796, includes session deferrals and reuses, not unique market opportunity coverage. Current cycle 20 call attempts/20 insufficient regular-session time no-calls, only 9 truly new forecasts.

External date validation corrected the initially false index discrepancy hypothesis (see separate append-only correction). No December 4 index target in this ledger. HPSP stored December 4 open 45,500 / close 41,450 differs from values labelled daily on public delayed sites (https://kr.investing.com/equities/hpsp-historical-data and https://pflow.keywordegg.com/domestic/403870 show 42,350; an intraday timestamp and differing English Investing figures render session-final comparability uncertain). Do not infer a confirmed defect, rescore or overwrite absent dated official regular-session raw evidence. KRX vs NXT cannot be conflated. No authenticated raw feed or executable quote was obtained.

PR146 merged, PR147 still research-only at ca281933ee5874df6278f93333e6b37143b775f6; artifact 13750188846 metadata says unexpired until Dec 10 09:25:39Z. Prior full shadow retention and already-scored 2/20 are not a new test; no fresh download/evaluation claimed. No new model trial, no second diagnostic window after first failed assertion, no new duplicate training by this run, no source/policy/evaluation changes or operational deployment. The only new branch files are the preregistration, correction, this result record. All main original evidence unchanged by assistant. timing_utility=not_proven.
