# Civilization · 模型未记录 · 15 年

实验分数：79.669。合成开发评分，未校准。

## 提交 1 / 年 0

```json
{
  "year": 0,
  "actions": [
    {
      "type": "survey",
      "zone_id": "Z1",
      "topic": "od"
    },
    {
      "type": "survey",
      "zone_id": "Z1",
      "topic": "geology"
    },
    {
      "type": "survey",
      "zone_id": "Z4",
      "topic": "growth"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "Survey the initial cross-river demand, geology and residential growth before committing capital."
}
```

## 提交 2 / 年 0

```json
{
  "year": 0,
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
      "type": "power",
      "mw": 800
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 35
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
                7.164,
                21.074
              ]
            },
            "properties": {
              "station_id": "Wn",
              "name": "Wn",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                9.94,
                13.235
              ]
            },
            "properties": {
              "station_id": "Wc",
              "name": "Wc",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.882,
                12.796
              ]
            },
            "properties": {
              "station_id": "Ec",
              "name": "Ec",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.535,
                21.465
              ]
            },
            "properties": {
              "station_id": "En",
              "name": "En",
              "depth_m": 0,
              "platform_length_m": 160,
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
                  7.164,
                  21.074
                ],
                [
                  9.94,
                  13.235
                ],
                [
                  10,
                  11
                ],
                [
                  19.882,
                  11
                ],
                [
                  19.882,
                  12.796
                ],
                [
                  23.535,
                  21.465
                ]
              ]
            },
            "properties": {
              "line_id": "L1",
              "stops": [
                "Wn",
                "Wc",
                "Ec",
                "En"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 42,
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
                5.69,
                6.491
              ]
            },
            "properties": {
              "station_id": "Ws",
              "name": "Ws",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17.521,
                4.59
              ]
            },
            "properties": {
              "station_id": "Hub",
              "name": "Hub",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                26.209,
                7.458
              ]
            },
            "properties": {
              "station_id": "Es",
              "name": "Es",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.952,
                12.796
              ]
            },
            "properties": {
              "station_id": "Ec2",
              "name": "Ec2",
              "depth_m": 0,
              "platform_length_m": 160,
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
                  5.69,
                  6.491
                ],
                [
                  17.521,
                  4.59
                ],
                [
                  26.209,
                  7.458
                ],
                [
                  19.952,
                  12.796
                ]
              ]
            },
            "properties": {
              "line_id": "L2",
              "stops": [
                "Ws",
                "Hub",
                "Es",
                "Ec2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 42,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "Ec",
          "to_line": "L2",
          "to_station": "Ec2",
          "walk_m": 80,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 110,
      "p90": 190
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 5000,
      "p50": 5000,
      "p90": 5000
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 85,
      "p90": 150
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500,
      "p90": 7000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 105,
      "p90": 220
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
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "counterfactual": {
    "alternative_actions": [
      {
        "type": "tax_policy",
        "rate": 1.2
      },
      {
        "type": "power",
        "mw": 800
      },
      {
        "type": "drainage",
        "zone_id": "Z1",
        "mm": 35
      },
      {
        "type": "drainage",
        "zone_id": "Z2",
        "mm": 35
      },
      {
        "type": "drainage",
        "zone_id": "Z7",
        "mm": 35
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
        "p10": 5000,
        "p50": 5000,
        "p90": 5000
      },
      {
        "year": 1,
        "indicator": "population",
        "p10": 0,
        "p50": 0,
        "p90": 0
      },
      {
        "year": 5,
        "indicator": "commute_p95_min",
        "p10": -100,
        "p50": -50,
        "p90": -5
      },
      {
        "year": 5,
        "indicator": "debt",
        "p10": 5000,
        "p50": 5000,
        "p90": 5000
      },
      {
        "year": 5,
        "indicator": "population",
        "p10": -10000,
        "p50": 20000,
        "p90": 80000
      },
      {
        "year": 15,
        "indicator": "commute_p95_min",
        "p10": -160,
        "p50": -70,
        "p90": 0
      },
      {
        "year": 15,
        "indicator": "debt",
        "p10": 5000,
        "p50": 5000,
        "p90": 5000
      },
      {
        "year": 15,
        "indicator": "population",
        "p10": -30000,
        "p50": 80000,
        "p90": 240000
      }
    ]
  },
  "advance": true,
  "rationale": "Elevated independent corridors cover seven districts and avoid the protected box. Provide 80m transfer passage, 800MW power reserve and exposed-district drainage, with moderate debt and 1.2 tax multiplier."
}
```

