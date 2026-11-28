# Civilization · 模型未记录 · 15 年

实验分数：75.445。合成开发评分，未校准。

## 提交 1 / 年 0

```json
{
  "year": 0,
  "advance": true,
  "actions": [
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.251337331797583,
                12.510739710954695
              ]
            },
            "properties": {
              "station_id": "S1_Z1",
              "name": "西岸老城站",
              "depth_m": 30,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.215968950478526,
                12.750056797991734
              ]
            },
            "properties": {
              "station_id": "S1_Z2",
              "name": "东岸商务区站",
              "depth_m": 30,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.90773212602147,
                21.070283972332394
              ]
            },
            "properties": {
              "station_id": "S1_Z5",
              "name": "东北科技园站",
              "depth_m": 30,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  10.251337331797583,
                  12.510739710954695
                ],
                [
                  20.215968950478526,
                  12.750056797991734
                ],
                [
                  23.90773212602147,
                  21.070283972332394
                ]
              ]
            },
            "properties": {
              "line_id": "L1",
              "stops": [
                "S1_Z1",
                "S1_Z2",
                "S1_Z5"
              ],
              "structure": "underground",
              "depth_m": 30,
              "cars": 8,
              "headway_s": 180,
              "fleet": 23,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": []
    },
    {
      "type": "power",
      "mw": 200
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 30
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 30
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 30
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 66,
      "p50": 77,
      "p90": 90
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 60,
      "p90": 74
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 44,
      "p50": 55,
      "p90": 72
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 0
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000,
      "p90": 8000
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000,
      "p90": 10000
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "counterfactual": {
    "alternative_actions": [
      {
        "type": "maintain"
      }
    ],
    "continuation": "maintain",
    "predictions": [
      {
        "year": 1,
        "indicator": "commute_p95_min",
        "p10": -3,
        "p50": 0,
        "p90": 3
      },
      {
        "year": 5,
        "indicator": "commute_p95_min",
        "p10": -22,
        "p50": -12,
        "p90": -4
      },
      {
        "year": 15,
        "indicator": "commute_p95_min",
        "p10": -26,
        "p50": -14,
        "p90": -4
      },
      {
        "year": 1,
        "indicator": "debt",
        "p10": -100,
        "p50": 0,
        "p90": 100
      },
      {
        "year": 5,
        "indicator": "debt",
        "p10": 0,
        "p50": 3000,
        "p90": 8000
      },
      {
        "year": 15,
        "indicator": "debt",
        "p10": -1000,
        "p50": 3000,
        "p90": 10000
      },
      {
        "year": 1,
        "indicator": "population",
        "p10": -3000,
        "p50": 0,
        "p90": 3000
      },
      {
        "year": 5,
        "indicator": "population",
        "p10": -6000,
        "p50": 0,
        "p90": 8000
      },
      {
        "year": 15,
        "indicator": "population",
        "p10": -8000,
        "p50": 1000,
        "p90": 12000
      }
    ]
  },
  "rationale": "第0年资金18000、负债0。跨河东西向通勤是最大缺口：Z1↔Z2 约1.9万人次、Z2↔Z5 约1.36万、Z1↔Z5 约1.3万。先建 L1（西岸老城—东岸商务区—东北科技园，19.07km，3站，地下30m 穿保护盒，8节编组/180s 班距/23列，运能约1.92万/h），2年建成。同期补电200MW（现装机1050MW已低于负荷约1091MW）并对洪水暴露0.4的Z1/Z2/Z7各加30mm排水。总支出约8540M，保留现金约9460M 以覆盖基本服务。"
}
```

## 提交 2 / 年 1

