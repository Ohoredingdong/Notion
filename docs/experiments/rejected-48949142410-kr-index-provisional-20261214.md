# Rejected 48949142410 — KR index provisional maturity check, 2026-12-14 KST

Pinned main 5f38f62ee8733577d0a6a3a89ee1a53a495c2028. Four commits since a78b4961556b1ae8ad20f77b17f4be8556a0c412 change eight non-core market/dashboard files only. Acceptance contracts, PR146/147 and original recent-daily experiment documents reviewed. Original 2,520 diagnostic targets and November 10 shadow cohort already used; no re-tuning or new hypothesis. Latest independent audit 49158011709 actually executed: 423/1051 correct, 628 wrong; 0/40 groups at minimum gate. Forecast run 49135315078 skipped collection/training/publication at its news-time gate; recovery 49135329416 skipped; accuracy audit 49182842088 failed Invalid stored daily price series. No evidence of a new source repair; prior window/source experiments not repeated.

## New observation, secondary-source provisional only
The previously preserved 20-row cohort (TSV blob eccbbc212b45ff3a40d179b8d2d527561942f97f, commit 55bc34cadcc7fb0ce84b38b5fbbab6e0beff5520) was frozen Dec 12, before Dec 14 targets. At 15:48 KST Dec 14 all eight KR regular-session targets had ended at 15:30 KST; twelve US targets still pending (14:30–21:00 UTC). Public reports now provide opening and final closing levels for both indices, NOT exchange-origin raw data. Sources: https://www.yna.co.kr/view/AKR20261214127900008 (15:35 KST, both opens and closes); https://www.yna.co.kr/view/AKR20261214029800008 (09:06, opens); https://www.etoday.co.kr/news/view/2660621 (closing levels). Intraday snapshots from Investing.com and Alphasquare also show why a same-date row before close is not a final daily bar. Six stock targets 000660.KS,005380.KS,005930.KS,035420.KS,207940.KS,403870.KQ are matured but final KRX open/close not verified in this execution; Naver price page data absent/one inaccessible, other feeds returned intraday snapshots. No filling from NXT, previous close, stale same-day price or assumptions.

| Symbol | Open | Close | Open-to-close % | Original band % | Actual | Issued |
|---|---:|---:|---:|---:|---|---|
| ^KQ11 | 722.30 | 734.17 | +1.6433614841 | 1.261016506513735 | up | flat (wrong) |
| ^KS11 | 5163.16 | 5131.24 | -0.6182260476 | 1.2959183799213527 | flat | flat (correct) |

The index direction is not the news headline's previous-close return. Exact prediction IDs and timestamps remain in frozen TSV; no record changed. Independent-of-model JS checked exact blob identity, 20 unique IDs, both returns via ratio and integer-cents difference, all 14 probability vectors (finite, normalized), issued argmax, Brier direct and algebraic forms. This is two arithmetic paths, not two independent exchange sources or full production regression.

| Frozen method | Correct / 2 | Brier mean | Log loss |
|---|---:|---:|---:|
| issued / incumbent | 1 | .6063342461171657 | .9969535215699679 |
| baseline | 1 | .6325077160493826 | 1.051525703659485 |
| online | 1 | .6800188146782611 | 1.1107752347857123 |
| movement_then_direction | 1 | .6040075218276293 | .9997381232753427 |
| balanced_linear | 1 | .5957115625958205 | .9756682672402223 |
| balanced_nonlinear | 2 | .5782400124981149 | .9698531450329232 |

All methods except balanced_nonlinear predict flat twice: up actual 1, calls 0, hits 0, missed 1, false calls 0, recall 0, precision null; down actual/calls/hits/missed/false calls all 0, precision/recall null; flat actual 1, calls 2, hits 1, missed 0, false calls 1, recall 1, precision .5. Nonlinear: up actual/calls/hits 1/1/1, missed/false calls 0/0, precision/recall 1; flat same; down all counts 0, precision/recall null. No evidence of down performance. Balanced accuracy over all three classes not estimable. 2/8 matured KR targets provisionally checked, 6 unverified; 12 US pending. All 20 daily calls were frozen (no daily abstentions); separate 20 intraday no-calls from rejected run remain; official delivery 0 for this rejected cohort, do not conflate with operational 2695/6744 attempts (39.96%). 2/2 is not a population claim or basis for selection. No learning events, model trials, selection, promotion, threshold change or operational ledger writes. This partial secondary-source arithmetic is not a validated new official score or actionable trading evidence. Raw exchange data, receipt, executable quotes, costs and untouched follow-up remain unverified. Existing errors preserved. Continue only on new evidence; no repeat of source experiments absent new cause.
