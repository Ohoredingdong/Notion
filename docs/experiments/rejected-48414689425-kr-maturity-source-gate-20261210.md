# Rejected run 48414689425 — KR target maturity / observation-time gate, 2026-12-10

Research only; no new candidate, no tuning, no backdated issuance or production scoring. At 2026-12-10 15:48 KST, six KR daily shadow targets have newly passed their fixed 09:00–15:30 KST target interval; twelve US daily targets are still future. Time maturity is not equivalent to available completed-session prices.

Pinned main ab75f46b876fa69eca6623aff02e1d8d6e40f407 (unchanged from previous check). Original rejected run https://github.com/Ohoredingdong/Notion/actions/runs/48414689425, artifact 16339207083, original ZIP SHA-256 bd17c77932c27475d05e0f69bdfa152bf24274854c586b260bdf612344533e3b, CRC check passed. 18 unique new frozen ledger rows from that run, 18/18 chronology and probability argmax/sum checks passed; no matching outcome IDs in original bundle. KR 0 up / 2 down / 4 flat, US 3 up / 4 down / 5 flat. Total 18/40 provided, 22/40 no-call, no public/user-delivery proof. Python extraction and separate JS arithmetic/time comparisons agree (JS used extracted original fields, not independent ZIP parsing).

## Newly matured KR rows — external observation rejected for premature as-of time

The displayed Stock Analysis daily tables have today's row, but page quote timestamps are all BEFORE the fixed 15:30 KST target end. A field labeled Close is not a completed-session close just because the date matches. Npay KRX pages display delayed-data labels but no numeric bars in accessible text. Do not substitute previous-close changes, intraday snapshots, NXT, or guessed prices.

|symbol|frozen direction|band %|external quote as-of KST on Dec 10|external source|
|---|---|---:|---|---|
|000660.KS|flat|1.8596695703212267|15:06|https://stockanalysis.com/quote/krx/000660/history/|
|005380.KS|down|1.2717092005802124|15:19|https://stockanalysis.com/quote/krx/005380/history/|
|005930.KS|flat|1.4887196878907112|15:05|https://stockanalysis.com/quote/krx/005930/history/|
|035420.KS|flat|1.0403359854581422|15:19|https://stockanalysis.com/quote/krx/035420/history/|
|207940.KS|down|0.8769651212051397|15:19|https://stockanalysis.com/quote/krx/207940/history/|
|403870.KQ|flat|2.1260022353479973|14:30|https://stockanalysis.com/quote/kosdaq/403870/history/|

All six source-time comparisons rejected by both calculations; scored = 0; actual classes and precision/recall unavailable, not zero accuracy. Market-close reporting exists (https://news.tf.co.kr/read/economy/2399610.htm), but does not supply verified exact regular-session open/close pairs for the whole cohort. Next eligible evidence is final regular-session open/close for exact target, with post-end source provenance; compare frozen original variants only. No model selection on these outcomes; no claim that this source gate is a new production defect.

## Prior evidence and decisions
PR146/147 and three contract docs reread. Original recent-daily artifact 13750188846 successfully retrieved and verified SHA-256 f8f4592b3437a368377418d926797b519cc6bf943c238dd2ffdf6e13ff176077. Already preserved and scored (2/20 candidate, 3/20 incumbent, 6/20 cascade) in research/preserve-recent-daily-proof-20261209; previous external cross-check dated Dec 9 also exists. No duplicate scoring or training; 2520 historical rows are used. Latest recovery 48415069390 actual job 148700800149 explicitly returned needs_diagnosis_not_blind_rerun. Main independent audit 48422639473: 423/1051 correct, 628 errors, up precision 38/156, recall 38/263; down precision 44/122, recall 44/339; zero of 40 groups meets minimum sample gate. No changes to ledger/outcomes/delivery/learning, source, model, strict-green, or production. New model experiments 0, new tuning trials 0, code changes 0. Missing completed price pairs, independent official raw quotes, actual receipt, after-cost paper edge, unused follow-up. Timing usefulness not proven.