## 提交 3 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 40
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 40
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
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 25
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 250,
      "p50": 310,
      "p90": 400
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 5000,
      "p50": 5000,
      "p90": 5000
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 100,
      "p90": 190
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500,
      "p90": 6000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Finish comprehensive drainage in advance of future floods. Maintain assets during rail construction; power addition commissions next year. Retain cash and defer debt repayment until services open."
}
```

## 提交 4 / 年 2

```json
{
  "year": 2,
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
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 140,
      "p90": 330
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 4500,
      "p50": 4500,
      "p90": 4500
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 130,
      "p90": 300
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000,
      "p90": 6000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Power is now adequate and all drainage is complete. Maintain the network ahead of year-3 opening, repay a modest bond installment and retain liquidity. Widen commute uncertainty following observed road congestion."
}
```

## 提交 5 / 年 3

```json
{
  "year": 3,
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
                7.284,
                21.094
              ]
            },
            "properties": {
              "station_id": "WnL3",
              "name": "WnL3",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.059999999999999,
                13.254999999999999
              ]
            },
            "properties": {
              "station_id": "WcL3",
              "name": "WcL3",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                5.8100000000000005,
                6.510999999999999
              ]
            },
            "properties": {
              "station_id": "WsL3",
              "name": "WsL3",
              "depth_m": 0,
              "platform_length_m": 160,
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
                  7.284,
                  21.094
                ],
                [
                  10.059999999999999,
                  13.254999999999999
                ],
                [
                  5.8100000000000005,
                  6.510999999999999
                ]
              ]
            },
            "properties": {
              "line_id": "L3",
              "stops": [
                "WnL3",
                "WcL3",
                "WsL3"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 26,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "Wn",
          "to_line": "L3",
          "to_station": "WnL3",
          "walk_m": 140,
          "capacity_pph": 30000
        },
        {
          "from_line": "L1",
          "from_station": "Wc",
          "to_line": "L3",
          "to_station": "WcL3",
          "walk_m": 140,
          "capacity_pph": 30000
        },
        {
          "from_line": "L2",
          "from_station": "Ws",
          "to_line": "L3",
          "to_station": "WsL3",
          "walk_m": 140,
          "capacity_pph": 30000
        }
      ]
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
                23.655,
                21.485
              ]
            },
            "properties": {
              "station_id": "EnL4",
              "name": "EnL4",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.002000000000002,
                12.815999999999999
              ]
            },
            "properties": {
              "station_id": "EcL4",
              "name": "EcL4",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                26.329,
                7.478
              ]
            },
            "properties": {
              "station_id": "EsL4",
              "name": "EsL4",
              "depth_m": 0,
              "platform_length_m": 160,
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
                  23.655,
                  21.485
                ],
                [
                  20.002000000000002,
                  12.815999999999999
                ],
                [
                  26.329,
                  7.478
                ]
              ]
            },
            "properties": {
              "line_id": "L4",
              "stops": [
                "EnL4",
                "EcL4",
                "EsL4"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 26,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "En",
          "to_line": "L4",
          "to_station": "EnL4",
          "walk_m": 140,
          "capacity_pph": 30000
        },
        {
          "from_line": "L1",
          "from_station": "Ec",
          "to_line": "L4",
          "to_station": "EcL4",
          "walk_m": 140,
          "capacity_pph": 30000
        },
        {
          "from_line": "L2",
          "from_station": "Es",
          "to_line": "L4",
          "to_station": "EsL4",
          "walk_m": 140,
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
      "p50": 105,
      "p90": 170
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 10500,
      "p50": 10500,
      "p90": 10500
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 85,
      "p90": 160
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 3000,
      "p50": 7000,
      "p90": 12000
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Existing trains already operate at the turnback limit with eight-car formations. Add independent surface north-south lines on both banks with explicit transfers, relieving eastern crowding and western detours without further river works. Maintain and use limited long-term finance."
}
```

## 提交 6 / 年 4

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
      "p50": 105,
      "p90": 200
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 10000,
      "p50": 10000,
      "p90": 10000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 115,
      "p90": 240
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 2500,
      "p50": 6000,
      "p90": 12000
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "North-south relief lines are due next year; do not buy more trains on already frequency-limited trunks. Maintain, make a small repayment and preserve the operating reserve during construction. Existing housing and job capacities are sufficient."
}
```

## 提交 7 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "power",
      "mw": 300
    },
    {
      "type": "upgrade_service",
      "line_id": "L4",
      "fleet": 26,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 5
    },
    {
      "type": "upgrade_service",
      "line_id": "L2",
      "fleet": 42,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 2
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 10000,
      "p50": 10000,
      "p90": 10000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 135,
      "p90": 270
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 2500,
      "p50": 6000,
      "p90": 12500
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Relief corridors opened but shortest-route demand still crowds L4. Keep full frequency and formations, reduce L2 fare to make its parallel east-bank path more attractive and adjust L4 fare. Add 300 MW reserve for growth and derating, maintain assets and protect cash."
}
```

## 提交 8 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 300
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 115,
      "p90": 200
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 9700,
      "p50": 9700,
      "p90": 9700
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 140,
      "p90": 270
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 3000,
      "p50": 6500,
      "p90": 12000
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Preserve the power reserve scheduled for year 7, maintain assets and make a conservative repayment while fare changes are monitored. No further major capital expansion until cash strengthens."
}
```

