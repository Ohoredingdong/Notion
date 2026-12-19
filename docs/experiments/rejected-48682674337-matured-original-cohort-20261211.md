# Newly matured original forecasts in rejected transaction 48682674337 — 2026-12-11 KST

Research evidence only. No new model recipe (0/1); one historic recipe previously tested in PR147, failed up-recall gate; its 2,520 targets remain consumed. No training weights, publication, original files or promotion changed. Acceptance/specialists/bounded-autopilot documents, PR146/147 and previous preservation note reviewed. Fixed main ff403f23e4aa3348a73e0ff382b7168105f1922e; 21 commits since 0fcea331a0a8ad029f5571fe01b2440d52713692 change no forecast ledger/outcomes/learning inputs.

## New evidence and exact-source independent check
Actions https://github.com/Ohoredingdong/Notion/actions/runs/48682674337 job 149637319637 produced staged 20 outcomes and 20 new forecasts, but atomically rejected at existing price-integrity gate. Artifact 16473890415: ZIP SHA256 cc76242333e31fe5914a901307385f91ac64f6f1ba4609ff03727ad067c5c1aa matched API digest; ZIP CRC test passed. Prefix bytes of staged ledger 1226/1246 rows (Git blob 772997e626f93f3b61f9d175dafb896cfe714e47), outcomes 1168/1188 (6639521d9a2adf27f4dfbebc3c417b4fde5460fa), learning events 1051/1071 (ba61549030d51bf11cff0acf496f02b7c98c38d6), deliveries 171 rows (b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e) match pinned main exactly. Thus original 20 calls are not retroactive, but staged outcomes/learning remain unpublished. Independently join IDs, check first nonoverlapping targets against earlier ledger, observation<=receipt<=issue<target start<end<=evaluation, verify prior public proof per ID and no human receipt, recompute exact original bands, normalized six original vectors, Brier/logloss. Separate Node JS arithmetic matches Python across all 120 pairs. No missing or duplicate original IDs in these 20. No new market samples inferred from failed publication.

Cohort: US Dec 8 regular session, 12 calls (issued Dec 7 21:05 UTC, public 21:06:05.136488 UTC); KR Dec 9 regular session, 8 calls (issued Dec 8 07:04 UTC, public 07:05:58.002325 UTC). Evaluated Dec 11 00:35:32.294752 UTC. All 20 original calls provided, all 20 public proofs before target, no human notification proof; new failed run attempt coverage 20 calls/40 attempts (20 no-call, not market coverage). All 20 staged new learning IDs distinct; no operation learning committed. 12 new US daily and 8 KR intraday predictions remain unpublished and targets not mature at cutoff; not new unique eligible calls until overlap/first issue checked against earlier failed artifacts. Previously scored rejected cohorts are not reused here.

## Result (stored price arithmetic, not exchange validation)
Actual down=1, flat=12, up=7. Matrices in actual-row/predicted-column order down,flat,up.

| Model | Correct/20 | Up precision | Up recall | Down precision | Down recall | Balanced accuracy | Brier | Log loss | Matrix |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Active | 11 | 2/3 | 2/7 | 0/6 | 0/1 | .345238 | .565417112149 | .957413246313 | [[0,1,0],[2,9,1],[4,1,2]] |
| Frequency | 11 | 2/5 | 2/7 | 0/2 | 0/1 | .345238 | .640805288962 | 1.060940439842 | [[0,0,1],[1,9,2],[1,4,2]] |
| Adaptive | 10 | 4/9 | 4/7 | 0/3 | 0/1 | .357143 | .623547505065 | 1.044917859268 | [[0,1,0],[1,6,5],[2,1,4]] |
| Movement then direction | 12 | null | 0/7 | null | 0/1 | .333333 | .562493985415 | .952758552091 | [[0,1,0],[0,12,0],[0,7,0]] |
| Balanced linear | 11 | 2/3 | 2/7 | 0/6 | 0/1 | .345238 | .594264232419 | .996862902350 | [[0,1,0],[2,9,1],[4,1,2]] |
| Balanced nonlinear | 9 | 4/8 | 4/7 | 0/5 | 0/1 | .329365 | .652836736481 | 1.077289375096 | [[0,0,1],[4,5,3],[1,2,4]] |

