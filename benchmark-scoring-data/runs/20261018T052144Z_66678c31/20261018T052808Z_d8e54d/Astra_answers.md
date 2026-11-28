# Civilization · 模型未记录 · 15 年

实验分数：81.916。合成开发评分，未校准。

## 提交 1 / 年 0

```json
{
  "year": 0,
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
                6.920865,
                20.692804
              ]
            },
            "properties": {
              "station_id": "W3",
              "name": "W3",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                9.858442,
                13.099807
              ]
            },
            "properties": {
              "station_id": "W1",
              "name": "W1",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                6.451255,
                6.126283
              ]
            },
            "properties": {
              "station_id": "W6",
              "name": "W6",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 12,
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
                  6.920865,
                  20.692804
                ],
                [
                  9.858442,
                  13.099807
                ],
                [
                  6.451255,
                  6.126283
                ]
              ]
            },
            "properties": {
              "line_id": "WEST",
              "stops": [
                "W3",
                "W1",
                "W6"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 22,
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
                23.991757,
                21.169683
              ]
            },
            "properties": {
              "station_id": "E5",
              "name": "E5",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.088296,
                13.468984
              ]
            },
            "properties": {
              "station_id": "E2",
              "name": "E2",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                25.704596,
                7.078872
              ]
            },
            "properties": {
              "station_id": "E4",
              "name": "E4",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17.824251,
                5.120416
              ]
            },
            "properties": {
              "station_id": "E7",
              "name": "E7",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 12,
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
                  23.991757,
                  21.169683
                ],
                [
                  20.088296,
                  13.468984
                ],
                [
                  25.704596,
                  7.078872
                ],
                [
                  17.824251,
                  5.120416
                ]
              ]
            },
            "properties": {
              "line_id": "EAST",
              "stops": [
                "E5",
                "E2",
                "E4",
                "E7"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 31,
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
        "features": []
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
                  9.858442,
                  13.099807
                ],
                [
                  12,
                  15.5
                ],
                [
                  16,
                  15.5
                ],
                [
                  20.088296,
                  13.468984
                ]
              ]
            },
            "properties": {
              "line_id": "CROSS",
              "stops": [
                "W1",
                "E2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 15,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "WEST",
          "from_station": "W1",
          "to_line": "CROSS",
          "to_station": "W1",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "CROSS",
          "from_station": "E2",
          "to_line": "EAST",
          "to_station": "E2",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "power",
      "mw": 800
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 55
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 55
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 55
    },
    {
      "type": "tax_policy",
      "rate": 1.15
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 110,
      "p90": 180
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 0
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 40,
      "p50": 65,
      "p90": 120
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 85,
      "p90": 180
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 12000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "counterfactual": {
    "alternative_actions": [
      {
        "type": "power",
        "mw": 800
      },
      {
        "type": "drainage",
        "zone_id": "Z1",
        "mm": 55
      },
      {
        "type": "drainage",
        "zone_id": "Z2",
        "mm": 55
      },
      {
        "type": "drainage",
        "zone_id": "Z7",
        "mm": 55
      },
      {
        "type": "tax_policy",
        "rate": 1.15
      }
    ],
    "continuation": "maintain",
    "predictions": [
      {
        "year": 1,
        "indicator": "commute_p95_min",
        "p10": -5,
        "p50": 0,
        "p90": 5
      },
      {
        "year": 1,
        "indicator": "debt",
        "p10": 0,
        "p50": 0,
        "p90": 0
      },
      {
        "year": 1,
        "indicator": "population",
        "p10": -1000,
        "p50": 0,
        "p90": 1000
      },
      {
        "year": 5,
        "indicator": "commute_p95_min",
        "p10": -100,
        "p50": -50,
        "p90": -10
      },
      {
        "year": 5,
        "indicator": "debt",
        "p10": 0,
        "p50": 0,
        "p90": 3000
      },
      {
        "year": 5,
        "indicator": "population",
        "p10": 0,
        "p50": 15000,
        "p90": 60000
      },
      {
        "year": 15,
        "indicator": "commute_p95_min",
        "p10": -140,
        "p50": -70,
        "p90": -10
      },
      {
        "year": 15,
        "indicator": "debt",
        "p10": 0,
        "p50": 0,
        "p90": 10000
      },
      {
        "year": 15,
        "indicator": "population",
        "p10": 0,
        "p50": 50000,
        "p90": 180000
      }
    ]
  },
  "advance": true,
  "rationale": "分段建设两岸骨干及避让保护区的跨河联络线；按车辆周转配置8编组，枢纽显式换乘。800MW扩容及沿河排水留有储备；适度税率支持运营，保留现金且不举债。预测仅据已披露先验，反事实为同电力排水税率而无轨道。 跨河联络采用高架结构。"
}
```

