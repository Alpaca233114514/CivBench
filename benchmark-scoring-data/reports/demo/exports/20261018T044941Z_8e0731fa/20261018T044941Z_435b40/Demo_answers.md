# Civilization · baseline:nominal_search · 15 年

实验分数：63.230。合成开发评分，未校准。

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
                7.265519852796324,
                21.359760490365197
              ]
            },
            "properties": {
              "station_id": "N_Z3",
              "name": "西北大学城站",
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
                  10.079731696509432,
                  13.375467921599917
                ],
                [
                  19.681273428467243,
                  13.033081206233206
                ]
              ]
            },
            "properties": {
              "line_id": "N_L1",
              "stops": [
                "N_Z1",
                "N_Z2"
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
                  7.265519852796324,
                  21.359760490365197
                ]
              ]
            },
            "properties": {
              "line_id": "N_L2",
              "stops": [
                "N_Z1",
                "N_Z3"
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
      "transfers": [
        {
          "from_line": "N_L1",
          "from_station": "N_Z1",
          "to_line": "N_L2",
          "to_station": "N_Z1",
          "walk_m": 120,
          "capacity_pph": 16000
        }
      ]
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
      "p10": 236.69833188101074,
      "p50": 259.69833188101074,
      "p90": 282.69833188101074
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
      "p10": 224.69833188101074,
      "p50": 259.69833188101074,
      "p90": 294.69833188101074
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
      "p10": 188.71682331993335,
      "p50": 211.71682331993335,
      "p90": 234.71682331993335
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
      "p10": 176.71682331993335,
      "p50": 211.71682331993335,
      "p90": 246.71682331993335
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
      "p10": 269.3783445180872,
      "p50": 292.3783445180872,
      "p90": 315.3783445180872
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
      "p10": 257.3783445180872,
      "p50": 292.3783445180872,
      "p90": 327.3783445180872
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
      "p10": 239.23708695615738,
      "p50": 262.2370869561574,
      "p90": 285.2370869561574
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
      "p10": 227.23708695615738,
      "p50": 262.2370869561574,
      "p90": 297.2370869561574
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
      "p10": 180.73454462504606,
      "p50": 203.73454462504606,
      "p90": 226.73454462504606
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
      "p10": 168.73454462504606,
      "p50": 203.73454462504606,
      "p90": 238.73454462504606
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
      "p10": 174.2307858295928,
      "p50": 197.2307858295928,
      "p90": 220.2307858295928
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
      "p10": 162.2307858295928,
      "p50": 197.2307858295928,
      "p90": 232.2307858295928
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
      "p10": 206.10327755812577,
      "p50": 229.10327755812577,
      "p90": 252.10327755812577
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
      "p10": 194.10327755812577,
      "p50": 229.10327755812577,
      "p90": 264.1032775581258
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
      "p10": 258.844684203454,
      "p50": 281.844684203454,
      "p90": 304.844684203454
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
      "p10": 246.844684203454,
      "p50": 281.844684203454,
      "p90": 316.844684203454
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
      "p10": 241.82056368686716,
      "p50": 264.82056368686716,
      "p90": 287.82056368686716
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
      "p10": 229.82056368686716,
      "p50": 264.82056368686716,
      "p90": 299.82056368686716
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
      "p10": 345.6256966412867,
      "p50": 368.6256966412867,
      "p90": 391.6256966412867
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
      "p10": 236.77257650203273,
      "p50": 259.77257650203273,
      "p90": 282.77257650203273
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
      "p10": 313.02950015481065,
      "p50": 336.02950015481065,
      "p90": 359.02950015481065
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
      "p10": 316.8989740288959,
      "p50": 339.8989740288959,
      "p90": 362.8989740288959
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