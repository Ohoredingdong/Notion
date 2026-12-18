# Dec 18 US daily frozen cohort — public-price maturity extension, Dec 19 2026

Cutoff 2026-12-18 22:48:21 UTC. Pinned main dee786b00064df655a67be81b8f8bc6b3a44357c. This is a research-only extension of rejected-50171001128-us-maturity-20261219.md, not a new experiment or a second score of the same four rows. Original first-frozen projection rejected-50171001128-daily-freeze.txt blob c9eaada9511d242e4cf615ec618e6c1aad8534d3 read unchanged. US target Dec 18 14:30–21:00 UTC. All twelve original calls and 72 vectors retained. Original acceptance rule unchanged: dated daily open/close plus explicit regular-close status; no intraday, weekly or after-hours substitute.

## Four newly observable conditional outcomes

| Symbol | Original band % | Dated regular-session O/C | Open-to-close % | Label | Original calls incumbent/frequency/adaptive/movement/linear/nonlinear |
|---|---:|---|---|---|---|
| AAPL | 0.4391965182226872 | 331.94/337.76 | 1.753329 | up | U U U F D U |
| AMZN | 0.8134763195652395 | 260.82/264.38; 260.90/264.71 | 1.364926; 1.460330 | up | F U F F D U |
| META | 1.1379960449210527 | 710.76/712.68; alternative 710.76/712.46 | 0.270133; 0.239181 | flat | F F F F F F |
| NVDA | 3.1026143214608464 | 137.69/141.22; alternate 137.68/141.22 | 2.563730; 2.571180 | flat | F U F F F U |

AAPL Yahoo final 16:00 EST; AMZN Yahoo final 16:00:01 and StockAnalysis final 16:00 differ in exact prices but not direction; META StockAnalysis two final snapshots differ in close, direction stable; NVDA now has a dated daily final row, not last run's weekly/intraday row. Investing alternate open is sensitivity only. Both positive META/NVDA returns are inside originally frozen bands. Prices are not certified exchange bars. DOCS remains premarket-only; EXLS Dec 17 only; FN market-open snapshot; ON lacks verified regular-close timestamp. No imputations.

Sources: https://finance.yahoo.com/quote/AAPL/history/ ; https://finance.yahoo.com/quote/AMZN/history/?p=AMZN ; https://stockanalysis.com/stocks/amzn/history/?period=daily ; https://stockanalysis.com/stocks/meta/history/ ; https://stockanalysis.com/stocks/meta/?ksid=3031576619 ; https://stockanalysis.com/stocks/nvda/history/?period=daily ; https://www.investing.com/equities/nvidia-corp-historical-data?symbol=NVDA ; https://www.eoddata.com/stockquote/NYSE/DOCS.htm ; https://stockanalysis.com/stocks/exls/history/ ; https://chartexchange.com/symbol/nyse-fn/historical/ ; https://www.investing.com/equities/on-semiconductor-historical-data .

## Combined diagnostic (eight distinct observed proxies; four carried from previous record, four new)

Recomputed all 72 argmax and vector sums, checked receipt<=issue<target start. Floating point and independent 22-place fixed-point integer cross multiplication agree on all classifications, argmax and price sensitivity. Actual D/F/U=0/2/6; 8/12 provisional label coverage, four unknown; all 12 lack exchange authentication and human receipt. Research call coverage remains 12/12 US daily and 18/20 overall daily (two KR indices no-call). No class rebalance or target changes. Matrix rows actual D/F/U, columns predicted D/F/U.

| Model | Matrix | Hits /8 | Wrong | Up hits/calls | Up hits/actual | Down hits/calls | Down hits/actual | Brier | Log loss | All 12 calls D/F/U |
|---|---|---:|---:|---|---|---|---|---:|---:|---|
| incumbent | 0,0,0;0,2,0;0,3,3 | 5 | 3 | 3/3 | 3/6 | 0/0 | 0/0 | .558793190 | .945418235 | 0/9/3 |
| frequency | 0,0,0;0,1,1;0,3,3 | 4 | 4 | 3/4 | 3/6 | 0/0 | 0/0 | .637081778 | 1.053173530 | 0/6/6 |
| adaptive | 0,0,0;0,2,0;0,3,3 | 5 | 3 | 3/3 | 3/6 | 0/0 | 0/0 | .465223970 | .803167926 | 2/6/4 |
| movement_then_direction | 0,0,0;0,2,0;0,5,1 | 3 | 5 | 1/1 | 1/6 | 0/0 | 0/0 | .677652898 | 1.119585555 | 0/11/1 |
| balanced_linear | 0,0,0;0,2,0;3,2,1 | 3 | 5 | 1/1 | 1/6 | 0/3 | 0/0 | .634658065 | 1.056631509 | 4/6/2 |
| balanced_nonlinear | 0,0,0;0,1,1;1,0,5 | 6 | 2 | 5/6 | 5/6 | 0/1 | 0/0 | .600869778 | 1.001194623 | 2/3/7 |

Undefined 0/0, not 100%; no down sample, balanced accuracy for three classes undefined. Up misses 3/3/3/5/5/1, false up calls 0/1/0/0/0/1, false down 0/0/0/0/3/1. Nonlinear 6/8 vs incumbent 5/8, but worse Brier/log loss; adaptive probability error improved without accuracy gain. Cannot infer bidirectional improvement, select model or claim timing readiness. This date is already used for diagnostics and not an untouched confirmation. No official ledger addition or learning.

## New operational evidence

Read three acceptance contracts, PR146 merged and PR147 open, original preregistration and results; recent-daily branch tip 16e6023757491fc3c6d5e356976651d83f101940. 2,520 historical targets consumed. Prior artifact shadow replay already scored 2/20 and not repeated; no fresh candidate hypothesis. Main two commits after 3af99ce5d37eafa953fb7e4d02205d04eb331d9b changed only sentiment/health files; core blobs read in scoped ranges. Latest failed prospective run 50399714679 job 155498726467: 18 research predictions/22 no-calls, staged 434/1071 (not published), 20 staged learning updates, research and screen checks succeeded, atomic publish again failed Invalid stored daily price series. Artifact 17272568082 available, digest metadata sha256:40519c010d8d65467c70d1c81ac5aa45efcda9fa6ac217ddb2cca2bf6ba182b5; bytes not yet independently inspected in this note, do not claim 18 novel events or repeat learning. Recovery 50400072891 job 155499948780 retry=false needs_diagnosis_not_blind_rerun; triggered audit 50400072832 skipped. Last successful independent audit 50368123460 actual logs: 423/1051, wrong 628, up 38/156 precision and 38/263 recall; down 44/122 precision and 44/339 recall; 0/40 minimal groups; 6744 attempts, 2695 call attempts, 4049 no-calls. No full ledger or archive recomputation this run. Public quote 471800 remains 25000, MK volume 3811704 vs AlphaSquare after-hours 3816291, same existing conflict. https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://alphasquare.co.kr/home/stock-information?code=471800 . No new upstream cause. Exact intraday bars unavailable in fresh search (MarketParquet sample Dec 17 not Dec 18). https://marketparquet.com/data/stocks/aapl .

New model trials 0, new model code changes 0, duplicated learning 0, promotions 0, reused selection windows 0. This note extends one previously frozen cohort, no original evidence altered. Actual receipt, authenticated prices/quotes, after-cost paper edge, risk, independent untouched confirmation remain unverified. No timing utility approval.
