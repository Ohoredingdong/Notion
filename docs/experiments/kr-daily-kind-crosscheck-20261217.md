# KRX KIND closing-price cross-check — 2026-12-17 17:48 KST

Pinned main b3090be5f6e1f43dbcd42307332f9f922e681fe6. Read acceptance, specialists, bounded-autopilot, merged PR146, open PR147, preregistration/results and prior daily close research. Nov10 artifact listing empty; 2520 historical targets already used. No new model recipe or candidate selection. The six KR daily targets frozen in 3698621c8d47b334d363c98a20cfb2f6f75d48e0 docs/experiments/rejected-49932260958-daily-evidence-20261217.md are evaluated using the exact saved projection, not reconstructed probabilities. Target 2026-12-17 09:00–15:30 KST. Original archive digest and IDs retained in that record; archive not redownloaded here. Research-only comparison, not public delivery or a ledger append.

## Newly obtained evidence

KRX KIND public display has explicit 15:30:10–30 KST closing timestamps, open/high/low/close and volume for all six. Cross-check Stock Analysis December 17 daily tables: all six OHLC agree exactly; volumes disagree in all six, so no claim of authenticated raw trade/quote or equivalent volume sessions. No substitution into operational charts. The two earlier provisional flat labels are corroborated at public display level, four additional labels now available. Sources retrieved this run:
- 000660.KS: https://kind.krx.co.kr/common/stockprices.do?isurCd=00066&method=searchStockPricesMain ; https://stockanalysis.com/quote/krx/000660/history/
- 005380.KS: https://kind.krx.co.kr/common/stockprices.do?isurCd=00538&method=searchStockPricesMain ; https://stockanalysis.com/quote/krx/005380/history/
- 005930.KS: https://kind.krx.co.kr/common/stockprices.do?isurCd=00593&method=searchStockPricesMain ; https://stockanalysis.com/quote/krx/005930/history/
- 035420.KS: https://kind.krx.co.kr/common/stockprices.do?isurCd=03542&method=searchStockPricesMain ; https://stockanalysis.com/quote/krx/035420/history/
- 207940.KS: https://kind.krx.co.kr/common/stockprices.do?isurCd=20794&method=searchStockPricesMain ; https://stockanalysis.com/quote/krx/207940/history/
- 403870.KQ: https://kind.krx.co.kr/common/stockprices.do?isurCd=40387&method=searchStockPricesMain ; https://stockanalysis.com/quote/kosdaq/403870/history/
KIND query for 47180 failed; do not fabricate its history or repeat failed Yahoo window trial. Prior chart root cause unresolved.

|Symbol|Open|High|Low|Close|KIND volume|Other volume|Open-to-close %|Original band %|Actual|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
|000660.KS|1240000|1244000|1208000|1224000|2370454|2569456|-1.2903225806451613|1.8527411215011076|flat|
|005380.KS|269000|270000|260000|265000|332385|388190|-1.486988847583643|1.2356292087691179|down|
|005930.KS|180700|181000|176200|179000|16836503|18565445|-0.9407858328721638|1.509455227228967|flat|
|035420.KS|149200|149700|146000|149200|778485|856522|0|0.9741357763008922|flat|
|207940.KS|1401000|1420000|1384000|1405000|37040|45282|0.28551034975017847|1.0397962770071787|flat|
|403870.KQ|42850|43700|42000|43600|1228197|1216403|1.750291715285881|2.011892355231239|flat|

Independent of model code, JS floating-point return classification and separate BigInt cross-multiplication of exact decimal band and integer prices agreed 6/6. Fixed vectors from original projection, argmax; no retuning. Actual counts down/flat/up = 1/5/0. Each model has six calls; original stage availability 18/40, 22 no-call, rejected public delivery 0/40. All six missed the one material decline (Hyundai); all up calls, if any, false. Up recall NA, not 100%. This is public-price corroborated research-only performance, not an exchange raw-price audit or untouched promotion test.

|Model|Correct/6|Wrong|Down calls/hits/missed/false/recall/precision|Up calls/hits/missed/false/recall/precision|Flat calls/hits/missed/false/recall/precision|Brier|Log loss|
|---|---:|---:|---|---|---|---:|---:|
|incumbent|4|2|0/0/1/0/0.0%/NA|1/0/0/1/NA/0.0%|5/4/1/1/80.0%/80.0%|0.516448663|0.886819365|
|frequency|3|3|2/0/1/2/0.0%/0.0%|0/0/0/0/NA/NA|4/3/2/1/60.0%/75.0%|0.640234387|1.058143488|
|adaptive|3|3|1/0/1/1/0.0%/0.0%|1/0/0/1/NA/0.0%|4/3/2/1/60.0%/75.0%|0.610249238|1.018980043|
|movement_then_direction|4|2|0/0/1/0/0.0%/NA|1/0/0/1/NA/0.0%|5/4/1/1/80.0%/80.0%|0.505956390|0.867601263|
|balanced_linear|4|2|0/0/1/0/0.0%/NA|1/0/0/1/NA/0.0%|5/4/1/1/80.0%/80.0%|0.550993882|0.932669787|
|balanced_nonlinear|3|3|1/0/1/1/0.0%/0.0%|1/0/0/1/NA/0.0%|4/3/2/1/60.0%/75.0%|0.639543674|1.060163497|

|Symbol|Frozen ID|Calls incumbent/frequency/adaptive/movement/linear/nonlinear|
|---|---|---|
|000660.KS|3ac42894da488b527ac1ca40d868d8759482c11699f1d13d5ed374c2a750bc72|flat/flat/flat/flat/flat/flat|
|005380.KS|54782594f7632b8657b72c94d6e22b003f5da5a59436706a54f8f4a94edac631|flat/flat/flat/flat/flat/flat|
|005930.KS|20301eb75aa6da1737f9bc92e5d2c561671fd1ed8ab05f4788fe3c05ea0edf17|flat/flat/flat/flat/flat/flat|
|035420.KS|7292d24abdb11f4c9cb91de3e17d6e051bbd13f1860f3fac9929d880dea561b3|up/flat/up/up/up/up|
|207940.KS|64205d46630aeff4ca72dfcf59a6842736ba9ce5c8992262ea79c45fe19a092a|flat/down/flat/flat/flat/down|
|403870.KQ|433f4df46dc7b35f38102544105dbd4c4be918a35e75b7656bfddade6bb46de6|flat/down/down/flat/flat/flat|

## Decision
No candidate demonstrates bidirectional improvement. No three-class balanced accuracy claim with missing actual up class; six same-session targets cannot establish independent group thresholds. Twelve US daily targets and eight new KR next-session targets not matured at cutoff. Precise intraday bars and raw executable quotes remain unverified. No new recipe, no duplicate learning, no replacement, no production change. Latest forecast run 50003392904 research/screen success but publication failed Invalid stored daily price series. Triggered independent audit 50003728440 skipped; recovery 50003728654 completed, no repair established. Last successful audit 49967317808: 423/1051, 628 wrong, up 38/263 actual and 38/156 calls, down 44/339 actual and 44/122 calls. Pinned ledger/outcomes/deliveries/learning events/attempts blob IDs unchanged from previous record. Full historical ledger was sampled, not independently reprocessed this run. No change to strict-green, source checks, alerts or monitor. Timing utility not proven.