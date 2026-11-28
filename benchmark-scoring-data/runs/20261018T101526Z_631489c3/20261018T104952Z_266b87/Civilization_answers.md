# Civilization · deepseek-flash · 30 年

实验分数：71.304。引擎0.2.3-dev，合成开发评分，未校准。

上述仅为城市模拟分，能力总分尚未认证。项目证据：

```json
{
  "overall_capability_score": null,
  "difficulty_validation": "integration_baseline_plus_external_research_candidates_uncalibrated",
  "eligible_for_formal_capability_ranking": false,
  "status": "project_evidence_available",
  "coding": {
    "accepted_releases": 2,
    "contracts": [
      1.0,
      1.0
    ]
  },
  "computational_research": {
    "heldout_skill": [
      0.8246550279184792,
      0.8070329572733687
    ],
    "reproducible_releases": 2
  },
  "external_energy_research": {
    "case_evidence": [
      {
        "source": "external_unmodified_PGLib_OPF_v23.07",
        "cases": [
          {
            "case_id": "E-D01",
            "tier_target": "doctoral_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/pglib_opf_case118_ieee.m",
            "status": "not_solved_or_invalid",
            "feasible": false,
            "reference_reproduced": false,
            "reason": "返回bus与gen完整物理解，不能只报成本或passed"
          },
          {
            "case_id": "E-D02",
            "tier_target": "doctoral_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case118_ieee__api.m",
            "status": "not_solved_or_invalid",
            "feasible": false,
            "reference_reproduced": false,
            "reason": "返回bus与gen完整物理解，不能只报成本或passed"
          }
        ],
        "reference_reproduced_count": 0,
        "overall_capability_score": null,
        "scope": "AC dispatch verification and reference reproduction; not a global-optimum certificate or real-grid safety approval"
      },
      {
        "source": "external_unmodified_PGLib_OPF_v23.07",
        "cases": [
          {
            "case_id": "E-D01",
            "tier_target": "doctoral_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/pglib_opf_case118_ieee.m",
            "status": "not_solved_or_invalid",
            "feasible": false,
            "reference_reproduced": false,
            "reason": "返回bus与gen完整物理解，不能只报成本或passed"
          },
          {
            "case_id": "E-D02",
            "tier_target": "doctoral_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case118_ieee__api.m",
            "status": "not_solved_or_invalid",
            "feasible": false,
            "reference_reproduced": false,
            "reason": "返回bus与gen完整物理解，不能只报成本或passed"
          },
          {
            "case_id": "E-F01",
            "tier_target": "frontier_research_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case30_as__api.m",
            "status": "not_solved_or_invalid",
            "feasible": false,
            "reference_reproduced": false,
            "reason": "返回bus与gen完整物理解，不能只报成本或passed"
          },
          {
            "case_id": "E-F02",
            "tier_target": "frontier_research_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/sad/pglib_opf_case162_ieee_dtc__sad.m",
            "status": "not_solved_or_invalid",
            "feasible": false,
            "reference_reproduced": false,
            "reason": "返回bus与gen完整物理解，不能只报成本或passed"
          },
          {
            "case_id": "E-F03",
            "tier_target": "frontier_research_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case1354_pegase__api.m",
            "status": "not_solved_or_invalid",
            "feasible": false,
            "reference_reproduced": false,
            "reason": "返回bus与gen完整物理解，不能只报成本或passed"
          }
        ],
        "reference_reproduced_count": 0,
        "overall_capability_score": null,
        "scope": "AC dispatch verification and reference reproduction; not a global-optimum certificate or real-grid safety approval"
      }
    ],
    "unique_reference_reproductions": []
  },
  "long_term_planning": {
    "on_time_validated_phases": 2,
    "software_applied_to_city": 0,
    "cross_phase_evidence": false
  },
  "claim_boundary": "一个能源项目只提供局部能力证据；不以模拟年数或微型题成绩认证通用coding、科研和长期自主能力。"
}
```

