# 2026-12-22 10:48 KST — incremental closed-session provider evidence (research only)

Pinned main 112b14c8df427010ad1a1ba127da463b3c7781b8. Compared previous f9a2c8e7b6facb4fe5dfca88656e3b61a3949a88: only commodities-data.json and stock-radar-health.json changed. Core forecast/learning timestamps Dec8; chart blob 92f52a5e4434df591959bb7791db704a3fb1f8c2 unchanged. Read three acceptance documents, PR146/147 and original experiment docs, prior endpoint note f08cecf9ed5344759eee11c895832339f082fb56. Original 2520 historical rows are consumed; no new recipe. PR147 still draft research, not promoted.

Actual independent audit 50947177310 job 157277413697 completed arithmetic, row accounting, learning and coverage checks: 423/1051, 0/40 groups at minimum gate; 1226 ledger rows, 1168 outcomes, 21 reissues, 22 overlaps, 56 missing, 76 untimely public; 6744 attempts, 2695 prediction attempts, 4049 no calls, 39.96% raw scheduler call rate, not actual opportunity coverage. No human receipt, executable quotes, cost-after-execution edge or untouched confirmation. This is not external market verification. Actual prospective run 50905018072 job 157134866543 stage 434/1071 rejected at atomic publish (Invalid stored daily price series); no public verification or new learning credit. Accuracy audit 50922964894 job 157196009557 failed same guard. Recovery run 50905427799 is not a successful model publication. No new upstream exception payload. 471800 external Dec21 closed OHLC agrees 25500/25900/23700/25000 on Investing and AlphaSquare, but AlphaSquare explicitly after-hours snapshot and StockAnalysis 13:50 is incomplete. https://kr.investing.com/equities/al-robot-co.ltd.-historical-data https://alphasquare.co.kr/home/stock-information?code=471800 https://stockanalysis.com/quote/kosdaq/471800/history/ . No certified history, no collector patch or duplicate experiment.

## New evidence, no accepted operational scores
Read original 20-row append 3a988df9d32394f3d5ba80c5753d246ad3a3978a/docs/experiments/evidence/rejected-50715516412-50715802047/50715516412-stock-forecast-ledger.jsonl, blob c12faafda5aa06a081f76a5216e68c80a2e04293, select exact 12 Dec21 US daily targets (14:30–21:00 UTC). All original IDs, bands and active vectors match prior note; chronology and all 72 vectors pass; no delivery verified. Prior six provisional rows carried without claiming newly observed prices. Newly available explicit closed daily Yahoo rows NVDA, S&P 500 and Nasdaq Composite extend provisional coverage 6/12 to 9/12. NVDA closing value 141.44 corroborated by Investing, opens 144.97/145.01/145.02 differ but all classifications flat at original 3.09756% band. Prior MarketWatch close conflict remains documented, no exchange-authenticated prices. S&P/Nasdaq closes corroborated by AP and Yonhap https://apnews.com/article/716b4025c51d5d07e58a6dbe9dd2dd18 https://www.yna.co.kr/view/AKR20261222009300072 ; opens vendor-only. Both index calculations previously noted as mixed-source diagnostic; new evidence is explicit closed daily row, not new target. S&P previous-close headline rise is not open-to-close target; remains false up call. DOCS 15:12 snapshot https://markets.financialcontent.com/stocks/quote?Symbol=NY%3ADOCS ; EXLS EOD header 44.40 but no same-day full row and conflicting 44.43 Investing https://chartexchange.com/symbol/nasdaq-exls/historical/ https://ng.investing.com/equities/exlservice-holdin-historical-data ; FN 15:36 TwelveData and ambiguous Investing https://twelvedata.com/markets/426615/stock/nyse/fn/historical-data https://www.investing.com/equities/fabrinet-historical-data ; remain missing. Separate 12 matured intraday targets lack exact bars, no substitution. KR Dec22 daily not mature until 15:30 KST; US Dec22 daily not mature until Dec23 06:00 KST.

