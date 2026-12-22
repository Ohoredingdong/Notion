# KR daily endpoint reconciliation — 2026-12-22 16:48 KST

Research only; no model recipe, no production promotion, no new learning credit. Pinned main 97351d3fbab3a553311829d05bd8c8e77dddec4f; prior retention head 8a95cd038123857480f8636de0911313d7d332a7, exact original ledger blob 4014cda43ac93a48761b361951d9187ae49e8429. Reviewed PR146/147, three contracts and experiment preregistration/results. The 2520 retrospective rows and November shadow cohort were already used. Main remains Dec8 for core forecasts and learning; no changes since prior operating reference. Actual latest known core Actions 50970038409 failed atomic publication (Invalid stored daily price series); independent audit 50970382953 skipped; recovery 50970383005 retry=false needs_diagnosis_not_blind_rerun; accuracy audit 50992880900 failed same guard. Chart b6491fd79825d1d4e213bb674f96d6951702b279 still has 471800 ValueError and empty bars; KIND endpoint for 47180 inaccessible; public Investing Dec22 row alone insufficient (https://kr.investing.com/equities/al-robot-co.ltd.-historical-data). No duplicate Yahoo absolute-window probe. No repair asserted.

## New evidence
KIND exchange public delayed snapshots for all six stocks now accessible at recorded 15:30:10–30 KST (regular-close display, not raw authenticated bars or executable bid/ask). Six stock endpoints, including four previously missing, now corroborated; SK Hynix and Samsung match previous note. Do not substitute time-extraneous intraday quotes or after-hours prices. Two index endpoints carried from prior 1548 note; open additionally corroborated at https://www.newspim.com/news/view/20261222000320; prior close URLs were not accessible in this run. Mixed-source full cohort diagnostic only, not a newly independently authenticated result. No accepted operational score, user receipt, raw exchange OHLC series, cost or execution evidence. US Dec22 regular targets have not started. Exact eight KR intraday endpoints remain unverified.

All eight original KR daily rows accounted for, 48 unchanged probability vectors, 0 discrepancies for finite probability sums, chronology, incumbent argmax and ratio vs cross-multiplication band classification. No withheld original calls, uncertainty remains flagged, no human delivery. Entire eight-target cohort evaluated as provisional endpoint diagnostic; six stock rows with direct public exchange display, two prior-reported index rows. One correlated date only; no selection, promotion or model tuning. Metrics below are descriptive, not acceptance. No new hypothesis (0), no code changes. Operating historical audit 423/1051 remains separate; rejected staging not published.

| Symbol | Open | Close | Return % | Band % | Original | Provisional label |
|---|---:|---:|---:|---:|---|---|
| 000660.KS | 1228000 | 1182000 | -3.745928 | 1.776386 | flat | down |
| 005380.KS | 317000 | 316000 | -0.315457 | 1.613831 | down | flat |
| 005930.KS | 183900 | 178900 | -2.718869 | 1.445010 | flat | down |
| 035420.KS | 155200 | 155800 | 0.386598 | 0.822911 | flat | flat |
| 207940.KS | 1371000 | 1405000 | 2.479942 | 0.967337 | flat | up |
| 403870.KQ | 43900 | 42400 | -3.416856 | 1.613406 | down | down |
| ^KQ11 | 759.56 | 744.27 | -2.013008 | 1.061596 | flat | down |
| ^KS11 | 5261.63 | 5173.41 | -1.676667 | 1.168509 | flat | down |

Matrix order down/flat/up. All directions and all contemporaneously frozen comparators included. Null means no denominator. No candidate selection based on this date.
```json
{
  "incumbent": {
    "matrix": [
      [
        1,
        4,
        0
      ],
      [
        1,
        1,
        0
      ],
      [
        0,
        1,
        0
      ]
    ],
    "brier": 0.7779315847549032,
    "logloss": 1.2169080212911507,
    "n": 8,
    "correct": 2,
    "accuracy": 0.25,
    "directions": {
      "down": {
        "actual": 5,
        "calls": 2,
        "correct": 1,
        "missed": 4,
        "false_calls": 1,
        "recall": 0.2,
        "precision": 0.5
      },
      "flat": {
        "actual": 2,
        "calls": 6,
        "correct": 1,
        "missed": 1,
        "false_calls": 5,
        "recall": 0.5,
        "precision": 0.16666666666666666
      },
      "up": {
        "actual": 1,
        "calls": 0,
        "correct": 0,
        "missed": 1,
        "false_calls": 0,
        "recall": 0,
        "precision": null
      }
    },
    "balanced_accuracy": 0.2333333333333333
  },
  "adaptive": {
    "matrix": [
      [
        3,
        2,
        0
      ],
      [
        1,
        0,
        1
      ],
      [
        0,
        1,
        0
      ]
    ],
    "brier": 0.7079462334842851,
    "logloss": 1.1488613207230316,
    "n": 8,
    "correct": 3,
    "accuracy": 0.375,
    "directions": {
      "down": {
        "actual": 5,
        "calls": 4,
        "correct": 3,
        "missed": 2,
        "false_calls": 1,
        "recall": 0.6,
        "precision": 0.75
      },
      "flat": {
        "actual": 2,
        "calls": 3,
        "correct": 0,
        "missed": 2,
        "false_calls": 3,
        "recall": 0,
        "precision": 0
      },
      "up": {
        "actual": 1,
        "calls": 1,
        "correct": 0,
        "missed": 1,
        "false_calls": 1,
        "recall": 0,
        "precision": 0
      }
    },
    "balanced_accuracy": 0.19999999999999998
  },
  "frequency": {
    "matrix": [
      [
        1,
        4,
        0
      ],
      [
        0,
        2,
        0
      ],
      [
        1,
        0,
        0
      ]
    ],
    "brier": 0.6494057280591118,
    "logloss": 1.06861192833253,
    "n": 8,
    "correct": 3,
    "accuracy": 0.375,
    "directions": {
      "down": {
        "actual": 5,
        "calls": 2,
        "correct": 1,
        "missed": 4,
        "false_calls": 1,
        "recall": 0.2,
        "precision": 0.5
      },
      "flat": {
        "actual": 2,
        "calls": 6,
        "correct": 2,
        "missed": 0,
        "false_calls": 4,
        "recall": 1,
        "precision": 0.3333333333333333
      },
      "up": {
        "actual": 1,
        "calls": 0,
        "correct": 0,
        "missed": 1,
        "false_calls": 0,
        "recall": 0,
        "precision": null
      }
    },
    "balanced_accuracy": 0.39999999999999997
  },
  "movement_then_direction": {
    "matrix": [
      [
        0,
        5,
        0
      ],
      [
        0,
        2,
        0
      ],
      [
        0,
        1,
        0
      ]
    ],
    "brier": 0.7148301815005416,
    "logloss": 1.1503229653744278,
    "n": 8,
    "correct": 2,
    "accuracy": 0.25,
    "directions": {
      "down": {
        "actual": 5,
        "calls": 0,
        "correct": 0,
        "missed": 5,
        "false_calls": 0,
        "recall": 0,
        "precision": null
      },
      "flat": {
        "actual": 2,
        "calls": 8,
        "correct": 2,
        "missed": 0,
        "false_calls": 6,
        "recall": 1,
        "precision": 0.25
      },
      "up": {
        "actual": 1,
        "calls": 0,
        "correct": 0,
        "missed": 1,
        "false_calls": 0,
        "recall": 0,
        "precision": null
      }
    },
    "balanced_accuracy": 0.3333333333333333
  },
  "balanced_linear": {
    "matrix": [
      [
        1,
        4,
        0
      ],
      [
        1,
        1,
        0
      ],
      [
        0,
        1,
        0
      ]
    ],
    "brier": 0.7222033769083647,
    "logloss": 1.1636228254198346,
    "n": 8,
    "correct": 2,
    "accuracy": 0.25,
    "directions": {
      "down": {
        "actual": 5,
        "calls": 2,
        "correct": 1,
        "missed": 4,
        "false_calls": 1,
        "recall": 0.2,
        "precision": 0.5
      },
      "flat": {
        "actual": 2,
        "calls": 6,
        "correct": 1,
        "missed": 1,
        "false_calls": 5,
        "recall": 0.5,
        "precision": 0.16666666666666666
      },
      "up": {
        "actual": 1,
        "calls": 0,
        "correct": 0,
        "missed": 1,
        "false_calls": 0,
        "recall": 0,
        "precision": null
      }
    },
    "balanced_accuracy": 0.2333333333333333
  },
  "balanced_nonlinear": {
    "matrix": [
      [
        1,
        3,
        1
      ],
      [
        0,
        2,
        0
      ],
      [
        0,
        1,
        0
      ]
    ],
    "brier": 0.6510334861966782,
    "logloss": 1.0700209509052372,
    "n": 8,
    "correct": 3,
    "accuracy": 0.375,
    "directions": {
      "down": {
        "actual": 5,
        "calls": 1,
        "correct": 1,
        "missed": 4,
        "false_calls": 0,
        "recall": 0.2,
        "precision": 1
      },
      "flat": {
        "actual": 2,
        "calls": 6,
        "correct": 2,
        "missed": 0,
        "false_calls": 4,
        "recall": 1,
        "precision": 0.3333333333333333
      },
      "up": {
        "actual": 1,
        "calls": 1,
        "correct": 0,
        "missed": 1,
        "false_calls": 1,
        "recall": 0,
        "precision": 0
      }
    },
    "balanced_accuracy": 0.39999999999999997
  }
}
```

Original ID, band, timing, source, calls and probabilities (derived readback; not reissued predictions):
```json
[
  {
    "symbol": "000660.KS",
    "id": "88d6d48b9fa26073a3cea8a57ae01c2125e518684edc63ac01ccae9baf3444ce",
    "issued_at": "2026-12-21T13:02:57.568770+00:00",
    "target": {
      "start": "2026-12-22T00:00:00+00:00",
      "end": "2026-12-22T06:30:00+00:00"
    },
    "band": 1.776386112992088,
    "open": 1228000,
    "close": 1182000,
    "return_pct": -3.7459283387622166,
    "label": "down",
    "calls": {
      "incumbent": "flat",
      "adaptive": "down",
      "frequency": "flat",
      "movement_then_direction": "flat",
      "balanced_linear": "down",
      "balanced_nonlinear": "up"
    },
    "probabilities": {
      "incumbent": {
        "down": 0.31392320779240795,
        "flat": 0.37816925477093305,
        "up": 0.30790753743665905
      },
      "adaptive": {
        "down": 0.3875637091098574,
        "flat": 0.3566172453962499,
        "up": 0.2558190454938927
      },
      "frequency": {
        "down": 0.32167832167832167,
        "flat": 0.37202797202797205,
        "up": 0.3062937062937063
      },
      "movement_then_direction": {
        "down": 0.30851564890287503,
        "flat": 0.39753287083681954,
        "up": 0.2939514802603053
      },
      "balanced_linear": {
        "down": 0.34158504544541524,
        "flat": 0.3365110843901217,
        "up": 0.32190387016446315
      },
      "balanced_nonlinear": {
        "down": 0.292801672533032,
        "flat": 0.3231360223121155,
        "up": 0.3840623051548525
      }
    },
    "uncertain": true,
    "delivery_verified": false,
    "source": "https://kind.krx.co.kr/common/stockprices.do?isurCd=00066&method=searchStockPricesMain",
    "source_stamp": "15:30:20"
  },
  {
    "symbol": "005380.KS",
    "id": "9ac1314b1ae5063e4641c2bfd19e684762a9741654b85b337e4cc7a7d720b625",
    "issued_at": "2026-12-21T13:02:57.578976+00:00",
    "target": {
      "start": "2026-12-22T00:00:00+00:00",
      "end": "2026-12-22T06:30:00+00:00"
    },
    "band": 1.613831100297428,
    "open": 317000,
    "close": 316000,
    "return_pct": -0.3154574132492094,
    "label": "flat",
    "calls": {
      "incumbent": "down",
      "adaptive": "down",
      "frequency": "flat",
      "movement_then_direction": "flat",
      "balanced_linear": "down",
      "balanced_nonlinear": "flat"
    },
    "probabilities": {
      "incumbent": {
        "down": 0.5007322182599937,
        "flat": 0.3471752774711447,
        "up": 0.15209250426886167
      },
      "adaptive": {
        "down": 0.5946499314140985,
        "flat": 0.22520715800064217,
        "up": 0.18014291058525939
      },
      "frequency": {
        "down": 0.33379888268156427,
        "flat": 0.37011173184357543,
        "up": 0.29608938547486036
      },
      "movement_then_direction": {
        "down": 0.3879508634018366,
        "flat": 0.4049183367103213,
        "up": 0.20713079988784208
      },
      "balanced_linear": {
        "down": 0.41792735032726136,
        "flat": 0.3301018062433937,
        "up": 0.251970843429345
      },
      "balanced_nonlinear": {
        "down": 0.3251614927434817,
        "flat": 0.3658747648115464,
        "up": 0.3089637424449718
      }
    },
    "uncertain": false,
    "delivery_verified": false,
    "source": "https://kind.krx.co.kr/common/stockprices.do?isurCd=00538&method=searchStockPricesMain",
    "source_stamp": "15:30:10"
  },
  {
    "symbol": "005930.KS",
    "id": "30c3e90e06eae9d5a8380c280f3717dbca482a50d01d602240859a171738fdf8",
    "issued_at": "2026-12-21T13:02:57.567931+00:00",
    "target": {
      "start": "2026-12-22T00:00:00+00:00",
      "end": "2026-12-22T06:30:00+00:00"
    },
    "band": 1.4450095348452716,
    "open": 183900,
    "close": 178900,
    "return_pct": -2.718868950516584,
    "label": "down",
    "calls": {
      "incumbent": "flat",
      "adaptive": "down",
      "frequency": "flat",
      "movement_then_direction": "flat",
      "balanced_linear": "flat",
      "balanced_nonlinear": "flat"
    },
    "probabilities": {
      "incumbent": {
        "down": 0.337284616149433,
        "flat": 0.47950625403946073,
        "up": 0.18320912981110613
      },
      "adaptive": {
        "down": 0.43275842995865677,
        "flat": 0.33603097802576115,
        "up": 0.23121059201558206
      },
      "frequency": {
        "down": 0.3500697350069735,
        "flat": 0.400278940027894,
        "up": 0.2496513249651325
      },
      "movement_then_direction": {
        "down": 0.31390482527893,
        "flat": 0.47219794343503574,
        "up": 0.21389723128603436
      },
      "balanced_linear": {
        "down": 0.34356870840609116,
        "flat": 0.42642976999999777,
        "up": 0.2300015215939111
      },
      "balanced_nonlinear": {
        "down": 0.34490559744994936,
        "flat": 0.3851751239876533,
        "up": 0.2699192785623973
      }
    },
    "uncertain": true,
    "delivery_verified": false,
    "source": "https://kind.krx.co.kr/common/stockprices.do?isurCd=00593&method=searchStockPricesMain",
    "source_stamp": "15:30:10"
  },
  {
    "symbol": "035420.KS",
    "id": "286cdfbac93fa3194756b961996b80bebcf1f8aa8923dec6db7f977bf1a8eacd",
    "issued_at": "2026-12-21T13:02:57.569504+00:00",
    "target": {
      "start": "2026-12-22T00:00:00+00:00",
      "end": "2026-12-22T06:30:00+00:00"
    },
    "band": 0.8229109500452086,
    "open": 155200,
    "close": 155800,
    "return_pct": 0.3865979381443285,
    "label": "flat",
    "calls": {
      "incumbent": "flat",
      "adaptive": "up",
      "frequency": "flat",
      "movement_then_direction": "flat",
      "balanced_linear": "flat",
      "balanced_nonlinear": "flat"
    },
    "probabilities": {
      "incumbent": {
        "down": 0.34697076869913934,
        "flat": 0.3788844978959427,
        "up": 0.2741447334049181
      },
      "adaptive": {
        "down": 0.22843553254745175,
        "flat": 0.3649883447882692,
        "up": 0.4065761226642791
      },
      "frequency": {
        "down": 0.3514644351464435,
        "flat": 0.36262203626220363,
        "up": 0.2859135285913529
      },
      "movement_then_direction": {
        "down": 0.3136287523310367,
        "flat": 0.40282964232214136,
        "up": 0.28354160534682193
      },
      "balanced_linear": {
        "down": 0.3370032783311923,
        "flat": 0.3512963564080428,
        "up": 0.31170036526076483
      },
      "balanced_nonlinear": {
        "down": 0.32661921184316733,
        "flat": 0.37268564205148136,
        "up": 0.3006951461053513
      }
    },
    "uncertain": true,
    "delivery_verified": false,
    "source": "https://kind.krx.co.kr/common/stockprices.do?isurCd=03542&method=searchStockPricesMain",
    "source_stamp": "15:30:20"
  },
  {
    "symbol": "207940.KS",
    "id": "a629cb423bf61f83f8a9fe8298767300940996b4a3124599e0bc6689993b80c5",
    "issued_at": "2026-12-21T13:02:57.578239+00:00",
    "target": {
      "start": "2026-12-22T00:00:00+00:00",
      "end": "2026-12-22T06:30:00+00:00"
    },
    "band": 0.9673371060046837,
    "open": 1371000,
    "close": 1405000,
    "return_pct": 2.4799416484317938,
    "label": "up",
    "calls": {
      "incumbent": "flat",
      "adaptive": "flat",
      "frequency": "down",
      "movement_then_direction": "flat",
      "balanced_linear": "flat",
      "balanced_nonlinear": "flat"
    },
    "probabilities": {
      "incumbent": {
        "down": 0.15708065713782385,
        "flat": 0.6077165422726514,
        "up": 0.23520280058952475
      },
      "adaptive": {
        "down": 0.24989092835413024,
        "flat": 0.5520327699896581,
        "up": 0.19807630165621165
      },
      "frequency": {
        "down": 0.3645251396648045,
        "flat": 0.329608938547486,
        "up": 0.3058659217877095
      },
      "movement_then_direction": {
        "down": 0.20403134089790728,
        "flat": 0.5094871836199222,
        "up": 0.2864814754821705
      },
      "balanced_linear": {
        "down": 0.17858347992268128,
        "flat": 0.5086331205510912,
        "up": 0.31278339952622747
      },
      "balanced_nonlinear": {
        "down": 0.20580544446968313,
        "flat": 0.41099518724882406,
        "up": 0.3831993682814928
      }
    },
    "uncertain": false,
    "delivery_verified": false,
    "source": "https://kind.krx.co.kr/common/stockprices.do?isurCd=20794&method=searchStockPricesMain",
    "source_stamp": "15:30:20"
  },
  {
    "symbol": "403870.KQ",
    "id": "750046a1c3096d5c363639ee41201b5210fae8ed3e92552889f7706f23425269",
    "issued_at": "2026-12-21T13:02:57.570237+00:00",
    "target": {
      "start": "2026-12-22T00:00:00+00:00",
      "end": "2026-12-22T06:30:00+00:00"
    },
    "band": 1.61340566644352,
    "open": 43900,
    "close": 42400,
    "return_pct": -3.4168564920273314,
    "label": "down",
    "calls": {
      "incumbent": "down",
      "adaptive": "down",
      "frequency": "down",
      "movement_then_direction": "flat",
      "balanced_linear": "flat",
      "balanced_nonlinear": "down"
    },
    "probabilities": {
      "incumbent": {
        "down": 0.35209054956461766,
        "flat": 0.33777992104177257,
        "up": 0.3101295293936098
      },
      "adaptive": {
        "down": 0.5438320526223798,
        "flat": 0.22594747462964865,
        "up": 0.2302204727479716
      },
      "frequency": {
        "down": 0.38207547169811323,
        "flat": 0.2971698113207547,
        "up": 0.32075471698113206
      },
      "movement_then_direction": {
        "down": 0.30374885245751004,
        "flat": 0.3965907606377514,
        "up": 0.29966038690473856
      },
      "balanced_linear": {
        "down": 0.30852316399588575,
        "flat": 0.37141746800449016,
        "up": 0.3200593679996242
      },
      "balanced_nonlinear": {
        "down": 0.3914801248160159,
        "flat": 0.309355563878484,
        "up": 0.2991643113055001
      }
    },
    "uncertain": true,
    "delivery_verified": false,
    "source": "https://kind.krx.co.kr/common/stockprices.do?isurCd=40387&method=searchStockPricesMain",
    "source_stamp": "15:30:30"
  },
  {
    "symbol": "^KQ11",
    "id": "f3c01643e08b00b371282d6f2a400a0373338dfd70a259405c265a170e5aea26",
    "issued_at": "2026-12-21T13:02:57.565576+00:00",
    "target": {
      "start": "2026-12-22T00:00:00+00:00",
      "end": "2026-12-22T06:30:00+00:00"
    },
    "band": 1.0615962434164288,
    "open": 759.56,
    "close": 744.27,
    "return_pct": -2.013007530675648,
    "label": "down",
    "calls": {
      "incumbent": "flat",
      "adaptive": "flat",
      "frequency": "flat",
      "movement_then_direction": "flat",
      "balanced_linear": "flat",
      "balanced_nonlinear": "flat"
    },
    "probabilities": {
      "incumbent": {
        "down": 0.1887416376359227,
        "flat": 0.6020742518223609,
        "up": 0.2091841105417165
      },
      "adaptive": {
        "down": 0.22715548671506874,
        "flat": 0.4804989976547114,
        "up": 0.2923455156302199
      },
      "frequency": {
        "down": 0.33611111111111114,
        "flat": 0.36527777777777776,
        "up": 0.2986111111111111
      },
      "movement_then_direction": {
        "down": 0.24436865466896465,
        "flat": 0.48711356476489776,
        "up": 0.26851778056613745
      },
      "balanced_linear": {
        "down": 0.20308595729644896,
        "flat": 0.537130948436514,
        "up": 0.25978309426703705
      },
      "balanced_nonlinear": {
        "down": 0.2833750258518553,
        "flat": 0.44136489121115796,
        "up": 0.27526008293698667
      }
    },
    "uncertain": false,
    "delivery_verified": false,
    "source": "prior endpoint diagnostic 1548; close not freshly reverified",
    "source_stamp": null
  },
  {
    "symbol": "^KS11",
    "id": "e096e94c714e872f403d5268f35340c821a5db10dd81fee3aa76f5ac48f2f1d2",
    "issued_at": "2026-12-21T13:02:57.564586+00:00",
    "target": {
      "start": "2026-12-22T00:00:00+00:00",
      "end": "2026-12-22T06:30:00+00:00"
    },
    "band": 1.1685089030085913,
    "open": 5261.63,
    "close": 5173.41,
    "return_pct": -1.6766667363535714,
    "label": "down",
    "calls": {
      "incumbent": "flat",
      "adaptive": "flat",
      "frequency": "flat",
      "movement_then_direction": "flat",
      "balanced_linear": "flat",
      "balanced_nonlinear": "flat"
    },
    "probabilities": {
      "incumbent": {
        "down": 0.27176175014582604,
        "flat": 0.5402107966975627,
        "up": 0.18802745315661118
      },
      "adaptive": {
        "down": 0.3022571385537584,
        "flat": 0.47989029696702656,
        "up": 0.217852564479215
      },
      "frequency": {
        "down": 0.3263888888888889,
        "flat": 0.4083333333333333,
        "up": 0.2652777777777778
      },
      "movement_then_direction": {
        "down": 0.3000184251067989,
        "flat": 0.4400369231718546,
        "up": 0.25994465172134645
      },
      "balanced_linear": {
        "down": 0.3397151063194012,
        "flat": 0.42157636024760925,
        "up": 0.2387085334329895
      },
      "balanced_nonlinear": {
        "down": 0.32728149858813277,
        "flat": 0.36609201193681107,
        "up": 0.3066264894750562
      }
    },
    "uncertain": false,
    "delivery_verified": false,
    "source": "prior endpoint diagnostic 1548; close not freshly reverified",
    "source_stamp": null
  }
]
```