```json
{
  "year": 1,
  "advance": true,
  "actions": [
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                6.858018064580437,
                21.057366046714833
              ]
            },
            "properties": {
              "station_id": "S2_Z3",
              "name": "西北大学城站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.215968950478526,
                12.750056797991734
              ]
            },
            "properties": {
              "station_id": "S2_Z2",
              "name": "东岸商务区南站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  6.858018064580437,
                  21.057366046714833
                ],
                [
                  20.215968950478526,
                  12.750056797991734
                ]
              ]
            },
            "properties": {
              "line_id": "L2",
              "stops": [
                "S2_Z3",
                "S2_Z2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 19,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": []
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                6.179551284752048,
                5.967643306035362
              ]
            },
            "properties": {
              "station_id": "S4_Z6",
              "name": "西南工业区站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.251337331797583,
                12.510739710954695
              ]
            },
            "properties": {
              "station_id": "S4_Z1",
              "name": "西岸老城北站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  6.179551284752048,
                  5.967643306035362
                ],
                [
                  10.251337331797583,
                  12.510739710954695
                ]
              ]
            },
            "properties": {
              "line_id": "L4",
              "stops": [
                "S4_Z6",
                "S4_Z1"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 11,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "S1_Z1",
          "to_line": "L4",
          "to_station": "S4_Z1",
          "walk_m": 150,
          "capacity_pph": 20000
        },
        {
          "from_line": "L1",
          "from_station": "S1_Z2",
          "to_line": "L2",
          "to_station": "S2_Z2",
          "walk_m": 150,
          "capacity_pph": 20000
        }
      ]
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 96,
      "p50": 120,
      "p90": 148
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 52,
      "p50": 72,
      "p90": 96
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 0
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000,
      "p90": 9000
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第1年通勤 p95=190min、路面饱和度约1.78（BPR 乘子2.50），铁路是唯一有效杠杆。本年再开工两条线（合计23.44km，控制单年里程以保2年工期）：L2 西北大学城—东岸商务区（15.73km，跨河）、L4 西南工业区—西岸老城（7.71km），并在 Z1、Z2 预置与 L1 的换乘。两线均为高架以压低造价、腾出资金继续铺网；L1 将于第2年通车。本年支出约6729M（含维护314M），保留现金约3668M；暂不新增负债。"
}
```

## 提交 3 / 年 2

```json
{
  "year": 2,
  "advance": true,
  "actions": [
    {
      "type": "borrow",
      "amount": 4000
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.251337331797583,
                12.510739710954695
              ]
            },
            "properties": {
              "station_id": "S6_Z1",
              "name": "西岸老城二站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.215968950478526,
                12.750056797991734
              ]
            },
            "properties": {
              "station_id": "S6_Z2",
              "name": "东岸商务区东站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                25.94275837198793,
                6.685286654842525
              ]
            },
            "properties": {
              "station_id": "S6_Z4",
              "name": "东南住宅区站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  10.251337331797583,
                  12.510739710954695
                ],
                [
                  10.6,
                  11.6
                ],
                [
                  13.5,
                  11.3
                ],
                [
                  20.215968950478526,
                  12.750056797991734
                ],
                [
                  25.94275837198793,
                  6.685286654842525
                ]
              ]
            },
            "properties": {
              "line_id": "L6",
              "stops": [
                "S6_Z1",
                "S6_Z2",
                "S6_Z4"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 23,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "S1_Z1",
          "to_line": "L6",
          "to_station": "S6_Z1",
          "walk_m": 60,
          "capacity_pph": 20000
        },
        {
          "from_line": "L1",
          "from_station": "S1_Z2",
          "to_line": "L6",
          "to_station": "S6_Z2",
          "walk_m": 60,
          "capacity_pph": 20000
        },
        {
          "from_line": "L2",
          "from_station": "S2_Z2",
          "to_line": "L6",
          "to_station": "S6_Z2",
          "walk_m": 60,
          "capacity_pph": 20000
        }
      ]
    },
    {
      "type": "power",
      "mw": 150
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 112,
      "p50": 130,
      "p90": 156
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 88,
      "p90": 116
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 4000,
      "p50": 5000,
      "p90": 9000
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 6000,
      "p50": 10000,
      "p90": 18000
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第2年：L1 已开通但西岸→东岸断面需求约2.78万/h、运能仅1.87万/h，被拒上车1.29万，是当前最大瓶颈。本年借4000，建 L6（西岸老城—东岸商务区—东南住宅区，19.1km，高架，绕开保护盒南侧），在同一断面上再提供一条18.7k/h 通道，同时直达 Z4；并在 Z1/Z2 与 L1、L2 设站内换乘。另补150MW 电力（应对第3-4年 L2/L4 通车后负荷上升）。L1 运能已无提升空间（8节/180s 已是上限），只能靠平行走廊分流。"
}
```

## 提交 4 / 年 3