Each model vector exists for every row; no abstention hidden. Up misses = 5,5,3,7,5,3; up false calls = 1,3,5,0,1,4. Down misses all 1; false down calls = 6,2,3,0,6,5. All six missed ON down. Active incorrectly predicted down on EXLS, MSFT, 005380.KS, 035420.KS which actually rose; adaptive and nonlinear also miss all down. Cascade accuracy 60% is entirely flat calls, not two-way improvement. No candidate selected. No new model experiment or retuning. Official main score still 423/1051, 628 wrong; staged 434/1071, 637 wrong only (not a committed score or trading return). Independent last successful main audit 48535098588 confirmed 0/40 groups reach minimum; 21 reissues, 22 overlaps, 56 missing, 76 not timely-public, 6744 attempts/2695 calls/4049 no-call.

## Durable outcome subset
Original forecast identities, all six frozen vectors and bands remain in pinned main ledger lines 1207–1226 in precisely this order. Original provider observations (open,close) from rejected artifact retained below, not execution prices. No change to source rows. These are selected values, not a full archive of the original ZIP.

```text
AAPL|350.6300048828125|354.04998779296875|up
AMZN|256.8500061035156|259.42999267578125|up
DOCS|30.110000610351562|30.15999984741211|flat
EXLS|45.45000076293945|45.900001525878906|up
FN|316.3599853515625|311.5|flat
META|659.969970703125|660.6199951171875|flat
MSFT|461.8900146484375|476.8800048828125|up
NVDA|130.77000427246094|129.86000061035156|flat
ON|65.37000274658203|62.220001220703125|down
TSLA|360.0299987792969|364.70001220703125|flat
^GSPC|7235.2900390625|7257.080078125|flat
^IXIC|23899.26953125|24026.109375|flat
000660.KS|1238000.0|1229000.0|flat
005380.KS|265500.0|274500.0|up
005930.KS|182800.0|182400.0|flat
035420.KS|161500.0|163700.0|up
207940.KS|1354000.0|1430000.0|up
403870.KQ|40650.0|40500.0|flat
^KQ11|721.780029296875|724.6300048828125|flat
^KS11|5241.31005859375|5260.8798828125|flat
```

Partial external check: Stock Analysis Dec 8 MSFT and ON history matches rounded open/close (https://stockanalysis.com/stocks/msft/history/ and https://stockanalysis.com/stocks/on/history/); Yonhap Dec 9 KOSPI close and License News close for KOSPI, Samsung and SK Hynix corroborate rounded close (https://www.yna.co.kr/view/AKR20261209134351008, https://www.lcnews.co.kr/news/articleView.html?idxno=212829). Other public close figures conflict (https://moajoo.com/korea-market-20261209/), so no all-row independent price verification; venue raw OHLC/quotes not obtained. Same-provider Yahoo history is not independent venue validation.

## Existing failure reproduced, not bypassed
Current main chart Git blob 8e4d40ad6f03a62ec0fe7c065b04d3f30704204b: 105 ok, 2 stale Korean indices, 471800.KQ unavailable, bars=0, ValueError. Exact existing accuracy-audit rule lines 143–169 appends missing bars and fails; independent JS inspection finds one empty series 471800. Latest accuracy job 149641858770 failed same gate; recovery job 149638432486 declined blind rerun; linked independent audit 48682997600 skipped. Health reports forecast stale 65.56h. The collector root cause is not established; do not substitute arbitrary public values or alter failure semantics. Prior research on this problem remains; no duplicate code change. No user receipt, executable quotes, after-cost comparison, untouched follow-up or timing utility approval. Preserve safety/strict-green and all other monitoring. No completion notification.