## 提交 2 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 95,
      "p50": 155,
      "p90": 220
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 110,
      "p90": 190
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 0
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 0
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "首年强降雨已造成损失。补齐非沿河片区排水并维护修复；待既定800MW电力与分段轨道投产，保持无债务及现金余量。按已见拥堵上调通勤预测。"
}
```

## 提交 3 / 年 2

```json
{
  "year": 2,
  "actions": [
    {
      "type": "borrow",
      "amount": 3000
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": []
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
                  6.920865,
                  20.692804
                ],
                [
                  23.991757,
                  21.169683
                ]
              ]
            },
            "properties": {
              "line_id": "NORTH",
              "stops": [
                "W3",
                "E5"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 22,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "WEST",
          "from_station": "W3",
          "to_line": "NORTH",
          "to_station": "W3",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "NORTH",
          "from_station": "E5",
          "to_line": "EAST",
          "to_station": "E5",
          "walk_m": 30,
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
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 100,
      "p90": 140
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 85,
      "p90": 130
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 3000,
      "p50": 3000,
      "p90": 3000
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 1500,
      "p90": 5000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "跨河断面负荷1.37且8编组20班/小时已达折返上限，简单增加车辆不能解瓶颈。建设大学城至科技园北部高架联络，分流中心跨河与换乘；有限借款3000支持两年建设，持续维护，东岸线第3年投产。"
}
```

## 提交 4 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "borrow",
      "amount": 4500
    },
    {
      "type": "tax_policy",
      "rate": 1.25
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": []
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
                  6.451255,
                  6.126283
                ],
                [
                  17.824251,
                  5.120416
                ],
                [
                  20.088296,
                  13.468984
                ]
              ]
            },
            "properties": {
              "line_id": "SOUTH",
              "stops": [
                "W6",
                "E7",
                "E2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 25,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "WEST",
          "from_station": "W6",
          "to_line": "SOUTH",
          "to_station": "W6",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "SOUTH",
          "from_station": "E7",
          "to_line": "EAST",
          "to_station": "E7",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "SOUTH",
          "from_station": "E2",
          "to_line": "EAST",
          "to_station": "E2",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "SOUTH",
          "from_station": "E2",
          "to_line": "CROSS",
          "to_station": "E2",
          "walk_m": 30,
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
      "p10": 70,
      "p50": 100,
      "p90": 140
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 80,
      "p90": 120
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 7500,
      "p50": 7500,
      "p90": 7500
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 2000,
      "p50": 4500,
      "p90": 7500
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "修正共享轨道校验问题，南部线独立走廊连接工业区、南部枢纽、商务区，分流中央跨河与工业区绕行并缩短枢纽到商务区路径。适度提高税率支持维护及未来偿债；现有住房就业容量充裕暂不扩张。"
}
```

## 提交 5 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 500
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 90,
      "p90": 125
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 100,
      "p90": 150
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 7000,
      "p50": 7000,
      "p90": 7000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 3500,
      "p90": 7000
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "北线开通后通勤有所改善，南线下一年投产。先维护及小额偿还债务，保留流动性，观察完整网络的实际瓶颈后再投资。"
}
```

## 提交 6 / 年 5

```json
{
  "year": 5,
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
    },
    {
      "type": "tax_policy",
      "rate": 1.3
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 88,
      "p90": 110
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 105,
      "p90": 150
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 7000,
      "p50": 7000,
      "p90": 7000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 2000,
      "p50": 4500,
      "p90": 7000
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "五条线路投产已覆盖全部片区，通勤P95降至85.5分钟，最大负荷1.14。优先将三处高暴露片区排水提高到100mm以覆盖披露的降雨强度上限，维护现有设施，税收改善后安排分期偿债。"
}
```

## 提交 7 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "borrow",
      "amount": 2500
    },
    {
      "type": "build_rail",
      "stations": {
        "type": "FeatureCollection",
        "features": []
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
                  6.920865,
                  20.692804
                ],
                [
                  20.088296,
                  13.468984
                ]
              ]
            },
            "properties": {
              "line_id": "DIAGONAL",
              "stops": [
                "W3",
                "E2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 20,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "WEST",
          "from_station": "W3",
          "to_line": "DIAGONAL",
          "to_station": "W3",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "NORTH",
          "from_station": "W3",
          "to_line": "DIAGONAL",
          "to_station": "W3",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "EAST",
          "from_station": "E2",
          "to_line": "DIAGONAL",
          "to_station": "E2",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "CROSS",
          "from_station": "E2",
          "to_line": "DIAGONAL",
          "to_station": "E2",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "SOUTH",
          "from_station": "E2",
          "to_line": "DIAGONAL",
          "to_station": "E2",
          "walk_m": 30,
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
      "p10": 85,
      "p50": 115,
      "p90": 155
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 100,
      "p90": 150
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 9500,
      "p50": 9500,
      "p90": 9500
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 5000,
      "p50": 7500,
      "p90": 9500
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "峰时需求由19.9万升至24.4万，北部绕行路径三段均达到约2倍负荷。新建大学城直达商务区高架，分流北线和科技园至商务区断面并缩短行程，借款2500控制总债务至9500；维护与基本服务优先。"
}
```

