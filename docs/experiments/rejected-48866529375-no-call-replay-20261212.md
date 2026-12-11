# Rejected run 48866529375 — zero new calls and replay identity, 2026-12-12 KST

Pinned main 1d4c1b9c7f468795481258b4ec3dc2fe9f687a88; research branch initial head 28c57b14429bc7d6d84ed44002af0b61bdf1e9ea. Read all three acceptance/direction/autopilot contracts, merged PR146, open unmerged PR147, original hypothesis/results and recent retention/maturity records. Original artifact 13750188846 absent from run 42790476451 artifact list. Consumed historical diagnostic interval remains consumed. No new recipe trial.

## New execution evidence (not a new forward cohort)

[Forecast 48866529375](https://github.com/Ohoredingdong/Notion/actions/runs/48866529375), job 150271243301, collected 40 groups, froze 0 new predictions and staged 20 learning updates. At 20:15 UTC Dec 11 atomic publication rejected Invalid stored daily price series; public build skipped. [Recovery 48866919716](https://github.com/Ohoredingdong/Notion/actions/runs/48866919716) job 150272623535 explicitly returned retry=false, needs_diagnosis_not_blind_rerun. Triggered independent audit 48866919976 skipped. Last completed independent audit 48714204466 job 149744601598 remains applicable to unchanged original blobs: 423/1051 scored, 628 wrong; up precision 38/156, recall 38/263; down precision 44/122, recall 44/339. No group meets minimum sample gate.

Downloaded ZIP artifact 16565815678 (SHA256 bba17d83f825960fc2677091b666544a9ba0d58e27b589e5416b39a6d6bde12e) and preceding 16540326524 (SHA256 abd3e43ff9e3e7a8d8ac7a9da34a2e28f78e09df6f782ee4d0f1b71fcb89e6ea). Both match metadata; CRC passed. Python and independent Node JS agreed on ID sets, changed fields, and original prefix blob hashes:
- ledger 1226 original rows 772997e626f93f3b61f9d175dafb896cfe714e47; no new ID; 12 previously rejected intraday rows not present in new stage, already separately preserved; no shared rows changed.
- outcomes 1168 original rows 6639521d9a2adf27f4dfbebc3c417b4fde5460fa; identical 1188 staged IDs; 20 differ only evaluated_at/source_checked_at.
- learning 1051 original events ba61549030d51bf11cff0acf496f02b7c98c38d6; identical 1071 staged IDs and event keys; 20 timestamps changed and one after-hash changed.
- attempts 6744 original rows 31e67864d78bd20af82a5f9b307d3a69e2602cc1; 40 current staged attempt IDs replace 40 prior rejected attempt IDs, not committed history.
- deliveries 171 rows b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e identical bytes.

All archived scripts byte-identical across the two runs. DOCS event 7a7d5a16bd8e63747f8f4f8efe23e5f79f0adcb8050fc3af21ef89a783d4c2bd after-hash reverted from f1bc054e00c3a23be51596bf560416958b8f475b725ae367ea8181237bdf6c69 to 80fb9cfcd4d39e24269e657b3830ad44a0cadaed1d4a6082d7511f3e69539596, the prior isolated replay result documented in rejected-48816245659-us-intraday-and-replay-20261212.md. This is another observation of the same last-bit discrepancy, not a new defect or proof of its cause. No change to fingerprint or learning policy.

## Coverage and stale source distinction

Staged counts: 0/40 calls, 40 no-calls; 20 daily target_already_started_or_delivery_window_too_short (8 KR, 12 US), 20 intraday insufficient_regular_session_time (8 KR, 12 US). All daily source observations were December 10 completed sessions despite receipt December 11 20:14–20:15 UTC. KR December 11 session already ended; stale KR input persists, whereas the US December 11 regular daily session had not ended. US intraday late-window deferral is not itself a collection failure. Prior archive likewise showed all 20 daily origins December 10, with 12 US intraday calls and 28 no-calls. Do not count this unpublished 0/40 as official coverage, and do not turn no-calls into wrong predictions. No mature new untouched cohort in this archive; no eligible new learning event compared with preceding rejected archive. Staged 434/1071 is the previously repeated calculation, not new official accuracy.

## Decision

One new run comparison recorded, zero new model experiments, no source/model code change, no accepted learning, no promotion, no change to main or any safety/monitoring policy. The 471800 daily price-series root cause and exact target intraday prices remain unverified; no fresh raw evidence justifies a repair or retraining in this run. No backfill, duplicate scoring, or artificial new candidate. Original full ZIP remains an Actions artifact, not permanent research-branch archival. Actual human receipt, executable quote, cost-after-execution edge and untouched follow-up remain unproved. No timing utility approval.
