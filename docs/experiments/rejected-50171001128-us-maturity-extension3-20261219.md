# Dec 18 US daily first-frozen cohort — final public-price coverage extension

Cutoff 2026-12-19 00:48:20 UTC (09:48 KST); pinned main 0feafcf4227b63655f05cb6bb716f6bf416a3799. Research-only conditional price labels, NOT official exchange-authenticated accuracy, user delivery, or production publication. Original 50171001128 frozen projection blob c9eaada9511d242e4cf615ec618e6c1aad8534d3 unchanged; target Dec 18 14:30–21:00 UTC. Extend previous 10 distinct provisional results by two, not repeat learning.

| Symbol | Frozen band % | Dated regular session O/C | Return % | Actual proxy | Original calls incumbent/frequency/adaptive/movement/linear/nonlinear |
|---|---:|---|---:|---|---|
| DOCS | 0.9359398753627752 | 29.19/29.42 | 0.787941076 | flat | F F F F D D |
| EXLS | 0.6142592780240694 | 43.52/44.59 | 2.458639706 | up | F U U F U U |

DOCS UK Yahoo daily Dec 18 row and explicitly regular close 16:00:03 GMT-5; after-hours 16:32 excluded, EODData 07:00 observation excluded. Investor site and other histories still show Dec 17. EXLS StockTitan explicitly regular session Dec 18 and final 16:00 EST; FinancialContent independently shows 43.52 open but 15:20 quote not final; Yahoo/ChartExchange/StockAnalysis histories still Dec 17. Exact exchange-certified bars and independently confirmed final closes not established. No substitute price or changed band. Sources:
- https://uk.finance.yahoo.com/quote/DOCS/history/
- https://www.stocktitan.net/overview/EXLS/
- https://markets.financialcontent.com/pennwell.waterworld/quote?Symbol=NQ%3AEXLS
- https://investors.doximity.com/stock/
- https://www.eoddata.com/stockquote/NYSE/DOCS.htm
- https://stockanalysis.com/stocks/exls/history/
- https://chartexchange.com/symbol/nasdaq-exls/historical/

## Complete 12-row public-price proxy diagnostic
Previous ten price pairs are carried from earlier records (not new observations). All 72 original probability vectors re-read; floating point and 22-place integer argmax, cross multiplication of band versus return, vector sums and receipt<=issue<target.start checked, zero disagreements. Actual D/F/U=0/4/8; proxy result coverage 12/12, authenticated result coverage 0/12; original US daily research call coverage 12/12, total daily 18/20, full run 18/40 with 22 no-calls. Matrix rows actual D/F/U, columns predicted D/F/U.

| Model | Matrix | Correct/12 | Wrong | Up hits/calls | Up hits/actual | Down hits/calls | Down hits/actual | Brier | Log loss | All calls D/F/U |
|---|---|---:|---:|---|---|---|---|---:|---:|---|
| incumbent | 0,0,0;0,4,0;0,5,3 | 7 | 5 | 3/3 | 3/8 | 0/0 | 0/0 | .608537921 | 1.028726801 | 0/9/3 |
| frequency | 0,0,0;0,3,1;0,3,5 | 8 | 4 | 5/6 | 5/8 | 0/0 | 0/0 | .627015565 | 1.039285569 | 0/6/6 |
| adaptive | 0,0,0;1,3,0;1,3,4 | 7 | 5 | 4/4 | 4/8 | 0/2 | 0/0 | .563029549 | .931523066 | 2/6/4 |
| movement_then_direction | 0,0,0;0,4,0;0,7,1 | 5 | 7 | 1/1 | 1/8 | 0/0 | 0/0 | .656594175 | 1.089084007 | 0/11/1 |
| balanced_linear | 0,0,0;1,3,0;3,3,2 | 5 | 7 | 2/2 | 2/8 | 0/4 | 0/0 | .647885127 | 1.078465220 | 4/6/2 |
| balanced_nonlinear | 0,0,0;1,2,1;1,1,6 | 8 | 4 | 6/7 | 6/8 | 0/2 | 0/0 | .613247226 | 1.019882132 | 2/3/7 |

Undefined 0/0 is not 100%. Up misses 5/3/4/7/6/2; false up calls 0/1/0/0/0/1; false down 0/0/2/0/4/2. Three-class balanced accuracy undefined. Nonlinear ties frequency on hits, worsens Brier versus incumbent and has no actual down sample; adaptive improves probability losses but ties hit count. No bidirectional improvement, no selection or promotion. This date is diagnostic, not untouched confirmation. No official ledger additions.

## Operational verification
Read three acceptance documents, PR146 merged, PR147 open, original recipe and results; PR147 current artifact list empty, previous preserved shadow replay already recorded, not rescored. 2520 historical targets consumed, no reuse. Four main commits since 2b2914c5666dd09a47c9380fd36248432c549d0e changed only bitcoin premium, yields, commodities, crypto, market events and stock event outlook, no core files. Pinned core files read (ledger/attempts/outcomes/deliveries/events scoped first row, full JSON metadata). Latest listed run 50409081003 and audit 50409101610 still gate-only, actual logs/steps reviewed; latest substantive independent audit 50406133124: 423/1051, 628 wrong, 0/40 minimal groups; 1226 ledger rows, 1168 outcomes, 21 later reissues, 22 overlaps, 56 missing, 76 not timely public. Recovery 50400072891 log retry=false needs_diagnosis_not_blind_rerun. Failed run 50399714679 actual log still Invalid stored daily price series. Core published model timestamp Dec 8. External MK 471800 25000/3811704 versus AlphaSquare after-hours 25000/3816291 unchanged; no new eligible upstream cause; exact intraday bars not obtained by fresh public search. Dec 21 targets future. https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://alphasquare.co.kr/home/stock-summary?code=471800 .

No new model trial (original preregistered trial count remains 1), no code change, no duplicate learning, no promotion or selection-window reuse. No full ledger recalculation or ZIP redownload this run; previous ten prices not independently re-fetched. External exchange-authenticated bars, human receipt, quotes, cost/risk and untouched follow-up remain unverified. No timing utility approval. No changes to strict-green or any operational source.
