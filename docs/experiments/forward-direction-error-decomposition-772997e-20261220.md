# Frozen forward directional failure decomposition — 2026-12-20 KST
Research-only diagnostic. Evidence identity is the immutable ledger/outcome/delivery tuple below; do not create another analysis record for the same tuple. No model hypothesis trial, tuning, weight update, promotion, new forecast, or production change. All prior wrong calls remain. Previously examined dates are NOT independent confirmation.

Pinned main c59044ef67d9611cbcfd7b86ba18c955507950bb, same as prior run.
- Ledger 1226 rows: 772997e626f93f3b61f9d175dafb896cfe714e47
- Outcomes 1168: 6639521d9a2adf27f4dfbebc3c417b4fde5460fa
- Deliveries 171: b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e
- Learning events 1051: ba61549030d51bf11cff0acf496f02b7c98c38d6
- Actual independent audit https://github.com/Ohoredingdong/Notion/actions/runs/50593270291, job 156111637586, successful on Dec20 06:51 UTC. Read actual logs: arithmetic, original row accounting, learning, attempt coverage and acceptance; timing usefulness not proven, zero of 40 minimum sample groups. PR146 merged; PR147 open and not promoted. Acceptance and both model-trial documents reviewed.

## Independent recomputation
Full frozen streams fetched through the repository connector at pinned main. Separate JavaScript selected earliest issuance per (symbol, market, mode, normalized UTC target start/end), excluded overlapping subsequent targets chronologically before looking at labels, required first public proof in [issued,target_start), matured targets and matching observed outcomes; recomputed stored open-to-close return using original neutral band, then label, Brier, and log loss. Independently checked observation <= receipt <= issue <= public < start < end <= evaluation <= cutoff. No arithmetic/label/chronology discrepancies in scored rows. 21 later issuances, 22 overlapping targets, 76 untimely public, 56 missing outcomes (audit: 20 awaiting subsequent source observation, 36 missing despite later snapshot), 0 pending by target end at this cutoff. Zero ambiguous earliest-time ties. Audit separately checks fingerprints and all stored outcomes, including ineligible rows; JS here is not a replacement for those validations. A second JavaScript join using all 1051 distinct learning-event prediction IDs reproduced the same full matrix and market/mode matrices with zero label discrepancies. This is internal stored-price arithmetic, not independent exchange authentication.

All matrices in this document: rows actual up/flat/down, columns predicted up/flat/down.

| Scope | Matrix |
|---|---|
| All 1051 | [[38,202,23],[53,341,55],[65,230,44]] |
| KR daily | [[11,41,4],[7,58,8],[13,39,11]] |
| KR intraday | [[2,72,2],[3,118,4],[3,101,8]] |
| US daily | [[22,32,15],[32,44,33],[43,42,19]] |
| US intraday | [[3,57,2],[11,121,10],[6,48,6]] |
| direction-forecast-1.0 | [[11,41,7],[14,45,9],[24,44,13]] |
| direction-forecast-1.1 | [[27,161,16],[39,296,46],[41,186,31]] |

Overall 423 correct/1051; 628 wrong; Brier sum 689.7058899958155, log-loss sum 1146.2788277604398. Up recall 38/263=14.4487%, precision 38/156=24.3590%, 225 missed, 118 false. Down recall 44/339=12.9794%, precision 44/122=36.0656%, 295 missed, 78 false. Flat 341/449 recall, 341/773 precision; 108 missed, 432 false. The 520 directional misses consist of 432 flat predictions (83.08% of misses) and 88 opposite-direction predictions. Intraday accounts for 291 misses, of which 278 were flat; daily 229 misses, of which 154 flat. This demonstrates a dominant missed-movement symptom particularly intraday, not a proven causal software bug. Always-flat retrospective diagnostic 449/1051, not a preregistered benchmark. Prior Dec8 note paired-forward-kr-daily-20261208-run48007333680.md has a prose denominator typo (259/221); its stored matrices imply the correct 263 actual rises/225 missed. Do not edit the original document or frozen evidence; this note explicitly corrects the derived prose only. Version comparisons confounded by different times/targets, not causal improvement. Active selections: 1033 rows explicitly incumbent|incumbent, 6 legacy-unspecified specialist|incumbent, 12 both unspecified; do not assign legacy model metadata retrospectively. 474 scored rows have recorded train-through more than 365 days before issue; age is diagnostic only, not point-in-time proof or causal attribution.

