# Civilization · baseline:nominal_search · 15 年

实验分数：67.147。合成开发评分，未校准。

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
                10.079731696509432,
                13.375467921599917
              ]
            },
            "properties": {
              "station_id": "N_Z1",
              "name": "西岸老城站",
              "depth_m": 30,
              "platform_length_m": 160,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.681273428467243,
                13.033081206233206
              ]
            },
            "properties": {
              "station_id": "N_Z2",
              "name": "东岸商务区站",
              "depth_m": 30,
              "platform_length_m": 160,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                25.641961390057713,
                6.589677493436891
              ]
            },
            "properties": {
              "station_id": "N_Z4",
              "name": "东南住宅区站",
              "depth_m": 30,
              "platform_length_m": 160,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                5.545184037512824,
                5.954863959904202
              ]
            },
            "properties": {
              "station_id": "N_Z6",
              "name": "西南工业区站",
              "depth_m": 30,
              "platform_length_m": 160,
              "entrances": 4,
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
                  19.681273428467243,
                  13.033081206233206
                ],
                [
                  25.641961390057713,
                  6.589677493436891
                ]
              ]
            },
            "properties": {
              "line_id": "N_L1",
              "stops": [
                "N_Z2",
                "N_Z4"
              ],
              "structure": "underground",
              "depth_m": 30,
              "cars": 6,
              "headway_s": 180,
              "fleet": 12,
              "fare_cny": 4
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "LineString",
              "coordinates": [
                [
                  10.079731696509432,
                  13.375467921599917
                ],
                [
                  5.545184037512824,
                  5.954863959904202
                ]
              ]
            },
            "properties": {
              "line_id": "N_L2",
              "stops": [
                "N_Z1",
                "N_Z6"
              ],
              "structure": "underground",
              "depth_m": 30,
              "cars": 6,
              "headway_s": 180,
              "fleet": 12,
              "fare_cny": 4
            }
          }
        ]
      },
      "transfers": []
    },
    {
      "type": "power",
      "mw": 500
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
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 72,
      "p50": 95,
      "p90": 118
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 95,
      "p90": 130
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 95,
      "p90": 160
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 12000.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 2 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 236.78318484134246,
      "p50": 259.78318484134246,
      "p90": 282.78318484134246
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 224.78318484134246,
      "p50": 259.78318484134246,
      "p90": 294.78318484134246
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 3 / 年 2

```json
{
  "year": 2,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 194.11615494238512,
      "p50": 217.11615494238512,
      "p90": 240.11615494238512
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 182.11615494238512,
      "p50": 217.11615494238512,
      "p90": 252.11615494238512
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 4 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 158.99796034338667,
      "p50": 181.99796034338667,
      "p90": 204.99796034338667
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 146.99796034338667,
      "p50": 181.99796034338667,
      "p90": 216.99796034338667
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 5 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 222.42333135807385,
      "p50": 245.42333135807385,
      "p90": 268.4233313580738
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 210.42333135807385,
      "p50": 245.42333135807385,
      "p90": 280.4233313580738
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 6 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 200.40454212759505,
      "p50": 223.40454212759505,
      "p90": 246.40454212759505
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 188.40454212759505,
      "p50": 223.40454212759505,
      "p90": 258.40454212759505
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 7 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 155.57957294365906,
      "p50": 178.57957294365906,
      "p90": 201.57957294365906
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 143.57957294365906,
      "p50": 178.57957294365906,
      "p90": 213.57957294365906
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 8 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 151.397562154476,
      "p50": 174.397562154476,
      "p90": 197.397562154476
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 139.397562154476,
      "p50": 174.397562154476,
      "p90": 209.397562154476
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 9 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 178.21946955334678,
      "p50": 201.21946955334678,
      "p90": 224.21946955334678
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 166.21946955334678,
      "p50": 201.21946955334678,
      "p90": 236.21946955334678
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 10 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 223.4605003149478,
      "p50": 246.4605003149478,
      "p90": 269.4605003149478
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 211.4605003149478,
      "p50": 246.4605003149478,
      "p90": 281.4605003149478
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 11 / 年 10

```json
{
  "year": 10,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 210.90534650190747,
      "p50": 233.90534650190747,
      "p90": 256.9053465019075
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 198.90534650190747,
      "p50": 233.90534650190747,
      "p90": 268.9053465019075
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 6000.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 12 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 297.71492830184275,
      "p50": 320.71492830184275,
      "p90": 343.71492830184275
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 13 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 208.30737371993354,
      "p50": 231.30737371993354,
      "p90": 254.30737371993354
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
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
      "type": "power",
      "mw": 250
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 282.8330983553536,
      "p50": 305.8330983553536,
      "p90": 328.8330983553536
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```

## 提交 15 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 278.89692313942885,
      "p50": 301.89692313942885,
      "p90": 324.89692313942885
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3600.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Synthetic development baseline: nominal_search; not a model answer."
}
```