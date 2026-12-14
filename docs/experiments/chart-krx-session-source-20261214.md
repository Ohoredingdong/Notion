# New session-source evidence, 2026-12-14 KST
Pinned main 419f8615d31f018dab0a0cddde2ce7bba1cb9d35 (unchanged from preceding preservation study 35a31c24a2a59ea51b91671ad9e24c863ec7a060). Read acceptance/direction/autopilot contracts, PR146/147 and recent-daily hypothesis/results. November diagnostic 2520 rows and its original shadow cohort are consumed, no new model trial. Previous chart absolute-window trial 48921582106 and alternative-source reconciliation c09771eafa4b7520d53fdd093feeef6f3be96432 already found one Yahoo bar and divergent public series; do not repeat provider experiments.

## Newly available session evidence, not a fallback
Public Dec 14 close data collected after regular close. One comparison for 471800, not a new forecast label or machine-feed test. Values displayed in KRW and shares:
|Source|Open|High|Low|Close|Volume|
|---|---:|---:|---:|---:|---:|
|MK TV, 15:30 timestamp|19360|20500|18050|20400|1661633|
|EToday, explicitly closed Dec 14|19360|20500|18050|20400|1661633|
|Investing, historical daily|19360|20500|18090|20400|rounded 1.66M|
|Daily-stock, dated daily bar|19360|20500|18050|20400|1665649|

Sources:
- https://mmoney.mk.co.kr/stock/item?code=471800
- https://www.etoday.co.kr/market/mkt_stkinfo?varIssCd=471800
- https://kr.investing.com/equities/al-robot-co.ltd.-historical-data
- https://daily-stock.kr/stock?market=kr&symbol=471800

Independent JavaScript subtraction/ratio and Python Decimal subtraction/ratio agree: low discrepancy +40 KRW (Investing), volume discrepancy +4016 shares (Daily-stock), displayed open-to-close +5.3719008264%, previous-close return +8.2228116711% (18850 previous close). Four displayed opens/closes agree; provider lineage/independence and exchange-authenticated OHLCV are not established. Do not replace chart with these observations or infer missing historical bars.

New primary documentation: KRX all-stock price page https://data.krx.co.kr/contents/MDC/MDI/outerLoader/index.cmd?screenId=MDCSTAT015 explains that same-day close field can display delayed after-market quotes, historical OHLC is regular market 09:00–15:30, and volume/value aggregate all trades. This supports requiring explicit session and finality metadata even for KRX-branded screens; it does NOT identify the cause of any observed discrepancy. Current page exposed only table headings, no target rows. KRX official KOSDAQ daily trading API documentation https://openapi.krx.co.kr/contents/OPP/USES/service/OPPUSES002_S2.cmd?BO_ID=hZjGpkllgCBCWqeTsYFj shows authenticated service, revised 2026-01-16; no authorized data response available here. No key, request URL, authentication, subscription or account changes. No raw official data or executable quote claim. Existing chart and prior provisional eight KR target labels remain unverified and unchanged. No repeat Yahoo calls given failed earlier experiments, no new fallback implementation without authorized complete session-specific history. Stop at source disagreement.

## Current state
Pinned chart 2f0f9ccf473e6377b6a13c9757cd32dc8e984327 (generated Dec 13 18:38:54 UTC) still 107 ok/0 stale/1 unavailable relative to its stored Dec 11 cutoff, not fresh Dec 14. 471800.KQ unavailable, 0 bars, ValueError; code can reject insufficient dated closes, previous probe actually received one bar, upstream cause unknown. Actions 49230077590 failed atomic publication at Invalid stored daily price series; recovery 49230367277 not evidence of retry success; independent audit 49230367299 skipped. Last real independent audit 49158011709 confirms 423/1051 correct, 628 wrong, group gate 0/40, 2695/6744 offered and 4049 no-calls. Main core blob identities match preceding report. Rejected-stage evidence 434/1071 is already preserved separately, repeated labels not counted. Latest frozen US targets end Dec 14 21:00 UTC; KR next targets end Dec 15 06:30 UTC. Neither matured at this run. Earlier KR eight provisional outcomes already recorded; no duplicate score. No new accepted learning, no model trial, no production change, no relaxed policy, no monitor/schedule change. This note is a new source-quality diagnostic, not a predictive or pipeline repair. Timing utility not proven.