Two algebraically distinct threshold calculations agree for every available pair; direction from original probability argmax; Brier and full diagnostic confusion matrices computed from frozen vectors only. The 9-row conditional metrics below explicitly exclude three unavailable labels, not full-cohort score, not selection evidence, no comparison-based tuning or inference. No new accepted scores, training, model experiments, promotion, operational append, thresholds or orders. Missing labels remain null. New evidence document only.

```json
{
  "rows": [
    {
      "symbol": "AAPL",
      "id": "f32fd5d3e5b93f00a9aa9f9ebfe798349a852376ea71b6db52e894d75f660a35",
      "issued": "2026-12-21T02:38:46.927354+00:00",
      "band": 0.4950566781444559,
      "prices": {
        "open": 336.21,
        "close": 342.01,
        "source": "https://finance.yahoo.com/quote/AAPL/history/",
        "carried_from_prior_note": true
      },
      "return_pct": 1.72511228101484,
      "actual_diagnostic": "up",
      "calls": {
        "active": "up",
        "frozen_baseline": "up",
        "adaptive": "up",
        "movement_then_direction": "flat",
        "balanced_linear": "up",
        "balanced_nonlinear": "down"
      },
      "probabilities": {
        "active": {
          "down": 0.269742541760932,
          "flat": 0.2521369378325074,
          "up": 0.4781205204065606
        },
        "frozen_baseline": {
          "down": 0.2884097035040431,
          "flat": 0.34097035040431267,
          "up": 0.3706199460916442
        },
        "adaptive": {
          "down": 0.2920912562334472,
          "flat": 0.22780930108036465,
          "up": 0.48009944268618804
        },
        "movement_then_direction": {
          "down": 0.3012044684950624,
          "flat": 0.36369233105612103,
          "up": 0.33510320044881653
        },
        "balanced_linear": {
          "down": 0.34882475353865194,
          "flat": 0.23482083369081722,
          "up": 0.4163544127705308
        },
        "balanced_nonlinear": {
          "down": 0.38964105279770206,
          "flat": 0.2581639589899834,
          "up": 0.35219498821231465
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "AMZN",
      "id": "3ef1c7710a7b4093e596f1ecd480d5dd3739690f708efd8b86c07aca49f89904",
      "issued": "2026-12-21T02:38:46.931769+00:00",
      "band": 0.7688724613541398,
      "prices": {
        "open": 267.86,
        "close": 269.62,
        "source": "https://finance.yahoo.com/quote/AMZN/history/",
        "carried_from_prior_note": true
      },
      "return_pct": 0.6570596580303123,
      "actual_diagnostic": "flat",
      "calls": {
        "active": "flat",
        "frozen_baseline": "up",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "down"
      },
      "probabilities": {
        "active": {
          "down": 0.33020090774485417,
          "flat": 0.3372126941121594,
          "up": 0.33258639814298646
        },
        "frozen_baseline": {
          "down": 0.330188679245283,
          "flat": 0.33423180592991913,
          "up": 0.33557951482479786
        },
        "adaptive": {
          "down": 0.32889377761687083,
          "flat": 0.3670824943533164,
          "up": 0.30402372802981276
        },
        "movement_then_direction": {
          "down": 0.2738895231897181,
          "flat": 0.44938378964860615,
          "up": 0.2767266871616757
        },
        "balanced_linear": {
          "down": 0.3300170359246123,
          "flat": 0.3416197956969175,
          "up": 0.32836316837847024
        },
        "balanced_nonlinear": {
          "down": 0.3733239103211613,
          "flat": 0.29781878839690906,
          "up": 0.32885730128192964
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "DOCS",
      "id": "0989c5844eb3e93eec8ae7d0d6947534ee518d993293e6bf8fec9736399dfc66",
      "issued": "2026-12-21T02:38:46.930687+00:00",
      "band": 0.9230711076239095,
      "prices": null,
      "return_pct": null,
      "actual_diagnostic": null,
      "calls": {
        "active": "flat",
        "frozen_baseline": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "down",
        "balanced_nonlinear": "down"
      },
      "probabilities": {
        "active": {
          "down": 0.33387049912082123,
          "flat": 0.3822179865630463,
          "up": 0.28391151431613243
        },
        "frozen_baseline": {
          "down": 0.3045822102425876,
          "flat": 0.37870619946091644,
          "up": 0.316711590296496
        },
        "adaptive": {
          "down": 0.26729086322213513,
          "flat": 0.45415435949796895,
          "up": 0.2785547772798959
        },
        "movement_then_direction": {
          "down": 0.2929414958068457,
          "flat": 0.44926175236082455,
          "up": 0.2577967518323297
        },
        "balanced_linear": {
          "down": 0.35043575261223026,
          "flat": 0.348120709462427,
          "up": 0.3014435379253426
        },
        "balanced_nonlinear": {
          "down": 0.36582314562009094,
          "flat": 0.3195425335603354,
          "up": 0.31463432081957365
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "EXLS",
      "id": "e215219abbe022d8d24cfa23ff21dd8ea8a5e91129ccedd7ce76cd62dc5e81ac",
      "issued": "2026-12-21T02:38:46.931232+00:00",
      "band": 0.6320504347846184,
      "prices": null,
      "return_pct": null,
      "actual_diagnostic": null,
      "calls": {
        "active": "flat",
        "frozen_baseline": "up",
        "adaptive": "up",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "down"
      },
      "probabilities": {
        "active": {
          "down": 0.3172473198719789,
          "flat": 0.37393328658961633,
          "up": 0.3088193935384048
        },
        "frozen_baseline": {
          "down": 0.3288409703504043,
          "flat": 0.33423180592991913,
          "up": 0.33692722371967654
        },
        "adaptive": {
          "down": 0.32581121801485624,
          "flat": 0.2708066612455262,
          "up": 0.4033821207396176
        },
        "movement_then_direction": {
          "down": 0.2756736082637391,
          "flat": 0.44486114936608295,
          "up": 0.2794652423701779
        },
        "balanced_linear": {
          "down": 0.3153697487024502,
          "flat": 0.37713474341773756,
          "up": 0.3074955078798122
        },
        "balanced_nonlinear": {
          "down": 0.3461998648539599,
          "flat": 0.33106639772279406,
          "up": 0.322733737423246
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "FN",
      "id": "7b52b6325e04d983ed137a66db561dd9d698ab256f7d6073e01b4236094123bd",
      "issued": "2026-12-21T02:38:46.930156+00:00",
      "band": 2.5459689154508083,
      "prices": null,
      "return_pct": null,
      "actual_diagnostic": null,
      "calls": {
        "active": "flat",
        "frozen_baseline": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "probabilities": {
        "active": {
          "down": 0.27260433107792303,
          "flat": 0.4540226915507906,
          "up": 0.27337297737128635
        },
        "frozen_baseline": {
          "down": 0.29514824797843664,
          "flat": 0.3948787061994609,
          "up": 0.30997304582210244
        },
        "adaptive": {
          "down": 0.42803511266684735,
          "flat": 0.48971111684857527,
          "up": 0.08225377048457755
        },
        "movement_then_direction": {
          "down": 0.2842377882941835,
          "flat": 0.454571077914818,
          "up": 0.2611911337909985
        },
        "balanced_linear": {
          "down": 0.29547729224352737,
          "flat": 0.4385844135090327,
          "up": 0.2659382942474399
        },
        "balanced_nonlinear": {
          "down": 0.28610296525116097,
          "flat": 0.38788629932089647,
          "up": 0.32601073542794257
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "META",
      "id": "74d1df9794eaa3f4a1f282b2b7a3a2bdfbdb4153fc77fa3e253423fc602ba587",
      "issued": "2026-12-21T02:38:46.932847+00:00",
      "band": 1.0922403290119058,
      "prices": {
        "open": 725.08,
        "close": 722.49,
        "source": "https://finance.yahoo.com/quote/META/history/",
        "carried_from_prior_note": true
      },
      "return_pct": -0.3572019639212276,
      "actual_diagnostic": "flat",
      "calls": {
        "active": "flat",
        "frozen_baseline": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "probabilities": {
        "active": {
          "down": 0.2455172805327084,
          "flat": 0.4491366649711279,
          "up": 0.3053460544961638
        },
        "frozen_baseline": {
          "down": 0.29514824797843664,
          "flat": 0.36792452830188677,
          "up": 0.33692722371967654
        },
        "adaptive": {
          "down": 0.14196414376424407,
          "flat": 0.7348960021908714,
          "up": 0.12313985404488467
        },
        "movement_then_direction": {
          "down": 0.2034429832309087,
          "flat": 0.5699051387777864,
          "up": 0.22665187799130493
        },
        "balanced_linear": {
          "down": 0.27901249370776515,
          "flat": 0.41047150647965347,
          "up": 0.3105159998125814
        },
        "balanced_nonlinear": {
          "down": 0.31804032010369426,
          "flat": 0.3788182820554672,
          "up": 0.3031413978408386
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "MSFT",
      "id": "dcb23dcd530f6147268791298af7f24c17570ac1ade8c3b60a2cc029372348c4",
      "issued": "2026-12-21T02:38:46.928393+00:00",
      "band": 0.8397404288038212,
      "prices": {
        "open": 460.44,
        "close": 458.76,
        "source": "https://finance.yahoo.com/quote/MSFT/history/?d=1204",
        "carried_from_prior_note": true
      },
      "return_pct": -0.3648683867604863,
      "actual_diagnostic": "flat",
      "calls": {
        "active": "down",
        "frozen_baseline": "flat",
        "adaptive": "up",
        "movement_then_direction": "flat",
        "balanced_linear": "down",
        "balanced_nonlinear": "up"
      },
      "probabilities": {
        "active": {
          "down": 0.3468917767480835,
          "flat": 0.3168775704939994,
          "up": 0.3362306527579171
        },
        "frozen_baseline": {
          "down": 0.3086253369272237,
          "flat": 0.3477088948787062,
          "up": 0.3436657681940701
        },
        "adaptive": {
          "down": 0.3805437680708716,
          "flat": 0.22966617825190347,
          "up": 0.389790053677225
        },
        "movement_then_direction": {
          "down": 0.3233124759312089,
          "flat": 0.3985468688915914,
          "up": 0.2781406551771998
        },
        "balanced_linear": {
          "down": 0.36524714478687376,
          "flat": 0.3201902905404764,
          "up": 0.3145625646726499
        },
        "balanced_nonlinear": {
          "down": 0.3041712290674318,
          "flat": 0.30280781695991005,
          "up": 0.39302095397265824
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "NVDA",
      "id": "c9a065c4aa6db51daebe9eed6953195b0195ca60fcee698d7363163e135a8bdd",
      "issued": "2026-12-21T02:38:46.929050+00:00",
      "band": 3.097561190606107,
      "prices": {
        "open": 145.01,
        "close": 141.44,
        "source": "https://finance.yahoo.com/quote/NVDA/history/?trk=public_post_comment-text",
        "alternatives": [
          {
            "open": 144.97,
            "close": 141.44,
            "source": "https://www.investing.com/equities/nvidia-corp-historical-data?p=NVDA"
          },
          {
            "open": 145.02,
            "close": 141.44,
            "source": "https://kr.investing.com/equities/nvidia-corp-historical-data"
          }
        ]
      },
      "return_pct": -2.461899179366933,
      "actual_diagnostic": "flat",
      "calls": {
        "active": "flat",
        "frozen_baseline": "up",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "probabilities": {
        "active": {
          "down": 0.22657751544724022,
          "flat": 0.5877843031596698,
          "up": 0.18563818139308996
        },
        "frozen_baseline": {
          "down": 0.3086253369272237,
          "flat": 0.33692722371967654,
          "up": 0.35444743935309975
        },
        "adaptive": {
          "down": 0.07103011782144655,
          "flat": 0.7451882560268671,
          "up": 0.18378162615168636
        },
        "movement_then_direction": {
          "down": 0.26996442193336023,
          "flat": 0.4949646321643575,
          "up": 0.23507094590228236
        },
        "balanced_linear": {
          "down": 0.25254359789505093,
          "flat": 0.5389517843767323,
          "up": 0.2085046177282168
        },
        "balanced_nonlinear": {
          "down": 0.30802512801274434,
          "flat": 0.3553564597887982,
          "up": 0.3366184121984575
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "ON",
      "id": "0d3e92a5f7bc3bd8bfb5937a0f7fda218e6b94fe10de23a1cde422b3f64e381d",
      "issued": "2026-12-21T02:38:46.929601+00:00",
      "band": 1.8910706938856887,
      "prices": {
        "open": 71.28,
        "close": 71.07,
        "source": "https://www.investing.com/equities/on-semiconductor-historical-data",
        "carried_from_prior_note": true
      },
      "return_pct": -0.294612794612803,
      "actual_diagnostic": "flat",
      "calls": {
        "active": "flat",
        "frozen_baseline": "up",
        "adaptive": "down",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "probabilities": {
        "active": {
          "down": 0.3849449258002558,
          "flat": 0.41902400768729,
          "up": 0.19603106651245425
        },
        "frozen_baseline": {
          "down": 0.3194070080862534,
          "flat": 0.3328840970350404,
          "up": 0.3477088948787062
        },
        "adaptive": {
          "down": 0.6262492085426175,
          "flat": 0.21392480605708494,
          "up": 0.15982598540029755
        },
        "movement_then_direction": {
          "down": 0.32545611735067087,
          "flat": 0.4110043758668894,
          "up": 0.26353950678243965
        },
        "balanced_linear": {
          "down": 0.382631293321427,
          "flat": 0.39620730138885135,
          "up": 0.2211614052897217
        },
        "balanced_nonlinear": {
          "down": 0.3462306782087605,
          "flat": 0.3651321910300333,
          "up": 0.28863713076120623
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "TSLA",
      "id": "a870c32fd87f2feab5f2934f4ed370acb5e21bd6047c928456300c2ee5e0ed89",
      "issued": "2026-12-21T02:38:46.932319+00:00",
      "band": 1.606779937233148,
      "prices": {
        "open": 401.52,
        "close": 391.54,
        "source": "https://finance.yahoo.com/quote/TSLA/history/?.tsrc=fin-srch&p=TSLA",
        "carried_from_prior_note": true
      },
      "return_pct": -2.4855548914126224,
      "actual_diagnostic": "down",
      "calls": {
        "active": "flat",
        "frozen_baseline": "flat",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "down"
      },
      "probabilities": {
        "active": {
          "down": 0.2937889202805182,
          "flat": 0.4598260818077748,
          "up": 0.24638499791170718
        },
        "frozen_baseline": {
          "down": 0.33827493261455527,
          "flat": 0.33962264150943394,
          "up": 0.3221024258760108
        },
        "adaptive": {
          "down": 0.25177770572307423,
          "flat": 0.586536775777739,
          "up": 0.1616855184991868
        },
        "movement_then_direction": {
          "down": 0.2893545564951036,
          "flat": 0.45650473444873774,
          "up": 0.2541407090561586
        },
        "balanced_linear": {
          "down": 0.3265323703295734,
          "flat": 0.4030679490111668,
          "up": 0.2703996806592598
        },
        "balanced_nonlinear": {
          "down": 0.34522860805960026,
          "flat": 0.3187589443415672,
          "up": 0.3360124475988325
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "^GSPC",
      "id": "708c83e4051b06ebc1e8e2363b2e0374dc20b62b8fa6f2fd21dd7078ec35c336",
      "issued": "2026-12-21T02:38:46.924549+00:00",
      "band": 0.6476329556841407,
      "prices": {
        "open": 7345.25,
        "close": 7349.16,
        "source": "https://finance.yahoo.com/quote/%5EGSPC/history/"
      },
      "return_pct": 0.05323168033763981,
      "actual_diagnostic": "flat",
      "calls": {
        "active": "up",
        "frozen_baseline": "flat",
        "adaptive": "up",
        "movement_then_direction": "flat",
        "balanced_linear": "up",
        "balanced_nonlinear": "up"
      },
      "probabilities": {
        "active": {
          "down": 0.28107033122874153,
          "flat": 0.3365958220971745,
          "up": 0.3823338466740839
        },
        "frozen_baseline": {
          "down": 0.27088948787061995,
          "flat": 0.3746630727762803,
          "up": 0.35444743935309975
        },
        "adaptive": {
          "down": 0.25913539130714325,
          "flat": 0.36315155288797146,
          "up": 0.3777130558048853
        },
        "movement_then_direction": {
          "down": 0.304585895482688,
          "flat": 0.37015204345043773,
          "up": 0.3252620610668742
        },
        "balanced_linear": {
          "down": 0.33474692364776204,
          "flat": 0.3001003123787529,
          "up": 0.36515276397348506
        },
        "balanced_nonlinear": {
          "down": 0.3247378472139234,
          "flat": 0.3244907616953036,
          "up": 0.35077139109077293
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    },
    {
      "symbol": "^IXIC",
      "id": "52d5be3c0ec87ba82ce3940c0de0696c0768b73bb829e191a96a687aefbc03b1",
      "issued": "2026-12-21T02:38:46.925147+00:00",
      "band": 0.8758506307954729,
      "prices": {
        "open": 25069.1,
        "close": 25017.28,
        "source": "https://finance.yahoo.com/quote/%5EIXIC/history/?trk=article-ssr-frontend-pulse_little-text-block"
      },
      "return_pct": -0.20670865727130394,
      "actual_diagnostic": "flat",
      "calls": {
        "active": "flat",
        "frozen_baseline": "up",
        "adaptive": "flat",
        "movement_then_direction": "flat",
        "balanced_linear": "flat",
        "balanced_nonlinear": "flat"
      },
      "probabilities": {
        "active": {
          "down": 0.30626833540506,
          "flat": 0.3941948894889364,
          "up": 0.29953677510600357
        },
        "frozen_baseline": {
          "down": 0.29649595687331537,
          "flat": 0.3436657681940701,
          "up": 0.35983827493261455
        },
        "adaptive": {
          "down": 0.26255696793940164,
          "flat": 0.3985074183179044,
          "up": 0.3389356137426939
        },
        "movement_then_direction": {
          "down": 0.28488400554274357,
          "flat": 0.43491620436772044,
          "up": 0.2801997900895361
        },
        "balanced_linear": {
          "down": 0.33020232919128967,
          "flat": 0.36381166464356723,
          "up": 0.30598600616514304
        },
        "balanced_nonlinear": {
          "down": 0.29541274173032595,
          "flat": 0.38457737213957366,
          "up": 0.32000988613010034
        }
      },
      "delivery_verified": false,
      "official_exchange_verified": false
    }
  ],
  "partial_metrics": {
    "active": {
      "known": 9,
      "missing": 3,
      "correct": 6,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          1,
          5,
          1
        ],
        [
          0,
          0,
          1
        ]
      ],
      "brier": 0.5545759619771305,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 1,
          "hits": 0,
          "misses": 1,
          "false_calls": 1,
          "recall": 0,
          "precision": 0
        },
        "flat": {
          "actual": 7,
          "calls": 6,
          "hits": 5,
          "misses": 2,
          "false_calls": 1,
          "recall": 0.7142857142857143,
          "precision": 0.8333333333333334
        },
        "up": {
          "actual": 1,
          "calls": 2,
          "hits": 1,
          "misses": 0,
          "false_calls": 1,
          "recall": 1,
          "precision": 0.5
        }
      }
    },
    "frozen_baseline": {
      "known": 9,
      "missing": 3,
      "correct": 4,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          0,
          3,
          4
        ],
        [
          0,
          0,
          1
        ]
      ],
      "brier": 0.6359058872154534,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 0,
          "hits": 0,
          "misses": 1,
          "false_calls": 0,
          "recall": 0,
          "precision": null
        },
        "flat": {
          "actual": 7,
          "calls": 4,
          "hits": 3,
          "misses": 4,
          "false_calls": 1,
          "recall": 0.42857142857142855,
          "precision": 0.75
        },
        "up": {
          "actual": 1,
          "calls": 5,
          "hits": 1,
          "misses": 0,
          "false_calls": 4,
          "recall": 1,
          "precision": 0.2
        }
      }
    },
    "adaptive": {
      "known": 9,
      "missing": 3,
      "correct": 5,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          1,
          4,
          2
        ],
        [
          0,
          0,
          1
        ]
      ],
      "brier": 0.5816511550479687,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 1,
          "hits": 0,
          "misses": 1,
          "false_calls": 1,
          "recall": 0,
          "precision": 0
        },
        "flat": {
          "actual": 7,
          "calls": 5,
          "hits": 4,
          "misses": 3,
          "false_calls": 1,
          "recall": 0.5714285714285714,
          "precision": 0.8
        },
        "up": {
          "actual": 1,
          "calls": 3,
          "hits": 1,
          "misses": 0,
          "false_calls": 2,
          "recall": 1,
          "precision": 0.3333333333333333
        }
      }
    },
    "movement_then_direction": {
      "known": 9,
      "missing": 3,
      "correct": 7,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          0,
          7,
          0
        ],
        [
          0,
          1,
          0
        ]
      ],
      "brier": 0.522110502342305,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 0,
          "hits": 0,
          "misses": 1,
          "false_calls": 0,
          "recall": 0,
          "precision": null
        },
        "flat": {
          "actual": 7,
          "calls": 9,
          "hits": 7,
          "misses": 0,
          "false_calls": 2,
          "recall": 1,
          "precision": 0.7777777777777778
        },
        "up": {
          "actual": 1,
          "calls": 0,
          "hits": 0,
          "misses": 1,
          "false_calls": 0,
          "recall": 0,
          "precision": null
        }
      }
    },
    "balanced_linear": {
      "known": 9,
      "missing": 3,
      "correct": 6,
      "matrix": [
        [
          0,
          1,
          0
        ],
        [
          1,
          5,
          1
        ],
        [
          0,
          0,
          1
        ]
      ],
      "brier": 0.5883841526093039,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 1,
          "hits": 0,
          "misses": 1,
          "false_calls": 1,
          "recall": 0,
          "precision": 0
        },
        "flat": {
          "actual": 7,
          "calls": 6,
          "hits": 5,
          "misses": 2,
          "false_calls": 1,
          "recall": 0.7142857142857143,
          "precision": 0.8333333333333334
        },
        "up": {
          "actual": 1,
          "calls": 2,
          "hits": 1,
          "misses": 0,
          "false_calls": 1,
          "recall": 1,
          "precision": 0.5
        }
      }
    },
    "balanced_nonlinear": {
      "known": 9,
      "missing": 3,
      "correct": 5,
      "matrix": [
        [
          1,
          0,
          0
        ],
        [
          1,
          4,
          2
        ],
        [
          1,
          0,
          0
        ]
      ],
      "brier": 0.6463484666259885,
      "directions": {
        "down": {
          "actual": 1,
          "calls": 3,
          "hits": 1,
          "misses": 0,
          "false_calls": 2,
          "recall": 1,
          "precision": 0.3333333333333333
        },
        "flat": {
          "actual": 7,
          "calls": 4,
          "hits": 4,
          "misses": 3,
          "false_calls": 0,
          "recall": 0.5714285714285714,
          "precision": 1
        },
        "up": {
          "actual": 1,
          "calls": 2,
          "hits": 0,
          "misses": 1,
          "false_calls": 2,
          "recall": 0,
          "precision": 0
        }
      }
    }
  },
  "classes": [
    "down",
    "flat",
    "up"
  ],
  "accepted_new_scores": 0,
  "new_model_trials": 0
}
```
