# Cross-provider historical close conflict — 2026-12-17 21:48 KST

Pinned main c1c560a80272bd2808440874c8aa4cb87c80ca3f. Read three contracts, merged PR146, open PR147 and preregistration/results; 2520 historical rows already used. Original Nov10 artifact listing empty, but preserved original archive documented at 26728937ccf5e9b8e2da5d36bdb39729e417f070; archive blob 999bc8ac455587994df5866d37f4335bf0ab9e0c, existing shadow outcomes already scored separately, no re-scoring. No new model hypothesis. Prior pre-listing note 9fb0db41bfc6377ad1c1859b8749c804e3946086 and Dec14 reconciliation 7d314ca5d3a22ea00682fe667dbf47b96d8358f8 read. Do not repeat failed Yahoo windows.

## New source quality diagnostic

Hypothesis for source screening only: identical dated volume and open across public providers do not guarantee identical historical closes. Compare the fixed ten completed sessions visible on both AlphaSquare and Stock Analysis, Dec3–16 inclusive, not a model target set. Stop if any discrepancy, do not choose a provider or infer true close. Data retrieved 2026-12-17, historical values as displayed, not authenticated raw exchange data; no original prediction altered.

Sources: https://alphasquare.co.kr/home/stock-summary?code=471800 and https://stockanalysis.com/quote/kosdaq/471800/history/ . A = AlphaSquare, B = Stock Analysis. The 10 dates have identical displayed open and volume, but 4 closes disagree. Exact input tuples (date, open, A close, B close, shared volume):
```
2026-12-03,12120,15820,15820,6219630
2026-12-04,15860,14350,14200,8035558
2026-12-07,14750,14180,14170,3318134
2026-12-08,14600,17380,17290,17810261
2026-12-09,17660,20550,20700,21054956
2026-12-10,20500,19670,19670,3712361
2026-12-11,18910,18850,18850,2367465
2026-12-14,19360,20400,20400,1665656
2026-12-15,20900,23600,23600,4237145
2026-12-16,23600,20900,20900,3684143
```
Independent local Python Decimal and JS calculations agree on four mismatches and differences of open-close percentage returns (A minus B): Dec4 +0.9457755359 pp, Dec7 +0.0677966102 pp, Dec8 +0.6164383562 pp, Dec9 -0.8493771234 pp. No actual forecast label or band tested: 471800 is the chart-source diagnostic only. Neither matching volumes nor price positivity prove correctness; no causal claim about venue or corporate action.

New third public page https://themeknow.com/stock-detail.php?market=KR&ticker=471800 presents the Dec17 date twice, with identical close 22050 and volume 2759505. In displayed-table test, naive summation counts 5519010 rather than 2759505; independent Python tuple uniqueness and JS date uniqueness both identify one duplicate. This is a displayed extraction duplicate, not evidence the production collector duplicates it. Do not sum duplicate rows or use these pages as an operational substitute. AlphaSquare's Dec17 15:59:24 display is explicitly after-hours closing-price session; not a raw regular-market record. https://kr.investing.com/equities/al-robot-co.ltd.-historical-data also shows 20200 low in header and 20250 in daily table; session/source lineage uncertain. No approved fallback, no new provider integration, no threshold change.

## Current operational boundaries

Pinned chart blob 6c88addaaa67614aa259a9358d91d40f19c2e07c: 471800.KQ unavailable / ValueError / empty bars, same as last run. Main change is health report only, not forecast recovery. Current external index closing check https://www.yna.co.kr/view/AKR20261217141200008 and https://www.newspim.com/news/view/20261217001128 corroborates previously recorded KOSPI 5153.66 and KOSDAQ 743.46, not new scores. Dec17 US regular session has not started at cutoff and Dec18 KR targets remain future. Previously evaluated six KR daily research rows not recounted.

Actual forecast job 154134883639 run 50003392904 failed atomic publication Invalid stored daily price series, recovery 50003728654 job 154135964364 retry:false needs_diagnosis_not_blind_rerun. Actual independent audit job 154223798807 run 50029652346: 423/1051 correct, 628 wrong, up 38/263 actual & 38/156 calls, down 44/339 actual & 44/122 calls, 0/40 groups qualify. Core blobs ledger 772997e626f93f3b61f9d175dafb896cfe714e47, outcomes 6639521d9a2adf27f4dfbebc3c417b4fde5460fa, deliveries b6e0bd04eae4ed33cb2f8b494caceb5ae82b718e, learning events ba61549030d51bf11cff0acf496f02b7c98c38d6, attempts 31e67864d78bd20af82a5f9b307d3a69e2602cc1. No new accepted outcome/learning. No fresh full-ledger recomputation, ZIP download or actual source-code repair in this run; original upstream error not reproduced anew because earlier bounded source trials exhausted and no newly qualified feed. This is a new source quality finding, not a predictive improvement. No new model experiment, promotion, production change or alert/monitor modification. Human receipt, executable quotes, cost-adjusted edge and untouched follow-up remain unverified. Timing utility not proven.
