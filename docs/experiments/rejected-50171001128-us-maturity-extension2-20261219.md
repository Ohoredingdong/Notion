# Dec 18 US daily frozen cohort — two additional public-price outcomes

Cutoff 2026-12-18 23:48:20 UTC (Dec 19 08:48 KST); main 2b2914c5666dd09a47c9380fd36248432c549d0e. Research only, not official scores, delivery or learning. Extend the previous 8/12 proxy coverage by two distinct targets, FN and ON, from original 50171001128 frozen projection (blob c9eaada9511d242e4cf615ec618e6c1aad8534d3, unchanged). No change to band, target Dec 18 14:30–21:00 UTC, or any probabilities. Prior eight labels carried forward, not new observations.

| Symbol | Original band % | Dated regular-session O/C | O-to-C % | Label | Calls incumbent/frequency/adaptive/movement/linear/nonlinear |
|---|---:|---|---:|---|---|
| FN | 2.5554551079695247 | 387.85/387.69 | -0.041253 | flat | F F D F F F |
| ON | 1.901870327055035 | 69.97/71.80 | 2.615407 | up | F U D F F F |

FN ChartExchange explicitly At Close Dec 18 15:59:56 EST with daily row; not certified closing auction. Different public close 388.14 (OptionCharts at 16:00) and open 386.39 (StockAnalysis morning observation) would give +0.452910%, still flat; YCharts 387.64 at 16:00 with ChartExchange open gives -0.054145%, also flat. These are sensitivity comparisons, not combined canonical bars. ON StockAnalysis summary explicitly shows Dec 18 16:00 EST close and open 69.97, distinct after-hours 71.66 at 16:47 excluded. Prior unconfirmed 71.44 not used. DOCS and EXLS remain unverified (latest eligible historical rows Dec 17). No missing-price imputation.

Sources: https://chartexchange.com/symbol/nyse-fn/historical/ ; https://optioncharts.io/expected-move/FN?expiration_dates=2026-12-18%3Am ; https://stockanalysis.com/stocks/fn/history/ ; https://ycharts.com/companies/FN/price ; https://stockanalysis.com/stocks/on/ ; https://stockanalysis.com/stocks/docs/history/ ; https://chartexchange.com/symbol/nasdaq-exls/historical/ . Public source prices are not exchange authenticated.

## Combined diagnostic
All 72 frozen argmax checked by floating point and 22-digit fixed-point integer comparison, all sums within 1e-10, all receipt<=issue<target.start. No disagreements; both new price labels and FN sensitivity checked by fixed point and ordinary arithmetic. Actual D/F/U = 0/3/7, 10/12 provisional labels, two unknown. Matrix rows actual D/F/U and columns predicted D/F/U. Same original 12/12 US daily research call coverage, 18/20 all daily; 22/40 no-calls in original run including intraday. No missing actual is counted as correct or wrong.

| Model | Matrix | Correct/10 | Wrong | Up hits/calls | Up hits/actual | Down hits/calls | Down hits/actual | Brier | Log loss | All 12 calls D/F/U |
|---|---|---:|---:|---|---|---|---|---:|---:|---|
| incumbent | 0,0,0;0,3,0;0,4,3 | 6 | 4 | 3/3 | 3/7 | 0/0 | 0/0 | .600450087 | 1.020973221 | 0/9/3 |
| frequency | 0,0,0;0,2,1;0,3,4 | 6 | 4 | 4/5 | 4/7 | 0/0 | 0/0 | .628492335 | 1.041167610 | 0/6/6 |
| adaptive | 0,0,0;1,2,0;1,3,3 | 5 | 5 | 3/3 | 3/7 | 0/2 | 0/0 | .562114157 | .927201225 | 2/6/4 |
| movement_then_direction | 0,0,0;0,3,0;0,6,1 | 4 | 6 | 1/1 | 1/7 | 0/0 | 0/0 | .668717665 | 1.107857907 | 0/11/1 |
| balanced_linear | 0,0,0;0,3,0;3,3,1 | 4 | 6 | 1/1 | 1/7 | 0/3 | 0/0 | .647135372 | 1.079841685 | 4/6/2 |
| balanced_nonlinear | 0,0,0;0,2,1;1,1,5 | 7 | 3 | 5/6 | 5/7 | 0/1 | 0/0 | .603514881 | 1.005954941 | 2/3/7 |

Undefined ratios not 100%; up misses 4/3/4/6/6/2, false up 0/1/0/0/0/1, false down 0/0/2/0/3/1. No actual down sample, no three-class balanced accuracy. Nonlinear has one more hit and slightly lower log loss but worse Brier than incumbent; adaptive worse hit count despite lower probability errors. No bidirectional approval or model selection. Date used for diagnostic, not untouched confirmation. All missing calls retained in original file. Official ledger untouched.

## New operational evidence

Read three contracts and PR146 (merged), PR147 (open at 16e6023757491fc3c6d5e356976651d83f101940), original preregistration and results; prior 20-row shadow replay already recorded, not rescored, 2520 historical targets consumed. Pinned core file blobs and scoped contents read. Six main commits since dee786b00064df655a67be81b8f8bc6b3a44357c changed only market-radar-data, news-link-data, stock-radar-health, stock-world-flow, stocks-dashboard-data; core evidence unchanged. Latest apparent successes 50409081003 job 155530659897 and audit 50409101610 job 155530730798 are gate-only no-ops: log says Outside research window: no model run; audit_required=false, observed_news_gate_only_noop. Recovery 50409101494 skipped. Do not interpret these green statuses as successful publication or audit. Latest substantive audit 50406133124 job 155520726825 actual arithmetic and evidence steps passed: 423/1051, 628 wrong, up 38/156 precision and 38/263 recall; down 44/122 precision and 44/339 recall; 1226 ledger rows, 1168 outcomes, 21 later reissues, 22 overlaps, 56 missing (20 awaiting observation, 36 missing despite later snapshot), 76 not timely public; 1051 learning updates, 0/40 gates. Recovery 50400072891 actual log retry=false needs_diagnosis_not_blind_rerun, atomic publish failure. No new eligible upstream cause; 471800 MK 25000/3811704 vs AlphaSquare after-hours 25000/3816291 same existing discrepancy. https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://alphasquare.co.kr/home/stock-information?code=471800 . No justified source patch. Dec 21 frozen targets remain future. Exact Dec 18 intraday 5-minute data not obtained: https://marketparquet.com/data/stocks/aapl ends Dec 17; https://firstratedata.com/i/stock/AAPL ends Dec 16; hourly data not substituted. No new model hypothesis, code change, duplicate learning, promotion, reused selection window. No full ledger or archive redownload/recalculation this run. Actual receipt, external authenticated bars/quotes, costs, risk, untouched follow-up remain unverified. Timing utility not proven.