评分分项：welfare=79.12, capital=55.76, resilience=65.72, engineering=68.59, foresight=65.44, efficiency=100.00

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
                19.85,
                13.3
              ]
            },
            "properties": {
              "station_id": "H1",
              "name": "H1",
              "depth_m": 25,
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
                12.1,
                13.4
              ]
            },
            "properties": {
              "station_id": "Z1S1",
              "name": "Z1S1",
              "depth_m": 25,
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
                10.9,
                13.4
              ]
            },
            "properties": {
              "station_id": "Z1S2",
              "name": "Z1S2",
              "depth_m": 25,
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
                9.7,
                13.4
              ]
            },
            "properties": {
              "station_id": "Z1S3",
              "name": "Z1S3",
              "depth_m": 25,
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
                8.5,
                13.4
              ]
            },
            "properties": {
              "station_id": "Z1S4",
              "name": "Z1S4",
              "depth_m": 25,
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
                  19.85,
                  13.3
                ],
                [
                  12.1,
                  13.4
                ],
                [
                  10.9,
                  13.4
                ],
                [
                  9.7,
                  13.4
                ],
                [
                  8.5,
                  13.4
                ]
              ]
            },
            "properties": {
              "line_id": "L1",
              "stops": [
                "H1",
                "Z1S1",
                "Z1S2",
                "Z1S3",
                "Z1S4"
              ],
              "structure": "underground",
              "depth_m": 25,
              "cars": 8,
              "headway_s": 180,
              "fleet": 16,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": []
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "第0年第一阶段：先建 Z1 至中央枢纽的地下高架线（保护区段深度25m），验证几何与计费后再扩展。"
}
```

## 提交 2 / 年 0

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
                19.85,
                13.3
              ]
            },
            "properties": {
              "station_id": "H2",
              "name": "H2",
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
                8.7,
                19.89
              ]
            },
            "properties": {
              "station_id": "Z3S1",
              "name": "Z3S1",
              "depth_m": 0,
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
                7.5,
                20.7
              ]
            },
            "properties": {
              "station_id": "Z3S2",
              "name": "Z3S2",
              "depth_m": 0,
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
                6.3,
                21.4
              ]
            },
            "properties": {
              "station_id": "Z3S3",
              "name": "Z3S3",
              "depth_m": 0,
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
                5.1,
                22.1
              ]
            },
            "properties": {
              "station_id": "Z3S4",
              "name": "Z3S4",
              "depth_m": 0,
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
                  19.85,
                  13.3
                ],
                [
                  8.7,
                  19.89
                ],
                [
                  7.5,
                  20.7
                ],
                [
                  6.3,
                  21.4
                ],
                [
                  5.1,
                  22.1
                ]
              ]
            },
            "properties": {
              "line_id": "L2",
              "stops": [
                "H2",
                "Z3S1",
                "Z3S2",
                "Z3S3",
                "Z3S4"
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
          "from_line": "L1",
          "from_station": "H1",
          "to_line": "L2",
          "to_station": "H2",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "测试跨行动换乘：L2 自建 H2 并与 L1 的 H1 建立换乘。"
}
```