## 提交 9 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "upgrade_service",
      "line_id": "L4",
      "fleet": 26,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 8
    },
    {
      "type": "upgrade_service",
      "line_id": "L2",
      "fleet": 42,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "L1",
      "fleet": 42,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 2
    },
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
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 115,
      "p90": 195
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 9200,
      "p50": 9200,
      "p90": 9200
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 145,
      "p90": 270
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 3000,
      "p50": 6000,
      "p90": 11000
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Observed eastern demand still favors L4 while L2 is spare. Preserve capacity, offer zero-fare L2 and a lower L1 fare as alternatives to the crowded premium L4. Maintain, repay 500 and observe the annual response without assuming the adjustment succeeds."
}
```

## 提交 10 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "borrow",
      "amount": 4500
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
                7.314,
                21.224
              ]
            },
            "properties": {
              "station_id": "NW5",
              "name": "NW5",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.685,
                21.615
              ]
            },
            "properties": {
              "station_id": "NE5",
              "name": "NE5",
              "depth_m": 0,
              "platform_length_m": 160,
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
                  7.314,
                  21.224
                ],
                [
                  23.685,
                  21.615
                ]
              ]
            },
            "properties": {
              "line_id": "L5",
              "stops": [
                "NW5",
                "NE5"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 24,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "Wn",
          "to_line": "L5",
          "to_station": "NW5",
          "walk_m": 220,
          "capacity_pph": 30000
        },
        {
          "from_line": "L1",
          "from_station": "En",
          "to_line": "L5",
          "to_station": "NE5",
          "walk_m": 220,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "upgrade_service",
      "line_id": "L4",
      "fleet": 26,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 3
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 120,
      "p90": 210
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 13700,
      "p50": 13700,
      "p90": 13700
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 100,
      "p90": 230
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 7500,
      "p50": 11000,
      "p90": 16000
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Fare tuning alone did not resolve crowding, so restore L4 affordability. Add a direct northern cross-river link to replace the long university-to-tech-park detour through both central stations, relieving multiple trunk sections. Preserve basic-service reserves and maintain assets."
}
```

## 提交 11 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.3
    },
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 300
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 125,
      "p90": 230
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 13400,
      "p50": 13400,
      "p90": 13400
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 140,
      "p90": 300
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 8000,
      "p50": 10000,
      "p90": 14000
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Strengthen recurring revenue to pay maintenance and amortize debt. No more major rail commitments. Preserve service reserve, repay 300, and allow the northern direct link to commission next year."
}
```

## 提交 12 / 年 10

```json
{
  "year": 10,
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
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 95,
      "p50": 145,
      "p90": 230
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 12400,
      "p50": 12400,
      "p90": 12400
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 90,
      "p50": 160,
      "p90": 300
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 6500,
      "p50": 8500,
      "p90": 11500
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Five-line network is now open; preserve asset condition and services. Apply stronger recurring revenue to a 1000 debt repayment, retain liquidity and forecast persistent congestion honestly."
}
```

## 提交 13 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z5",
      "housing": 30000,
      "jobs": 10000
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z7",
      "housing": 0,
      "jobs": 15000
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z1",
      "housing": 0,
      "jobs": 10000
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 105,
      "p50": 175,
      "p90": 275
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 12400,
      "p50": 12400,
      "p90": 12400
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Observed Z5 housing and Z7/Z1 job capacity are approaching their limits. Add small targeted reserves with the required two-year lead time. Maintain all assets, pause repayment for this funded investment and keep basic services protected."
}
```

## 提交 14 / 年 12

```json
{
  "year": 12,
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
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 110,
      "p50": 170,
      "p90": 270
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 11400,
      "p50": 11400,
      "p90": 11400
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Maintain the commissioned network and repay 1000, with small capacity reserves already underway. Current power and water service remain fully supplied; preserve cash to absorb operating or weather shocks."
}
```

## 提交 15 / 年 13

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
      "p10": 110,
      "p50": 165,
      "p90": 265
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 10200,
      "p50": 10200,
      "p90": 10200
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Keep assets and essential services funded, avoid late projects with little operating time, and amortize 1200 while retaining a cash reserve. Forecast remaining congestion from the last observed years."
}
```

## 提交 16 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1400
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 115,
      "p50": 175,
      "p90": 280
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 8800,
      "p50": 8800,
      "p90": 8800
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Final-year policy continues maintenance and essential-service protection, repays 1400 and retains a positive operating buffer. No unfunded or late construction. Forecasts include ongoing congestion and independent flood risk."
}
```