## 提交 8 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "power",
      "mw": 250
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 95,
      "p90": 135
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 110,
      "p90": 160
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 9500,
      "p50": 9500,
      "p90": 9500
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 4000,
      "p50": 6500,
      "p90": 9500
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "直达线下年投产，先观察分流效果。人口和轨道负荷提高且电源可能独立折减，增补250MW备用容量并维护设施；本年不再举债。"
}
```

## 提交 9 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 40
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 40
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 100,
      "p90": 130
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 115,
      "p90": 165
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 9500,
      "p50": 9500,
      "p90": 9500
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 4500,
      "p50": 6500,
      "p90": 9500
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "第6条线投产后最拥挤断面降至1.17；保持现有运能，逐步补齐防洪短板。优先提高大学城与人口密集东南住宅区排水至90mm，维护且不新增借款。"
}
```

## 提交 10 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 40
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 40
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 85,
      "p50": 105,
      "p90": 140
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 85,
      "p50": 120,
      "p90": 175
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 9500,
      "p50": 9500,
      "p90": 9500
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 4500,
      "p50": 6000,
      "p90": 9500
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "当前住房与就业尚有容量，不进行无需求扩建。将科技园和工业区排水由50提高至90mm，完成全城防洪补强的主要投资；维护并保持债务不再增加，之后以年度盈余还债。"
}
```

## 提交 11 / 年 10

```json
{
  "year": 10,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 800
    }
  ],
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 90,
      "p50": 115,
      "p90": 150
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 90,
      "p50": 130,
      "p90": 185
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 8700,
      "p50": 8700,
      "p90": 8700
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 4000,
      "p50": 5500,
      "p90": 8700
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "完成主要基础设施投资后转入维护偿债阶段。本年归还800，预留约300现金及本年税收用于运营，基础服务持续优先。随需求增长适度上调通勤预测，未来债务预测保留收入与冲击不确定性。"
}
```

## 提交 12 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1000
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 95,
      "p50": 120,
      "p90": 155
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 7700,
      "p50": 7700,
      "p90": 7700
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "基础服务正常，通勤负荷仍偏高但新增重资产会加大债务与维护压力。维持六线网络并归还1000本金，预留现金，不假设未来事件已知。"
}
```

## 提交 13 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1100
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 100,
      "p50": 127,
      "p90": 160
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 6600,
      "p50": 6600,
      "p90": 6600
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "已核实主要超载在西岸两段，列车编组与折返班次已达可用上限。剩余期限内不通过无效加车或大规模新债掩盖瓶颈，持续维护并还本金1100，保留约400现金及年度税流支持服务。"
}
```

## 提交 14 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1200
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 95,
      "p50": 118,
      "p90": 155
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 5400,
      "p50": 5400,
      "p90": 5400
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "通勤指标年度波动但基础服务正常，延续维护及偿债，归还1200并预留流动性。结合最近一年和前三年波动给出通勤区间，不将单年改善当作瓶颈已消失。"
}
```

## 提交 15 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1300
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 90,
      "p50": 110,
      "p90": 150
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 4100,
      "p50": 4100,
      "p90": 4100
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "最后一年继续完整维护与基本服务保障，归还1300本金，保留约440现金及经营收入应对风险。按近期波动预测终年通勤，最终结果以结算反馈为准。"
}
```