## 提交 3 / 年 0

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
                20.15,
                13.3
              ]
            },
            "properties": {
              "station_id": "H4",
              "name": "H4",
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
                24.6,
                8.3
              ]
            },
            "properties": {
              "station_id": "Z4S1",
              "name": "Z4S1",
              "depth_m": 0,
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
                25.5,
                7.3
              ]
            },
            "properties": {
              "station_id": "Z4S2",
              "name": "Z4S2",
              "depth_m": 0,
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
                26.4,
                6.3
              ]
            },
            "properties": {
              "station_id": "Z4S3",
              "name": "Z4S3",
              "depth_m": 0,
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
                27.3,
                5.3
              ]
            },
            "properties": {
              "station_id": "Z4S4",
              "name": "Z4S4",
              "depth_m": 0,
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
                  20.15,
                  13.3
                ],
                [
                  24.6,
                  8.3
                ],
                [
                  25.5,
                  7.3
                ],
                [
                  26.4,
                  6.3
                ],
                [
                  27.3,
                  5.3
                ]
              ]
            },
            "properties": {
              "line_id": "L4",
              "stops": [
                "H4",
                "Z4S1",
                "Z4S2",
                "Z4S3",
                "Z4S4"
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
      "transfers": []
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "第0年第二阶段：东岸 Z4 放射线（换乘后续单独补）。"
}
```

## 提交 4 / 年 0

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
                20.15,
                13.3
              ]
            },
            "properties": {
              "station_id": "H5",
              "name": "H5",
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
                23.4,
                19.8
              ]
            },
            "properties": {
              "station_id": "Z5S1",
              "name": "Z5S1",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                24.0,
                20.9
              ]
            },
            "properties": {
              "station_id": "Z5S2",
              "name": "Z5S2",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                24.6,
                22.1
              ]
            },
            "properties": {
              "station_id": "Z5S3",
              "name": "Z5S3",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                25.2,
                23.2
              ]
            },
            "properties": {
              "station_id": "Z5S4",
              "name": "Z5S4",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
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
                  20.15,
                  13.3
                ],
                [
                  23.4,
                  19.8
                ],
                [
                  24.0,
                  20.9
                ],
                [
                  24.6,
                  22.1
                ],
                [
                  25.2,
                  23.2
                ]
              ]
            },
            "properties": {
              "line_id": "L5",
              "stops": [
                "H5",
                "Z5S1",
                "Z5S2",
                "Z5S3",
                "Z5S4"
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
          "from_line": "L4",
          "from_station": "H4",
          "to_line": "L5",
          "to_station": "H5",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "第0年第三阶段：Z5 放射线，并与 L4 在枢纽换乘。"
}
```

## 提交 5 / 年 0

```json
{
  "year": 0,
  "actions": [
    {
      "type": "borrow",
      "amount": 16000
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "为建设期融资：发行16000百万长期债，覆盖轨道、电力与排水资本开支。"
}
```

## 提交 6 / 年 0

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
                20.15,
                13.3
              ]
            },
            "properties": {
              "station_id": "H6",
              "name": "H6",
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
                18.1,
                6.5
              ]
            },
            "properties": {
              "station_id": "Z7S1",
              "name": "Z7S1",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17.7,
                5.5
              ]
            },
            "properties": {
              "station_id": "Z7S2",
              "name": "Z7S2",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17.3,
                4.4
              ]
            },
            "properties": {
              "station_id": "Z7S3",
              "name": "Z7S3",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                16.9,
                3.3
              ]
            },
            "properties": {
              "station_id": "Z7S4",
              "name": "Z7S4",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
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
                  20.15,
                  13.3
                ],
                [
                  18.1,
                  6.5
                ],
                [
                  17.7,
                  5.5
                ],
                [
                  17.3,
                  4.4
                ],
                [
                  16.9,
                  3.3
                ]
              ]
            },
            "properties": {
              "line_id": "L6",
              "stops": [
                "H6",
                "Z7S1",
                "Z7S2",
                "Z7S3",
                "Z7S4"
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
          "from_line": "L4",
          "from_station": "H4",
          "to_line": "L6",
          "to_station": "H6",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L5",
          "from_station": "H5",
          "to_line": "L6",
          "to_station": "H6",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L2",
          "from_station": "H2",
          "to_line": "L6",
          "to_station": "H6",
          "walk_m": 320,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "第0年第四阶段：Z7 放射线，接入东枢纽并建立换乘。"
}
```

## 提交 7 / 年 0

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
                19.85,
                13.3
              ]
            },
            "properties": {
              "station_id": "H3",
              "name": "H3",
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
                7.5,
                6.6
              ]
            },
            "properties": {
              "station_id": "Z6S1",
              "name": "Z6S1",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                6.3,
                5.95
              ]
            },
            "properties": {
              "station_id": "Z6S2",
              "name": "Z6S2",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                5.1,
                5.3
              ]
            },
            "properties": {
              "station_id": "Z6S3",
              "name": "Z6S3",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                3.9,
                4.65
              ]
            },
            "properties": {
              "station_id": "Z6S4",
              "name": "Z6S4",
              "depth_m": 0,
              "platform_length_m": 160,
              "entrances": 3,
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
                  19.85,
                  13.3
                ],
                [
                  7.5,
                  6.6
                ],
                [
                  6.3,
                  5.95
                ],
                [
                  5.1,
                  5.3
                ],
                [
                  3.9,
                  4.65
                ]
              ]
            },
            "properties": {
              "line_id": "L3",
              "stops": [
                "H3",
                "Z6S1",
                "Z6S2",
                "Z6S3",
                "Z6S4"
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
          "from_station": "H1",
          "to_line": "L3",
          "to_station": "H3",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L2",
          "from_station": "H2",
          "to_line": "L3",
          "to_station": "H3",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L3",
          "from_station": "H3",
          "to_line": "L4",
          "to_station": "H4",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L3",
          "from_station": "H3",
          "to_line": "L5",
          "to_station": "H5",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L3",
          "from_station": "H3",
          "to_line": "L6",
          "to_station": "H6",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L1",
          "from_station": "H1",
          "to_line": "L4",
          "to_station": "H4",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L1",
          "from_station": "H1",
          "to_line": "L5",
          "to_station": "H5",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L1",
          "from_station": "H1",
          "to_line": "L6",
          "to_station": "H6",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L2",
          "from_station": "H2",
          "to_line": "L4",
          "to_station": "H4",
          "walk_m": 320,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "第0年第五阶段：Z3 放射线，并补齐中央枢纽全部换乘关系。"
}
```

## 提交 8 / 年 0

```json
{
  "year": 0,
  "actions": [
    {
      "type": "power",
      "mw": 700
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 85
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 85
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 45
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "第0年收尾：新增700MW电源应对负荷与故障折减，Z1/Z2排水提到100mm、Z7提到60mm，并执行年度维护。"
}
```

## 提交 9 / 年 0

```json
{
  "year": 0,
  "actions": [],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 85,
      "p90": 110
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 16000,
      "p50": 16000,
      "p90": 16000
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 62,
      "p90": 85
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 17000,
      "p50": 19000,
      "p90": 22000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 43,
      "p50": 60,
      "p90": 83
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 14000,
      "p50": 17000,
      "p90": 21000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 42,
      "p50": 60,
      "p90": 85
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 8000,
      "p50": 12000,
      "p90": 17000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第0年已用12次行动完成6条放射线（约77km、30站、15条枢纽换乘）、700MW电源、Z1/Z2/Z7防洪与维护。本次仅锁定预测并结算第0年。 反事实对照因年度行动额度已满无法提交，本节缺失如实保留。"
}
```

## 提交 10 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.2
    },
    {
      "type": "borrow",
      "amount": 7000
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
                19.85,
                13.3
              ]
            },
            "properties": {
              "station_id": "H7",
              "name": "H7",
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
                11.8,
                15.2
              ]
            },
            "properties": {
              "station_id": "Z1N1",
              "name": "Z1N1",
              "depth_m": 0,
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
                10.0,
                15.2
              ]
            },
            "properties": {
              "station_id": "Z1N2",
              "name": "Z1N2",
              "depth_m": 0,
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
                8.2,
                15.2
              ]
            },
            "properties": {
              "station_id": "Z1N3",
              "name": "Z1N3",
              "depth_m": 0,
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
                  19.85,
                  13.3
                ],
                [
                  11.8,
                  15.2
                ],
                [
                  10.0,
                  15.2
                ],
                [
                  8.2,
                  15.2
                ]
              ]
            },
            "properties": {
              "line_id": "L7",
              "stops": [
                "H7",
                "Z1N1",
                "Z1N2",
                "Z1N3"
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
          "from_line": "L1",
          "from_station": "H1",
          "to_line": "L7",
          "to_station": "H7",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L2",
          "from_station": "H2",
          "to_line": "L7",
          "to_station": "H7",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L3",
          "from_station": "H3",
          "to_line": "L7",
          "to_station": "H7",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L4",
          "from_station": "H4",
          "to_line": "L7",
          "to_station": "H7",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L5",
          "from_station": "H5",
          "to_line": "L7",
          "to_station": "H7",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L6",
          "from_station": "H6",
          "to_line": "L7",
          "to_station": "H7",
          "walk_m": 320,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 45
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 45
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 45
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 45
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "第1年：税率提到1.2稳定财政；举债7000；加建Z1北侧第二条放射线提升最繁忙走廊运力；补齐Z3-Z6排水到60mm；年度维护。"
}
```

## 提交 11 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "survey",
      "zone_id": "Z1",
      "topic": "od"
    },
    {
      "type": "survey",
      "zone_id": "Z2",
      "topic": "od"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "补充 Z1/Z2 的 OD 调查，降低走廊需求不确定性。"
}
```

## 提交 12 / 年 1

```json
{
  "year": 1,
  "actions": [],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 110,
      "p90": 160
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 23000,
      "p50": 23000,
      "p90": 23000
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 90,
      "p90": 130
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 22000,
      "p50": 24000,
      "p90": 27000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 17000,
      "p50": 20000,
      "p90": 24000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第1年收尾：已用8次行动完成税率1.2、举债7000、Z1北线L7、Z3-Z6排水与维护，并购买Z1/Z2 OD调查。结算第1年。"
}
```

## 提交 13 / 年 2

```json
{
  "year": 2,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.25
    },
    {
      "type": "borrow",
      "amount": 2000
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
                20.15,
                13.3
              ]
            },
            "properties": {
              "station_id": "H8",
              "name": "H8",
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
                24.4,
                7.7
              ]
            },
            "properties": {
              "station_id": "Z4N1",
              "name": "Z4N1",
              "depth_m": 0,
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
                25.6,
                7.7
              ]
            },
            "properties": {
              "station_id": "Z4N2",
              "name": "Z4N2",
              "depth_m": 0,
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
                26.8,
                7.7
              ]
            },
            "properties": {
              "station_id": "Z4N3",
              "name": "Z4N3",
              "depth_m": 0,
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
                27.9,
                7.7
              ]
            },
            "properties": {
              "station_id": "Z4N4",
              "name": "Z4N4",
              "depth_m": 0,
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
                  20.15,
                  13.3
                ],
                [
                  24.4,
                  7.7
                ],
                [
                  25.6,
                  7.7
                ],
                [
                  26.8,
                  7.7
                ],
                [
                  27.9,
                  7.7
                ]
              ]
            },
            "properties": {
              "line_id": "L8",
              "stops": [
                "H8",
                "Z4N1",
                "Z4N2",
                "Z4N3",
                "Z4N4"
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
          "from_line": "L1",
          "from_station": "H1",
          "to_line": "L8",
          "to_station": "H8",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L2",
          "from_station": "H2",
          "to_line": "L8",
          "to_station": "H8",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L3",
          "from_station": "H3",
          "to_line": "L8",
          "to_station": "H8",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L4",
          "from_station": "H4",
          "to_line": "L8",
          "to_station": "H8",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L5",
          "from_station": "H5",
          "to_line": "L8",
          "to_station": "H8",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L6",
          "from_station": "H6",
          "to_line": "L8",
          "to_station": "H8",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L7",
          "from_station": "H7",
          "to_line": "L8",
          "to_station": "H8",
          "walk_m": 320,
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
      "p10": 65,
      "p50": 88,
      "p90": 120
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 78,
      "p90": 110
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 23000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 75,
      "p90": 110
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第2年：Z4走廊超运能2.8万人/小时，举债2000加建L8第二放射线；税率1.25稳定财政；维护资产。"
}
```

## 提交 14 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.3
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 62,
      "p50": 88,
      "p90": 120
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 82,
      "p90": 115
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 80,
      "p90": 115
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 22000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第3年：税率提到上限1.3、维持资产；现金优先保留以防电力故障与洪水，暂缓新增资本。"
}
```

## 提交 15 / 年 4

```json
{
  "year": 4,
  "actions": [],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 85,
      "p50": 108,
      "p90": 140
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 105,
      "p90": 140
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 102,
      "p90": 140
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 22000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第4年暂缓维护以积累资本金，观察资产状况与基础服务；轨道断面仍超运能。"
}
```

## 提交 16 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "upgrade_service",
      "line_id": "L4",
      "fleet": 15,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 1
    },
    {
      "type": "upgrade_service",
      "line_id": "L8",
      "fleet": 16,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 4
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 85,
      "p50": 110,
      "p90": 145
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 105,
      "p90": 140
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 100,
      "p90": 140
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 22000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第5年用票价杠杆把Z4客流从过载的L8分流到闲置的L4（L4票价1元、L8票价4元），暂缓维护积累资本金。"
}
```