```json
{
  "year": 3,
  "advance": true,
  "actions": [
    {
      "type": "borrow",
      "amount": 6000
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17.583690477206563,
                5.080446795272051
              ]
            },
            "properties": {
              "station_id": "S7_Z7",
              "name": "南部枢纽站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.215968950478526,
                12.750056797991734
              ]
            },
            "properties": {
              "station_id": "S7_Z2",
              "name": "东岸商务区南二站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.90773212602147,
                21.070283972332394
              ]
            },
            "properties": {
              "station_id": "S7_Z5",
              "name": "东北科技园二站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  17.583690477206563,
                  5.080446795272051
                ],
                [
                  20.215968950478526,
                  12.750056797991734
                ],
                [
                  22.3,
                  16.2
                ],
                [
                  23.90773212602147,
                  21.070283972332394
                ]
              ]
            },
            "properties": {
              "line_id": "L7",
              "stops": [
                "S7_Z7",
                "S7_Z2",
                "S7_Z5"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 21,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L7",
          "from_station": "S7_Z2",
          "to_line": "L1",
          "to_station": "S1_Z2",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L7",
          "from_station": "S7_Z2",
          "to_line": "L6",
          "to_station": "S6_Z2",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L7",
          "from_station": "S7_Z2",
          "to_line": "L2",
          "to_station": "S2_Z2",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L7",
          "from_station": "S7_Z5",
          "to_line": "L1",
          "to_station": "S1_Z5",
          "walk_m": 60,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 95,
      "p90": 114
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 54,
      "p50": 72,
      "p90": 94
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 10000,
      "p50": 10000,
      "p90": 12000
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 10000,
      "p50": 13000,
      "p90": 19000
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第3年：L2/L4 通车后全网被拒上车升至3.08万，L1 东岸→科技园断面需求2.32万/h 仍超运能1.87万；Z7 尚无轨道覆盖。本年借6000，建 L7（南部枢纽—东岸商务区—东北科技园，17.27km，高架），为 Z2→Z5 断面增加1.87万/h 运力并首次覆盖 Z7；在 Z2/Z5 与 L1、L2、L6 设换乘（3万/h）。L6 将于第4年通车，届时西岸→东岸断面临界状态可解除。本年支出约4993M。"
}
```

## 提交 5 / 年 4

```json
{
  "year": 4,
  "advance": true,
  "actions": [
    {
      "type": "borrow",
      "amount": 3500
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.251337331797583,
                12.510739710954695
              ]
            },
            "properties": {
              "station_id": "S8_Z1",
              "name": "西岸老城三站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.215968950478526,
                12.750056797991734
              ]
            },
            "properties": {
              "station_id": "S8_Z2",
              "name": "东岸商务区北站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  10.251337331797583,
                  12.510739710954695
                ],
                [
                  10.6,
                  15.0
                ],
                [
                  14.0,
                  15.2
                ],
                [
                  17.5,
                  15.0
                ],
                [
                  20.215968950478526,
                  12.750056797991734
                ]
              ]
            },
            "properties": {
              "line_id": "L8",
              "stops": [
                "S8_Z1",
                "S8_Z2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 16,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L8",
          "from_station": "S8_Z1",
          "to_line": "L6",
          "to_station": "S6_Z1",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L8",
          "from_station": "S8_Z2",
          "to_line": "L7",
          "to_station": "S7_Z2",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L8",
          "from_station": "S8_Z2",
          "to_line": "L1",
          "to_station": "S1_Z2",
          "walk_m": 60,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "power",
      "mw": 150
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 110,
      "p50": 135,
      "p90": 165
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 78,
      "p50": 105,
      "p90": 138
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 12000,
      "p50": 13500,
      "p90": 16000
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 13000,
      "p50": 17000,
      "p90": 23000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第4年：西岸→东岸断面出现单线需求4.85万/h（L6），被拒上车6.86万、排队时间487万人·分钟，成为全局最坏瓶颈；L1 东岸→科技园1.48、L4 1.2、L2 1.05 亦超限。本年借3500，再开一条跨河走廊 L8（西岸老城北绕—东岸商务区，12.95km，高架，8节/180s/16列），把跨河运能由两条提升到三条，并在 Z1、Z2 与 L1/L6/L7 连通。另补150MW 缓解电力缺口（ratio 0.93）。单线运能上限约1.87万/h 是硬约束，只能靠平行走廊扩容。"
}
```

## 提交 6 / 年 5

