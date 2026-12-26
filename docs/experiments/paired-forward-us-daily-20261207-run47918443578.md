# US daily forward cohort — 2026-12-07 UTC / 2026-12-08 KST, outcome run 47918443578

Research-only diagnostic of newly matured, pre-issued frozen calls. No new hypothesis, tuning, refit initiated by this review, model promotion or production change. This cohort is now examined; do not reuse it as untouched confirmation.

Pinned main f22dce899c00eeecfea247a03b049697d46526ba, compared 6614bf63ea5e641efe960e310e18f9b1d8df8d75. All six prior complete original UTF-8 streams exactly match prefixes: ledger 1206→1218 (a279e3d9589a3b6e76c22e5bb5af5bae2aca3d52), outcomes 1148→1160 (8a02278d3afafca15a0d15a44371e8b2309c0aaa), deliveries 168→169 (5647deacee9fe3b5789d4f0c3c5f0d6ed4717715), learning events 1031→1043 (c19c1f907276cd5b819d19617c1dd1de94a4d13f), attempts 6624→6664 (73ad6ef90c98b3388e1715d46e2e8e6b5e7bd80f), autopilot events 179→180 (a97b0c38fa43f2ecfd9be6629b71033b35029739).
[Actual run](https://github.com/Ohoredingdong/Notion/actions/runs/47918443578) created 21:03:19 UTC, collected 40 groups, 12 newly scored/learned, 12 new next-day forecasts, 28 no-calls; public verification and screen checks succeeded. [Independent audit](https://github.com/Ohoredingdong/Notion/actions/runs/47919150315) recomputed 1043 scored, 419 correct, 0 integrity errors, 0/40 minimum sample groups. [Recovery](https://github.com/Ohoredingdong/Notion/actions/runs/47919150346) skipped, job log inaccessible (404). The first resumed run after the documented US-session coverage gap does not retrospectively restore missed slots or prove scheduler cause.

All 12 US daily targets were 2026-12-07 14:30–21:00 UTC, evaluated 21:05:01.919372 UTC. Eleven issued Dec 4 21:28:09 UTC/public verified 21:30:14.716 UTC; DOCS issued Dec 5 03:00:00.777629 UTC/public 03:01:20.689 UTC. Observation Dec 4 21:00 UTC; source receipts between observation and issue. No human receipt. Separate JS recomputation on new outcomes compared original band, stored target open/close return, original probability sums, argmax, Brier and observed→received→issued→first-public→start→end→evaluation ordering: zero mismatches. Another independent join by all learning event IDs repeated arithmetic, Brier, direction, chronology through learning and unique event key checks: zero mismatches/duplicate keys across all 1043 scored rows. This is stored-price arithmetic, not raw-exchange bar verification.

## Paired frozen results

Confusion matrix rows = actual down/flat/up, columns = predicted down/flat/up. Actual counts 1/9/2. All methods present for all 12 targets; no candidate calls fabricated. Precision and recall given as hits/calls and hits/actual respectively; zero calls = undefined precision.

| Method | Matrix | Correct | Up precision / recall | Down precision / recall | Brier | Log loss |
|---|---|---:|---|---|---:|---:|
| Incumbent | [[0,1,0],[2,5,2],[0,1,1]] | 6/12 | 1/3; 1/2 | 0/2; 0/1 | .59889827 | .99888765 |
| Frozen frequency | [[0,1,0],[0,4,5],[0,2,0]] | 4/12 | 0/5; 0/2 | undefined; 0/1 | .64646859 | 1.06739579 |
| Adaptive | [[0,0,1],[2,6,1],[0,1,1]] | 7/12 | 1/3; 1/2 | 0/2; 0/1 | .56994186 | .93910711 |
| Movement then direction | [[0,1,0],[1,8,0],[0,2,0]] | 8/12 | undefined; 0/2 | 0/1; 0/1 | .57434051 | .96785837 |
| Balanced linear | [[0,1,0],[4,4,1],[0,1,1]] | 5/12 | 1/2; 1/2 | 0/4; 0/1 | .62464082 | 1.03714848 |
| Balanced nonlinear | [[0,1,0],[4,5,0],[1,0,1]] | 6/12 | 1/1; 1/2 | 0/5; 0/1 | .64876387 | 1.07116066 |

Symbol-level results (D/F/U; returns and bands in percent, rounded for display only; exact values remain in pinned source):

| Symbol | Return | Band | Actual | Incumbent | Frequency | Adaptive | Movement | Linear | Nonlinear |
|---|---:|---:|---|---|---|---|---|---|---|
| AAPL | .183471 | .404069 | F | U | U | U | F | D | D |
| AMZN | -.310479 | .859984 | F | U | U | F | F | U | F |
| EXLS | -1.728980 | .605414 | D | F | F | U | F | F | F |
| FN | 1.460517 | 2.716493 | F | F | F | F | F | F | F |
| META | 1.966129 | 1.027908 | U | F | F | F | F | F | U |
| MSFT | .455654 | .562773 | F | D | F | D | D | D | F |
| NVDA | .979930 | 2.950274 | F | F | U | F | F | F | F |
| ON | -.975687 | 1.795534 | F | F | U | F | F | F | F |
| TSLA | -.671863 | 1.370318 | F | F | F | D | F | F | D |
| ^GSPC | -.503645 | .599884 | F | D | F | F | F | D | D |
| ^IXIC | -.393480 | .830689 | F | F | U | F | F | D | D |
| DOCS | 1.791754 | .857239 | U | U | F | U | F | U | D |

All models missed EXLS, adaptive called the opposite direction. Movement's 8/12 derives entirely from flat: both real rises and the fall missed. Adaptive's one extra correct versus incumbent is a flat call, not a directional recall improvement. Nonlinear captured META but missed DOCS, increased false-down calls and worsened probability loss. This reproduces directional collapse/low recall symptom, not an identified causal software error. One correlated date only; no causal model change supported. No new candidate experiment; one prior recipe trial total in #147. 2520 prior historical targets and 20 already-scored research shadows are used, not untouched. Original artifact 13750188846 metadata still unexpired until Dec 10 09:25:39 UTC, matching previous digest; ZIP not re-downloaded, no duplicate scoring.

## Full operational evidence (kept separate from prior historical and shadow experiments)

Overall confusion matrix [[44,230,65],[55,341,53],[23,198,34]], 419/1043 = 40.172579%, 624 wrong, Brier .6560745511. Up 34/152 precision and 34/255 recall (118 false, 221 missed); down 44/122 precision and 44/339 recall (78 false, 295 missed); flat 341/769 precision, 341/449 recall. Version 1.0 matrix [[13,44,24],[9,45,14],[7,41,11]] (69/208); version 1.1 [[31,186,41],[46,296,39],[16,157,23]] (350/835). Different periods, not matched proof of improvement. 2663/6664 raw attempt calls, 4001 no-calls; 1183 distinct referenced IDs. Census: 1043 scored, 21 later reissues, 22 overlap exclusions, 36 matured missing, 76 public not timely, 20 pending. Raw attempt provision not equivalent to user signal receipt. Minimum groups 0/40, independent official exchange/quotes, actual receipt, cost-after risk/edge and unused follow-up unverified. No safety/strict-green, original data, other monitors or scheduling changes. timing_utility=not_proven.