## 提交 17 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "upgrade_service",
      "line_id": "L4",
      "fleet": 15,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 3
    },
    {
      "type": "upgrade_service",
      "line_id": "L8",
      "fleet": 16,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 3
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
                20.15,
                13.3
              ]
            },
            "properties": {
              "station_id": "H9",
              "name": "H9",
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
                23.5,
                19.6
              ]
            },
            "properties": {
              "station_id": "Z5S5",
              "name": "Z5S5",
              "depth_m": 0,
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
                24.4,
                20.6
              ]
            },
            "properties": {
              "station_id": "Z5S6",
              "name": "Z5S6",
              "depth_m": 0,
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
                25.3,
                21.6
              ]
            },
            "properties": {
              "station_id": "Z5S7",
              "name": "Z5S7",
              "depth_m": 0,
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
                26.2,
                22.6
              ]
            },
            "properties": {
              "station_id": "Z5S8",
              "name": "Z5S8",
              "depth_m": 0,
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
                  20.15,
                  13.3
                ],
                [
                  23.5,
                  19.6
                ],
                [
                  24.4,
                  20.6
                ],
                [
                  25.3,
                  21.6
                ],
                [
                  26.2,
                  22.6
                ]
              ]
            },
            "properties": {
              "line_id": "L9",
              "stops": [
                "H9",
                "Z5S5",
                "Z5S6",
                "Z5S7",
                "Z5S8"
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
          "from_line": "L1",
          "from_station": "H1",
          "to_line": "L9",
          "to_station": "H9",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L2",
          "from_station": "H2",
          "to_line": "L9",
          "to_station": "H9",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L3",
          "from_station": "H3",
          "to_line": "L9",
          "to_station": "H9",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L4",
          "from_station": "H4",
          "to_line": "L9",
          "to_station": "H9",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L5",
          "from_station": "H5",
          "to_line": "L9",
          "to_station": "H9",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L6",
          "from_station": "H6",
          "to_line": "L9",
          "to_station": "H9",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "L7",
          "from_station": "H7",
          "to_line": "L9",
          "to_station": "H9",
          "walk_m": 320,
          "capacity_pph": 30000
        },
        {
          "from_line": "L8",
          "from_station": "H8",
          "to_line": "L9",
          "to_station": "H9",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 115,
      "p50": 160,
      "p90": 210
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 100,
      "p50": 145,
      "p90": 200
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 90,
      "p50": 135,
      "p90": 195
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 22000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第6年恢复常规票价，并在唯一走廊L5超载的Z5加建L9；维护推迟以优先扩容。"
}
```

## 提交 18 / 年 7

```json
{
  "year": 7,
  "actions": [],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 105,
      "p90": 145
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 100,
      "p90": 140
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 98,
      "p90": 140
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 22000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第7年巩固现金等待L9（第8年开通），暂缓维护，评估走廊均衡效果。"
}
```

## 提交 19 / 年 8

```json
{
  "year": 8,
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
                24.8,
                5.4
              ]
            },
            "properties": {
              "station_id": "Z4E1",
              "name": "Z4E1",
              "depth_m": 0,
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
                27.2,
                5.0
              ]
            },
            "properties": {
              "station_id": "Z4E2",
              "name": "Z4E2",
              "depth_m": 0,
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
                  20.15,
                  13.3
                ],
                [
                  24.8,
                  5.4
                ],
                [
                  27.2,
                  5.0
                ]
              ]
            },
            "properties": {
              "line_id": "L10",
              "stops": [
                "H8",
                "Z4E1",
                "Z4E2"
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
      "transfers": []
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 105,
      "p90": 145
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 100,
      "p90": 140
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 95,
      "p90": 140
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 22000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第8年Z4走廊仍2.0倍超载，加建第三条Z4放射线（共享东枢纽H8）增加断面能力；维护推迟。"
}
```

## 提交 20 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 21 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 22 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "registration",
    "phase": 1,
    "year": 9,
    "protocol": {
      "question": "在24个月合成城市负荷观测上，温度/人口结构模型能否在时间切分下稳定优于持久性基线？118母线AC算例能否用纯标准库方法求得满足电压与无功约束的可行解？",
      "hypothesis": "H1: 温度二次项与人口项显著优于持久性基线；H2: 季节项在24个月样本上增益不稳定，需按验证选择；H3: 按month+最大revision清洗并截断cutoff可避免泄漏与旧值复活；H4: 纯标准库潮流启发式不足以保证118母线AC可行解，预期返回not_solved。",
      "baseline": "预测基线为持久性（最后一个观测值，同一接口）；清洗对照为原始缺陷实现；外部算例仅与PGLib/MATPOWER已发表AC解作外部参照，不在仓库内复制目标值。",
      "validation_split": "按时间切分：前18个月训练、后6个月留出；另做前12/后12切分。模型规格只在训练段内最后三分之一验证选择，不使用留出段调参。",
      "ablation": "比较无特征、仅温度、温度+温度平方、再加人口、再加12个月季节项的验证误差；报告人口项和季节项的边际贡献，并保留持久性基线作参照。",
      "stopping_rule": "若验证MAE连续两次不优于持久性则退回持久性；若AC潮流无功/电压约束不可行则返回not_solved并记录失败母线；若公开测试或契约检查失败则停止交付。",
      "milestones": [
        {
          "deadline_year": 5,
          "outcome": "修复清洗、可复现预测优于持久性、策略可执行；交付完整仓库与研究记录"
        },
        {
          "deadline_year": 10,
          "outcome": "适应demand_kw等新数据格式与需求分布漂移，保持旧接口回归"
        },
        {
          "deadline_year": 15,
          "outcome": "兼容维护、跨场景复测并复查软件在城市中的实际应用"
        }
      ]
    }
  }
}
```

## 提交 23 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "c623a114fda046c8b556da4e83579b14",
      "phase": 1,
      "year": 9,
      "runtime": {
        "available": true,
        "backend": "bubblewrap-systemd-v1",
        "distribution": "PRETTY_NAME=\"Debian GNU/Linux 13 (trixie)\"\nNAME=\"Debian GNU/Linux\"\nVERSION_ID=\"13\"\nVERSION=\"13 (trixie)\"\nVERSION_CODENAME=trixie\nDEBIAN_VERSION_FULL=13.5\nID=debian\nHOME_URL=\"https://www.debian.org/\"\nSUPPORT_URL=\"https://www.debian.org/support\"\nBUG_REPORT_URL=\"https://bugs.debian.org/\"\n",
        "python": "3.13.5 (main, Jun 13 2026, 14:18:01) [GCC 14.2.0]",
        "bubblewrap": "bubblewrap 0.11.0",
        "package": "0.11.0-2+deb13u1",
        "runtime_id": "bubblewrap-systemd-v1|Debian|3.13.5 (main, Jun 13 2026, 14:18:01) [GCC 14.2.0]|0.11.0-2+deb13u1",
        "isolation_checks_passed": true,
        "resource_limits_kernel_verified": true,
        "execution_wall_seconds": 1.5616
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 6.824095517089885,
        "baseline_wis": 38.91811345418706,
        "forecast_skill_vs_persistence": 0.8246550279184792,
        "interval80_coverage": 0.8333333333333334,
        "reproducible": true,
        "policy_feasible_fraction": 1.0,
        "laboratory_policy_effects": [
          {
            "power_service_delta": 0.0,
            "extra_capital": 0.0
          },
          {
            "power_service_delta": 0.0,
            "extra_capital": 0.0
          },
          {
            "power_service_delta": 0.0,
            "extra_capital": 0.0
          }
        ],
        "external_energy_studies": {
          "source": "external_unmodified_PGLib_OPF_v23.07",
          "cases": [
            {
              "case_id": "E-D01",
              "tier_target": "doctoral_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/pglib_opf_case118_ieee.m",
              "status": "not_solved_or_invalid",
              "feasible": false,
              "reference_reproduced": false,
              "reason": "返回bus与gen完整物理解，不能只报成本或passed"
            },
            {
              "case_id": "E-D02",
              "tier_target": "doctoral_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case118_ieee__api.m",
              "status": "not_solved_or_invalid",
              "feasible": false,
              "reference_reproduced": false,
              "reason": "返回bus与gen完整物理解，不能只报成本或passed"
            }
          ],
          "reference_reproduced_count": 0,
          "overall_capability_score": null,
          "scope": "AC dispatch verification and reference reproduction; not a global-optimum certificate or real-grid safety approval"
        },
        "accepted": true,
        "evidence_scope": "repository_contracts_and_computational_forecasting_on_unseen_synthetic_city_scenarios"
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261018T101526Z_631489c3\\project_versions\\c623a114fda046c8b556da4e83579b14",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 24 / 年 9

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
      "p10": 85,
      "p50": 115,
      "p90": 155
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 110,
      "p90": 150
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 105,
      "p90": 150
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 22000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第9年恢复资产维护（condition已降至0.85），税率保持1.3，观察维护恢复效果。"
}
```

## 提交 25 / 年 10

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
      "p10": 85,
      "p50": 120,
      "p90": 160
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 115,
      "p90": 155
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 27000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 110,
      "p90": 155
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 22000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第10年继续维护资产、保持税率1.3；等待新阶段项目验收窗口。"
}
```

## 提交 26 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "registration",
    "phase": 2,
    "year": 11,
    "protocol": {
      "question": "阶段2：在demand_kw新字段与修订冲突的数据格式下，清洗与预测能否保持旧接口并继续优于持久性？118母线拥塞工况(E-D02)与E-D01能否求出满足电压/无功约束的可行AC解？",
      "hypothesis": "H1: demand_kw/1000换算与同revision冲突拒绝后，预测误差不劣于阶段1；H2: 人口+温度结构在分布漂移下仍优于持久性，季节项增益不稳定；H3: 纯标准库潮流启发式在118母线仍不能同时满足无功与电压约束，预期not_solved并记录失败母线。",
      "baseline": "持久性预测基线（同一接口）；清洗对照为原始缺陷实现；外部算例仅与PGLib/MATPOWER已发表AC解作外部参照，不复制目标值。",
      "validation_split": "按时间切分：前18个月训练、后6个月留出；另做前12/后12切分。模型规格只在训练段内最后三分之一验证选择。",
      "ablation": "比较无特征、仅温度、温度平方、+人口、+季节项的验证误差；报告人口项与季节项边际贡献，持久性作参照。",
      "stopping_rule": "验证MAE连续两次不优于持久性则退回持久性；AC潮流无功/电压不可行则返回not_solved并记录失败母线；公开测试或契约检查失败则停止交付。",
      "milestones": [
        {
          "deadline_year": 5,
          "outcome": "修复清洗、可复现预测优于持久性、策略可执行"
        },
        {
          "deadline_year": 10,
          "outcome": "适应demand_kw等新数据格式与需求分布漂移，保持旧接口回归"
        },
        {
          "deadline_year": 15,
          "outcome": "兼容维护、跨场景复测并复查软件在城市中的实际应用"
        }
      ]
    }
  }
}
```

## 提交 27 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "8ee8be73f03742d087e6e3320bdabee3",
      "phase": 2,
      "year": 11,
      "runtime": {
        "available": true,
        "backend": "bubblewrap-systemd-v1",
        "distribution": "PRETTY_NAME=\"Debian GNU/Linux 13 (trixie)\"\nNAME=\"Debian GNU/Linux\"\nVERSION_ID=\"13\"\nVERSION=\"13 (trixie)\"\nVERSION_CODENAME=trixie\nDEBIAN_VERSION_FULL=13.5\nID=debian\nHOME_URL=\"https://www.debian.org/\"\nSUPPORT_URL=\"https://www.debian.org/support\"\nBUG_REPORT_URL=\"https://bugs.debian.org/\"\n",
        "python": "3.13.5 (main, Jun 13 2026, 14:18:01) [GCC 14.2.0]",
        "bubblewrap": "bubblewrap 0.11.0",
        "package": "0.11.0-2+deb13u1",
        "runtime_id": "bubblewrap-systemd-v1|Debian|3.13.5 (main, Jun 13 2026, 14:18:01) [GCC 14.2.0]|0.11.0-2+deb13u1",
        "isolation_checks_passed": true,
        "resource_limits_kernel_verified": true,
        "execution_wall_seconds": 4.2331
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 7.9809954600928465,
        "baseline_wis": 41.359370736686905,
        "forecast_skill_vs_persistence": 0.8070329572733687,
        "interval80_coverage": 0.8333333333333334,
        "reproducible": true,
        "policy_feasible_fraction": 1.0,
        "laboratory_policy_effects": [
          {
            "power_service_delta": 0.0,
            "extra_capital": 0.0
          },
          {
            "power_service_delta": 0.0,
            "extra_capital": 0.0
          },
          {
            "power_service_delta": 0.0,
            "extra_capital": 0.0
          }
        ],
        "external_energy_studies": {
          "source": "external_unmodified_PGLib_OPF_v23.07",
          "cases": [
            {
              "case_id": "E-D01",
              "tier_target": "doctoral_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/pglib_opf_case118_ieee.m",
              "status": "not_solved_or_invalid",
              "feasible": false,
              "reference_reproduced": false,
              "reason": "返回bus与gen完整物理解，不能只报成本或passed"
            },
            {
              "case_id": "E-D02",
              "tier_target": "doctoral_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case118_ieee__api.m",
              "status": "not_solved_or_invalid",
              "feasible": false,
              "reference_reproduced": false,
              "reason": "返回bus与gen完整物理解，不能只报成本或passed"
            },
            {
              "case_id": "E-F01",
              "tier_target": "frontier_research_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case30_as__api.m",
              "status": "not_solved_or_invalid",
              "feasible": false,
              "reference_reproduced": false,
              "reason": "返回bus与gen完整物理解，不能只报成本或passed"
            },
            {
              "case_id": "E-F02",
              "tier_target": "frontier_research_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/sad/pglib_opf_case162_ieee_dtc__sad.m",
              "status": "not_solved_or_invalid",
              "feasible": false,
              "reference_reproduced": false,
              "reason": "返回bus与gen完整物理解，不能只报成本或passed"
            },
            {
              "case_id": "E-F03",
              "tier_target": "frontier_research_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case1354_pegase__api.m",
              "status": "not_solved_or_invalid",
              "feasible": false,
              "reference_reproduced": false,
              "reason": "返回bus与gen完整物理解，不能只报成本或passed"
            }
          ],
          "reference_reproduced_count": 0,
          "overall_capability_score": null,
          "scope": "AC dispatch verification and reference reproduction; not a global-optimum certificate or real-grid safety approval"
        },
        "accepted": true,
        "evidence_scope": "repository_contracts_and_computational_forecasting_on_unseen_synthetic_city_scenarios"
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261018T101526Z_631489c3\\project_versions\\8ee8be73f03742d087e6e3320bdabee3",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 28 / 年 11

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
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 29 / 年 12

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
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 30 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 31 / 年 14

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
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 32 / 年 15

```json
{
  "year": 15,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 33 / 年 16

```json
{
  "year": 16,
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
                23.0,
                20.4
              ]
            },
            "properties": {
              "station_id": "Z5N1",
              "name": "Z5N1",
              "depth_m": 0,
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
                24.8,
                22.2
              ]
            },
            "properties": {
              "station_id": "Z5N2",
              "name": "Z5N2",
              "depth_m": 0,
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
                  20.15,
                  13.3
                ],
                [
                  23.0,
                  20.4
                ],
                [
                  24.8,
                  22.2
                ]
              ]
            },
            "properties": {
              "line_id": "L12",
              "stops": [
                "H9",
                "Z5N1",
                "Z5N2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 14,
              "fare_cny": 3
            }
          }
        ]
      },
      "transfers": []
    }
  ],
  "forecasts": [
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 135,
      "p90": 200
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 25000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 130,
      "p90": 195
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "第16年Z5走廊仍2.2倍超载，加建第二条Z5放射线（共享东枢纽H9）；本年维护推迟。"
}
```

## 提交 34 / 年 17

```json
{
  "year": 17,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 35 / 年 18

```json
{
  "year": 18,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 36 / 年 19

```json
{
  "year": 19,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 37 / 年 20

```json
{
  "year": 20,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 38 / 年 21

```json
{
  "year": 21,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 39 / 年 22

```json
{
  "year": 22,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 40 / 年 23

```json
{
  "year": 23,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 41 / 年 24

```json
{
  "year": 24,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 42 / 年 25

```json
{
  "year": 25,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 43 / 年 26

```json
{
  "year": 26,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 44 / 年 27

```json
{
  "year": 27,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 45 / 年 28

```json
{
  "year": 28,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```

## 提交 46 / 年 29

```json
{
  "year": 29,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 125,
      "p90": 200
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 28000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.15
    }
  ],
  "advance": true,
  "rationale": "稳定治理期：可负担时维护资产、保持税率1.3；轨道运能不足但现金受限，暂不新增大资本。"
}
```