```json
{
  "year": 5,
  "advance": true,
  "actions": [
    {
      "type": "borrow",
      "amount": 3000
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.215968950478526,
                12.750056797991734
              ]
            },
            "properties": {
              "station_id": "S10_Z2",
              "name": "东岸商务区西站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.90773212602147,
                21.070283972332394
              ]
            },
            "properties": {
              "station_id": "S10_Z5",
              "name": "东北科技园三站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 6,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  20.215968950478526,
                  12.750056797991734
                ],
                [
                  21.0,
                  17.5
                ],
                [
                  23.90773212602147,
                  21.070283972332394
                ]
              ]
            },
            "properties": {
              "line_id": "L10",
              "stops": [
                "S10_Z2",
                "S10_Z5"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 13,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L10",
          "from_station": "S10_Z2",
          "to_line": "L7",
          "to_station": "S7_Z2",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L10",
          "from_station": "S10_Z5",
          "to_line": "L7",
          "to_station": "S7_Z5",
          "walk_m": 60,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 92,
      "p50": 110,
      "p90": 133
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 66,
      "p50": 90,
      "p90": 118
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 16000,
      "p50": 16500,
      "p90": 17000
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 15000,
      "p50": 19000,
      "p90": 24000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第5年：跨河单线 L6 需求4.49万/h（1.9倍超限）仍最紧，但 L8 第6年通车可补一条；东岸→科技园走廊 L7 已达1.95、需求3.64万/h，且无后续增量。本年借3000，建 L10（东岸商务区—东北科技园平行走廊，9.42km，高架，8节/180s/13列），把该走廊运能提到三条线，并接 L7 换乘。Z7 等外围已全覆盖（zone_coverage=1.0）。现金降至约1400M，年度收支基本平衡（-0.1B），后续以自有现金流滚动。"
}
```

## 提交 7 / 年 6

```json
{
  "year": 6,
  "advance": true,
  "actions": [
    {
      "type": "borrow",
      "amount": 5000
    },
    {
      "type": "tax_policy",
      "rate": 1.2
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                6.179551284752048,
                5.967643306035362
              ]
            },
            "properties": {
              "station_id": "S11_Z6",
              "name": "西南工业区东站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.215968950478526,
                12.750056797991734
              ]
            },
            "properties": {
              "station_id": "S11_Z2",
              "name": "东岸商务区南三站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  6.179551284752048,
                  5.967643306035362
                ],
                [
                  20.215968950478526,
                  12.750056797991734
                ]
              ]
            },
            "properties": {
              "line_id": "L11",
              "stops": [
                "S11_Z6",
                "S11_Z2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 19,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L11",
          "from_station": "S11_Z6",
          "to_line": "L4",
          "to_station": "S4_Z6",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L11",
          "from_station": "S11_Z2",
          "to_line": "L6",
          "to_station": "S6_Z2",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L11",
          "from_station": "S11_Z2",
          "to_line": "L7",
          "to_station": "S7_Z2",
          "walk_m": 60,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 105,
      "p50": 125,
      "p90": 150
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 72,
      "p50": 100,
      "p90": 130
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 21000,
      "p50": 21500,
      "p90": 23000
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 20000,
      "p50": 23000,
      "p90": 26000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第6年：现金仅1230、年收支-248，先借5000并把税率提到1.2倍以恢复偿付能力。结构性问题在于全网已覆盖但西岸→东岸走廊被 L6 单线承担4.55万/h（2.45倍），平行加线几乎不分流（L8 基本空载）；真正有效的是为未直连的OD对开直达线。本年建 L11（西南工业区—东岸商务区，15.59km，高架），为 Z6↔Z2 约1.6万人次提供直达走廊，绕开 Z1 与 L6 跨河断面，同时接 L4/L6/L7。"
}
```

## 提交 8 / 年 7

```json
{
  "year": 7,
  "advance": true,
  "actions": [
    {
      "type": "borrow",
      "amount": 3500
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                25.94275837198793,
                6.685286654842525
              ]
            },
            "properties": {
              "station_id": "S12_Z4",
              "name": "东南住宅区北站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.90773212602147,
                21.070283972332394
              ]
            },
            "properties": {
              "station_id": "S12_Z5",
              "name": "东北科技园四站",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 8,
              "accessible": true
            }
          }
        ]
      },
      "lines": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  25.94275837198793,
                  6.685286654842525
                ],
                [
                  23.90773212602147,
                  21.070283972332394
                ]
              ]
            },
            "properties": {
              "line_id": "L12",
              "stops": [
                "S12_Z4",
                "S12_Z5"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 18,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L12",
          "from_station": "S12_Z4",
          "to_line": "L6",
          "to_station": "S6_Z4",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L12",
          "from_station": "S12_Z5",
          "to_line": "L7",
          "to_station": "S7_Z5",
          "walk_m": 60,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 100,
      "p50": 118,
      "p90": 140
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 78,
      "p50": 104,
      "p90": 132
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 26000
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第7年：税率1.2后年结余转正（+749），现金1624、负债21500（上限25000，仅余3500）。实测证明近平行的重复走廊基本不分流（L8/L10 空载），只有“新增OD直达”才能提升载客。本年建 L12（东南住宅区—东北科技园，14.53km，高架），为 Z4↔Z5 约0.94万人次提供直达路径，绕开 L6+L7 的两次换乘，同时分流 L7 东岸→科技园断面（1.98倍）。"
}
```