### All symbol/mode decompositions (same immutable cohort)
| Group | Matrix |
|---|---|
| ^GSPC daily | [[3,0,1],[4,2,7],[4,1,4]] |
| ^GSPC intraday | [[0,2,1],[4,12,1],[2,1,1]] |
| ^IXIC daily | [[3,0,2],[6,2,5],[4,1,3]] |
| ^IXIC intraday | [[2,2,0],[4,10,2],[2,2,0]] |
| ^KQ11 daily | [[3,3,1],[0,7,3],[3,2,1]] |
| ^KQ11 intraday | [[2,8,0],[1,15,0],[0,15,0]] |
| ^KS11 daily | [[0,6,0],[0,9,0],[2,6,0]] |
| ^KS11 intraday | [[0,12,0],[1,14,0],[1,13,0]] |
| 000660.KS daily | [[0,8,0],[1,10,0],[1,6,0]] |
| 000660.KS intraday | [[0,8,1],[1,16,2],[2,10,1]] |
| 005380.KS daily | [[0,6,1],[0,4,2],[0,6,2]] |
| 005380.KS intraday | [[0,7,0],[0,12,0],[0,14,0]] |
| 005930.KS daily | [[0,7,0],[0,10,1],[1,5,2]] |
| 005930.KS intraday | [[0,9,0],[0,16,1],[0,11,4]] |
| 035420.KS daily | [[2,5,1],[2,5,1],[2,2,6]] |
| 035420.KS intraday | [[0,10,0],[0,18,0],[0,13,0]] |
| 207940.KS daily | [[3,1,0],[1,8,1],[2,5,0]] |
| 207940.KS intraday | [[0,7,0],[0,14,0],[0,13,0]] |
| 403870.KQ daily | [[3,5,1],[3,5,0],[2,7,0]] |
| 403870.KQ intraday | [[0,11,1],[0,13,1],[0,12,3]] |
| AAPL daily | [[2,2,2],[1,6,3],[3,6,1]] |
| AAPL intraday | [[0,4,0],[2,13,0],[0,5,0]] |
| AMZN daily | [[1,3,0],[2,6,2],[0,5,2]] |
| AMZN intraday | [[0,3,0],[0,12,0],[0,5,0]] |
| DOCS daily | [[2,3,3],[3,0,3],[3,2,2]] |
| DOCS intraday | [[0,8,0],[0,6,2],[1,2,1]] |
| EXLS daily | [[2,4,2],[1,4,2],[0,6,0]] |
| EXLS intraday | [[0,4,0],[0,13,0],[0,3,0]] |
| FN daily | [[0,5,0],[0,8,0],[0,8,0]] |
| FN intraday | [[1,4,0],[0,9,1],[0,3,2]] |
| META daily | [[2,3,1],[4,3,3],[2,1,2]] |
| META intraday | [[0,6,0],[0,6,0],[0,8,0]] |
| MSFT daily | [[3,2,0],[3,2,1],[10,2,3]] |
| MSFT intraday | [[0,6,0],[0,14,1],[0,3,0]] |
| NVDA daily | [[1,2,1],[5,4,2],[11,0,0]] |
| NVDA intraday | [[0,6,1],[0,8,3],[0,4,2]] |
| ON daily | [[1,5,1],[3,3,1],[4,8,0]] |
| ON intraday | [[0,5,0],[1,10,0],[1,7,0]] |
| TSLA daily | [[2,3,2],[0,4,4],[2,2,2]] |
| TSLA intraday | [[0,7,0],[0,8,0],[0,5,0]] |

