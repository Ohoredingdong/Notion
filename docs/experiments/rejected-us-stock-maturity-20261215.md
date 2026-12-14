# US stock provisional maturity extension — 2026-12-15 KST

Pinned main e7e8f737d8211a0e704f20e4eec4389351873f93. Read the three acceptance documents, PR146 (merged), PR147 (unmerged), recent-daily preregistration/results. Compare since 7c845617a6b16e2f886259508244432cace50e76: nine commits; no forecast model, ledger, outcome or learning changes. Main ledger blob 772997e626f93f3b61f9d175dafb896cfe714e47, outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa. Actual research run 49301434415 staged 20 predictions/20 learning events but atomic publication failed Invalid stored daily price series; accuracy audit 49314133309 failed same reason; recovery 49230367277 refused blind retry; independent audit 49250243586 scored 423/1051 (628 wrong), 0/40 groups meet sample gate. Official counts unchanged. Prior used 2520 historical targets and November shadow cohort are not untouched confirmations.

## New price evidence

Regular session Dec 14 14:30–21:00 UTC. Seven additional stocks now have secondary-source final closes, with open from dated history. No exchange-origin raw data, no execution or human receipt proof. No previous-close or after-hours substitution. This is an extension of the previous two-index provisional record, not a separate nine-event addition. Three stock targets DOCS, EXLS, FN remain unverified: EXLS closing quote found at https://qz.com/quote/EXLS but exact open not confirmed; FN open differs across sources and final close not verified; DOCS final open/close pair not verified. Eight KR Dec 15 targets have not started. Preserve missingness and all 12 US daily calls, 0 daily abstentions, 9/12 provisional result coverage, 0 verified public/human delivery for rejected cohorts. Intraday no-calls separate.

Sources for stock opens: https://stockanalysis.com/stocks/aapl/history/ ; https://stockanalysis.com/stocks/amzn/history/ ; https://stockanalysis.com/stocks/meta/history/ ; https://stockanalysis.com/stocks/msft/history/ ; https://stockanalysis.com/stocks/nvda/history/ ; https://stockanalysis.com/stocks/tsla/history/ ; https://stockanalysis.com/stocks/on/history/ . Intraday snapshots used ONLY for opening value, not final close. Closes corroborated by dated 21:08 UTC summary https://ournews.live/u/us-markets-december-14-2026-closing?lang=en (indexed snippet only, direct open inaccessible); AAPL https://qz.com/quote/AAPL, META https://qz.com/quote/META, NVDA https://qz.com/quote/NVDA and https://www.investing.com/news/stock-market-news/us-stocks-lower-at-close-of-trade-dow-jones-industrial-average-down-101-5085935 ; MSFT and TSLA https://www.financecharts.com/compare/AAPL%2CMSFT%2CAMD/summary/price and https://www.financecharts.com/compare/TSLA%2CAAPL%2CMSFT%2CF/summary/price (adjusted-close field matches reported regular close for current date). AMZN closing value is single indexed secondary report and lower confidence. ON close 61.00 corroborated by https://www.marketwatch.com/data-news/on-semiconductor-corp-stock-underperforms-monday-when-compared-to-competitors-b293e1be-f064265e0e27 and https://www.financecharts.com/compare/INTC%2CON/summary/price . ON open 63.59 in these history/StockAnalysis sources versus 63.45 at https://chartexchange.com/symbol/nasdaq-on/historical/ ; both imply down (-4.073% and -3.861%) for original 1.695% band. Exact opening discrepancy unresolved. Both prior index sources and values unchanged; see rejected-us-index-maturity-20261215.md. None of these labels are eligible for accepted training or operational posting.

| Symbol | Open | Close | Return % | Original band % (both freezes) | Actual provisional | Issued |
|---|---:|---:|---:|---:|---|---|
| AAPL |339.73|332.67|-2.078120861|0.414506400|down|up|
| AMZN |253.02|253.28|0.102758675|0.851785678|flat|flat|
| META |687.56|659.14|-4.133457444|1.081091852|down|flat|
| MSFT |441.00|428.19|-2.904761905|0.708186487|down|flat|
| NVDA |127.31|123.62|-2.898436886|2.938276591|flat|flat|
| ON |63.59|61.00|-4.072967448|1.695044755|down|flat|
| TSLA |357.10|362.57|1.531783814|1.537856040|flat|flat|
| ^GSPC |7081.46|6984.58|-1.368079464|0.599355873|down|up|
| ^IXIC |23623.198|23308.75|-1.331098355|0.827436298|down|up|

TSLA is only 0.006072 percentage points inside the flat band; price finality matters. Do not change the band. No actual rise in checked subset. The three missing stocks cannot be assumed flat or down.

## Independent-of-model calculation

Fetched original frozen TSV blobs eccbbc212b45ff3a40d179b8d2d527561942f97f (48949142410) and 8f6ad4df5c945ad2ad254cffd13d93bf864f1263 (49230077590). Each 20 unique IDs; for the nine US events, checked observation <= receipt <= issuance < target start, original probabilities finite/nonnegative/sum=1, issued argmax, independent difference/ratio return formulas and direct/algebraic Brier. Both freezes yield identical matrices/losses on these same events (not 18 independent observations). Original bytes/IDs/timestamps retained. This is independent arithmetic from model code, not independent exchange verification or two separately implemented full audit programs.

| Method | Correct/9 | Matrix actual rows down/flat/up | Brier | Log loss |
|---|---:|---|---:|---:|
| issued/incumbent |3|[[0,3,3],[0,3,0],[0,0,0]]|.623817821|1.034008046|
| baseline |1|[[0,3,3],[1,1,1],[0,0,0]]|.712678070|1.169830715|
| online |4|[[2,3,1],[0,2,1],[0,0,0]]|.671456293|1.068624871|
| movement_then_direction |3|[[0,6,0],[0,3,0],[0,0,0]]|.638627631|1.055961792|
| balanced_linear |6|[[3,3,0],[0,3,0],[0,0,0]]|.598999833|.996825034|
| balanced_nonlinear |2|[[1,1,4],[0,1,2],[0,0,0]]|.667136601|1.095686718|

Actual down/flat/up 6/3/0. For each class below: calls/hits/misses/false; precision/recall (null = denominator zero).
| Method | Down counts; P/R | Flat counts; P/R | Up counts; P/R |
|---|---|---|---|
| issued/incumbent |0/0/6/0; null/0|6/3/0/3; .5/1|3/0/0/3; 0/null|
| baseline |1/0/6/1; 0/0|4/1/2/3; .25/.3333|4/0/0/4; 0/null|
| online |2/2/4/0; 1/.3333|5/2/1/3; .4/.6667|2/0/0/2; 0/null|
| movement_then_direction |0/0/6/0; null/0|9/3/0/6; .3333/1|0/0/0/0; null/null|
| balanced_linear |3/3/3/0; 1/.5|6/3/0/3; .5/1|0/0/0/0; null/null|
| balanced_nonlinear |1/1/5/0; 1/.1667|2/1/2/1; .5/.3333|6/0/0/6; 0/null|

Balanced accuracy over all three classes not estimable. Linear candidate's earlier 2/2 down recall 100% drops to 3/6 (50%) when extending the checked cohort; no up evidence. Issued missed every checked material decline. Nonlinear candidate worsens total correct compared with issued, and cascade calls all flat. No selection or promotion. This is not the complete 12-US cohort, independent follow-up, or official cumulative performance. No new model experiment, accepted learning, source repair, operational write, threshold or safety change. Existing collection/publication blocker and all timing usefulness gaps remain. No new source repair hypothesis without authorized exact-session data/exception evidence.