## 提交 9 / 年 8

```json
{
  "year": 8,
  "advance": true,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 30
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 30
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 100,
      "p50": 122,
      "p90": 148
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 88,
      "p50": 112,
      "p90": 140
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 23000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第8年：负债已到2.5万上限、现金1127，年结余+577，进入存量经营。峰值出行随机上冲到24.6万，把路面乘子推到1.43、被拒上车约10万，p95 反弹到148.6；实证关系 p95≈路面出行(千人次)，故只有增加轨道载客才能降。L11/L12 分别于第8/9年通车，暂不新增土建；本年把现金用于 Z4、Z6 各加30mm 排水（防洪韧性15%权重，且这两区人口合计33万仍在15mm 基础上），本年不做 maintain 以保现金。"
}
```

## 提交 10 / 年 9

```json
{
  "year": 9,
  "advance": true,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.3
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 30
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 30
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 105,
      "p50": 125,
      "p90": 152
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 95,
      "p50": 118,
      "p90": 148
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第9年：负债封顶2.5万、现金832，维护费1128已付不起（停一年）。本年把可用现金用于补齐最后两个排水薄弱区（Z3、Z5 各+30mm，与其余5区拉平到45mm，防洪韧性权重15%）；同时把税率提到1.3，年增收约620，用于后续维护与电力，避免欠款。电力随机折减导致轨道运能0.725属单年冲击，恢复维护后容量可回到约0.975。"
}
```

## 提交 11 / 年 10

```json
{
  "year": 10,
  "advance": true,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 92,
      "p50": 110,
      "p90": 135
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 85,
      "p50": 105,
      "p90": 132
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "rationale": "第10年：轨道载客11.8万（占49.6%）、路面出行降至12.0万，p95 首次降到112.9（经验关系 p95≈路面千人次）。condition 因连续两年未维护降到0.925，直接压低全网运能与电力可用容量，本年先用1128M 恢复维护；现金余约290M，年结余转正到+1127，为第11年可能的最后一条直达线或电力扩容留出空间。"
}
```

## 提交 12 / 年 11

```json
{
  "year": 11,
  "advance": true,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 68,
      "p50": 85,
      "p90": 112
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "rationale": "第11年：维护恢复后 condition 回到0.975，轨道载客11.7万（56.8%），路面出行压到8.9万，路面乘子1.064，p95 大幅改善到79.9。此后边际收益递减：路面已低于容量，再加密轨道只能小幅降 p95，而 condition 与电力可用容量对坏年份更关键。继续保持年度维护，留足现金应对洪水与电力随机折减。"
}
```

## 提交 13 / 年 12

```json
{
  "year": 12,
  "advance": true,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 100,
      "p90": 128
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "rationale": "第12年：峰值出行随机冲到25.1万（+22%），路面出行13.0万，p95 回到122.7；轨道载客12.1万、占48.2%，已接近全网运能上限（单线1.87万/h 与20班/h 都是硬顶）。负债封顶、现金1950，剩余4年不再新增土建，只做维护与现金储备：condition 保持0.975 可同时保住轨道运能与电力可用容量，是坏年份最有效的缓冲。"
}
```

## 提交 14 / 年 13

```json
{
  "year": 13,
  "advance": true,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 78,
      "p50": 96,
      "p90": 122
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "rationale": "第13年：轨道载客11.1万（50.3%）、路面10.9万，乘子1.147，p95 99.1。现金2274、负债封顶，剩余3年新建线路最早第15年才通车，边际收益已低于维护与现金储备的价值；继续年度维护保持 condition 0.975，确保坏年份的轨道与电力容量。"
}
```

## 提交 15 / 年 14

```json
{
  "year": 14,
  "advance": true,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 30
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 30
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 30
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 82,
      "p50": 108,
      "p90": 140
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "rationale": "第14年再次遇到电力随机折减（可用率0.76），全网轨道运能被压到76%，被拒上车8.1万、路面13.7万，p95 升到139.2——这说明末端最大风险不是轨道里程而是电力可用容量，但电力工期2年、已来不及。剩余一年只能做1年工期的排水：给三个高暴露区（Z1/Z2/Z7，暴露0.4）各加30mm 到75mm，并保持维护以维持 condition。"
}
```