## Paired existing frozen candidates (diagnostic, no new trial)
1051 active; frequency and adaptive available in 1039 each; all three specialists present in 1033 each. Compare only the 1033 targets with all six original probability vectors present and normalized; excluded 18 are still in the full active score above, not removed or backfilled. No new calls or artificial historical probabilities. Actual class counts 263/438/332. No candidate selection based on this already examined cohort. Probability losses averaged on identical rows; balanced accuracy is mean class recall.
| Method | Matrix | Correct | Up recall/precision % | Down recall/precision % | Balanced accuracy % | Brier | Log loss |
|---|---|---:|---|---|---:|---:|---:|
| Active | [[38,202,23],[51,335,52],[64,225,43]] | 416 | 14.45/24.84 | 12.95/36.44 | 34.63 | .656510 | 1.091137 |
| Frequency | [[27,212,24],[45,361,32],[45,256,31]] | 419 | 10.27/23.08 | 9.34/35.63 | 34.01 | .651469 | 1.077733 |
| Adaptive | [[30,196,37],[46,320,72],[48,224,60]] | 410 | 11.41/24.19 | 18.07/35.50 | 34.18 | .668475 | 1.111784 |
| movement_then_direction | [[14,233,16],[26,382,30],[23,282,27]] | 423 | 5.32/22.22 | 8.13/36.99 | 33.56 | .663141 | 1.104863 |
| balanced_linear | [[70,117,76],[97,213,128],[96,125,111]] | 394 | 26.62/26.62 | 33.43/35.24 | 36.23 | .666476 | 1.105045 |
| balanced_nonlinear | [[86,97,80],[133,181,124],[112,120,100]] | 367 | 32.70/25.98 | 30.12/32.89 | 34.71 | .663347 | 1.094393 |

Both balanced specialists capture more moves but have worse probability losses and down precision vs active. Balanced accuracy gains +1.60pp and +0.09pp respectively, below +3pp even on pooled diagnostic; no group meets minimum. Movement cascade worsens both recalls despite higher raw correct count; merely using a two-stage model is already tested, not a fresh idea. Frequency has lower probability losses; do not promote based on aggregate accuracy. Raw attempt provision rate 2695/6744=39.9614%, 4049 no-calls (2643 session deferred,1400 missed delivery window,2 source lock,4 rate limit), 1191 distinct referenced forecasts. Attempts include repeat references and session deferrals, not 6744 independent events. Human receipt, actual quotes, costs, independent venue/session truth and untouched confirmation remain absent.

## Blocker and next evidence
Core direction/learning/autopilot snapshot Dec8 07:04–07:05 UTC unchanged. Actual jobs for https://github.com/Ohoredingdong/Notion/actions/runs/50557918990 (research gate skipped; not failure), https://github.com/Ohoredingdong/Notion/actions/runs/50424760191 (retry=false, needs_diagnosis_not_blind_rerun) and https://github.com/Ohoredingdong/Notion/actions/runs/48949142410 (research/browser passed; atomic publication failed with Invalid stored daily price series; rejected staging metrics are NOT published scores) were inspected. Prior chart-session-volume-boundary branch's Dec19 field-scope note already documents sole empty 471800 series, 107 structural passes, error stage unresolved and official field scope/rights. Dec18 displayed 25,000 close agrees across sources, but exact volumes disagree (3,811,704 MK 15:33; 3,813,968 Hankyung; 3,816,291 AlphaSquare explicitly after-hours, and Jucok labels regular). No source override or another identical fetch-window experiment. Sources https://stock.mk.co.kr/price/foreigner/KR7471800003 ; https://markets.hankyung.com/stock/471800/chart ; https://alphasquare.co.kr/home/stock-summary?code=471800 ; https://www.jucok.com/ranklab/stock/view.php?code=471800 . Need exact upstream response/transform trace and authorized source rows with field/session definitions; no blind rerun or relaxed validation. Latest all-workflow inventory not available via commit-specific lookup. Original Nov10 artifact listing empty, preserved shadow crosscheck Dec9 already examined (not another score); 2520 historical targets already consumed. Trial budget 0 this execution, earlier recent-daily recipe 1. No new eligible untouched future cohort, so no new hypothesis experiment or refit. Prioritize source/publication recovery with actual trace, then capture fresh immutable paired estimates; test new direction hypothesis only after separate unused evaluation and follow-up are registered. This report is not a causal fix, investment approval, exchange verification, or timing-usefulness alert. No orders or settings changed.
