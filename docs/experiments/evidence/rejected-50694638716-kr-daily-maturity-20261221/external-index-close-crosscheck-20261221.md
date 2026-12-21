# External closing-index cross-check, 2026-12-21 17:48 KST

Research-only appendendum; frozen report blob 81adcea317763efb524aca346505f58b5cb3c1cf at 838351326f81233079221495743ffa6e032bf6f6; operational main f9f36477453fa75699b8d83d6da8d7923bda8332. No model trial, training, new target, operational append or promotion.

Yonhap's 15:35 close report https://www.yna.co.kr/view/AKR20261221122800008?section=market-plus%2Fall gives KOSPI open 5212.94, close 5290.34 and KOSDAQ close 759.19. The 17:30 report https://futurechosun.com/archives/170370 independently reports the same closing figures (both are media reports, not independent exchange-authenticated feeds). Earlier cross-check's claim of exact KOSDAQ agreement at 759.20 is not supported by these reports.

| Symbol | Stored provider open | Stored provider close | Reported close | Frozen band % | Stored return % | Close-only sensitivity % | Frozen class | Sensitivity class |
|---|---:|---:|---:|---:|---:|---:|---|---|
| ^KQ11 | 756.8900146484375 | 759.2000122070312 | 759.19 | 1.076926009071566 | 0.3051959352 | 0.3038731265 | flat | flat |
| ^KS11 | 5212.93994140625 | 5290.33984375 | 5290.34 | 1.1931866325297662 | 1.4847648968 | 1.4847678942 | up | up |

Sensitivity keeps the original opening price and threshold and substitutes only the externally reported close. Formula 100*(close/open-1). KOSDAQ remains flat, 0.77305 percentage points inside its positive band; KOSPI remains up. No class or candidate score changes. This does not certify complete external OHLC, minute bars, execution quotes, human receipt, or data-vendor error cause. Preserve original bar and result bytes; do not substitute media figures into them.

The current 471800 public history snapshot https://kr.investing.com/equities/al-robot-co.ltd.-historical-data labels 24850 as of 14:25:32 and https://titanplus.net/stock/471800 labels 25200 as of 15:00. Neither is a certified completed-session bar. Existing collection blocker remains unresolved; do not fill missing data with those prices. US frozen daily outcomes not yet mature at this check. The two previously used KR cohorts are not new confirmation data.
