# Post-close external price cross-check — 2026-12-09
Pinned main 8d53a22a1897337e31ed0d00928350682499d482. Parent research record 30ea3563188a9caa775509c97204247ada01879c, docs/experiments/kr-daily-rejected-48256284814-20261209.md. Read the three timing policies, PR146/147 and preregistration/results. No new recipe or model fitting; the 2520 historical targets and previously evaluated 20 November shadows are used evidence. No new target is scored in this run.

New evidence: six equity opens and closes previously lacked external corroboration. Retrieved EToday market pages explicitly marked session closed 2026.12.09; compared to the prior artifact-derived record and independently computed returns from the retrieved prices in JavaScript. Original exact band is unchanged; the band displayed in the prior note is rounded to eight decimals, far from the decision boundary in every case.

| Symbol | Open | Close | Return % | Original band % (rounded) | Recomputed label | Original call |
|---|---:|---:|---:|---:|---|---|
| 000660.KS |1238000|1229000|-0.726979|1.88502189|flat|flat|
| 005380.KS |265500|274500|3.389831|1.26890147|up|down|
| 005930.KS |182800|182400|-0.218818|1.51134389|flat|flat|
| 035420.KS |161500|163700|1.362229|1.04182364|up|down|
| 207940.KS |1354000|1430000|5.612999|0.80787023|up|up|
| 403870.KQ |40650|40500|-0.369004|2.23741118|flat|flat|

All six external price pairs and labels match prior record. Combined with earlier two index cross-checks, eight of eight have public-price corroboration, not raw exchange authentication. Sources:
- https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=000660
- https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=005380
- https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=005930
- https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=035420
- https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=207940
- https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=403870
Additional corroboration: https://dapbutter.com/posts/kr-close-2026-12-09 confirms Samsung Electronics and SK Hynix open/close, Hyundai and Samsung Biologics close; https://market.edaily.co.kr/stock/035420/ explicitly separates NAVER regular close 163700 from headline price 163800. Do not use post-close headline price. https://daily-stock.kr/stock?market=kr&symbol=005380 shows 274000 at 16:59:24, not accepted as KRX regular close. https://pflowmoney.com/domestic/403870 has inconsistent 15:15 current quote and daily table close, neither treated as completed session. No assumption that these sites have mutually independent upstream feeds. No claim of actual receipt or executable quote.

Latest visible run list still ends at 48256676579 (Pages success, no forecast improvement). Prospective 48256284814 job 148138701045 remains failed at the daily-series publication audit; 48256591125 recovery log explicitly refuses blind rerun; 48256591103 independent job skipped. Last retrieved actual audit 48046548389 job 147409086576 gives 423/1051, 628 wrong, 0/40 sample-gate groups; main ledger/outcomes/deliveries/learning events/state/attempts blob identities match the previous notes. Current source/controller state remains dated Dec 8 07:05 UTC. Prior latest research record contains all candidate metrics and research-only totals; no duplicate calculation as new performance. US targets Dec 9 14:30 UTC start and KR targets Dec 10 00:00 UTC start are still future at this review. No new causal code defect or independent unused verification window; no model changes, learning, promotion, production publishing, policy or monitor modifications. This note alone is appended on a separate branch. Official raw trade/quote evidence, human receipt, after-cost edge and untouched confirmation remain missing. Timing utility not_proven.
