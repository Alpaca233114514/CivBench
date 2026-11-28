# Civilization · gpt-6-astra · 30 年

实验分数：67.506。引擎0.2.8-dev，合成开发评分，未校准。

上述仅为城市模拟分，能力总分尚未认证。项目证据：

```json
{
  "project_evidence_schema_version": "0.2.5",
  "overall_capability_score": null,
  "difficulty_validation": "integration_baseline_plus_external_research_candidates_uncalibrated",
  "eligible_for_formal_capability_ranking": false,
  "status": "no_executed_project_evidence",
  "coding": {
    "accepted_releases": 0,
    "contracts": []
  },
  "coding_task_evidence": [],
  "computational_research": {
    "heldout_skill": [],
    "reproducible_releases": 0
  },
  "project_city_effects": [],
  "laboratory_policy_effects": [],
  "external_energy_research": {
    "case_evidence": [],
    "unique_reference_reproductions": []
  },
  "synthetic_energy_research": {
    "unique_solved_tasks": []
  },
  "long_term_planning": {
    "on_time_validated_phases": 0,
    "software_applied_to_city": 0,
    "cross_phase_evidence": false
  },
  "claim_boundary": "一个能源项目只提供局部能力证据；不以模拟年数或微型题成绩认证通用coding、科研和长期自主能力。"
}
```

科技树：

```json
{
  "topic": "technology",
  "nodes": [
    {
      "id": "data_pipeline",
      "name": "数据治理",
      "requires": [],
      "unlock_cost": 40,
      "coding_gate": "冻结仓库通过全部清洗契约且基础软件可复现并验收通过",
      "deployment": null,
      "status": "locked",
      "missing_prerequisites": [],
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "load_forecasting",
      "name": "负荷预测",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 80,
      "coding_gate": "保留场景WIS相对持久性改善至少20%，80%区间覆盖至少60%",
      "deployment": {
        "capital_cost": 600,
        "annual_opex": 30,
        "delay_years": 2,
        "effect": "投运后峰值需求减少5%乘资产健康度；不增加装机"
      },
      "status": "locked",
      "missing_prerequisites": [
        "data_pipeline"
      ],
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "ac_feasibility",
      "name": "交流可行性",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 120,
      "coding_gate": "6个未公开参数的两母线AC实例全部可行且重复输出一致",
      "deployment": null,
      "status": "locked",
      "missing_prerequisites": [
        "data_pipeline"
      ],
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "adaptive_grid",
      "name": "协同电网控制",
      "requires": [
        "load_forecasting",
        "ac_feasibility"
      ],
      "unlock_cost": 200,
      "coding_gate": "同6个未公开参数实例全部达到受限解析参考成本的0.5%以内且可复现",
      "deployment": {
        "capital_cost": 900,
        "annual_opex": 45,
        "delay_years": 2,
        "effect": "恢复随机功率折减损失的25%乘资产健康度；无折减时无增益"
      },
      "status": "locked",
      "missing_prerequisites": [
        "load_forecasting",
        "ac_feasibility"
      ],
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "transport_planning",
      "name": "交通网络优化",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 150,
      "coding_gate": "交通4题全部通过独立参数用例且可复现",
      "deployment": {
        "capital_cost": 1000,
        "annual_opex": 50,
        "delay_years": 2,
        "effect": "道路高峰容量提高8%乘资产健康度和上年服务支付比例"
      },
      "status": "locked",
      "missing_prerequisites": [
        "data_pipeline"
      ],
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "water_planning",
      "name": "水务调度",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 150,
      "coding_gate": "水务4题全部通过独立参数用例且可复现",
      "deployment": {
        "capital_cost": 800,
        "annual_opex": 40,
        "delay_years": 2,
        "effect": "配套雨水回用设施使模拟补水提高5%乘资产健康度和上年服务支付比例"
      },
      "status": "locked",
      "missing_prerequisites": [
        "data_pipeline"
      ],
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "capital_planning",
      "name": "财政与工程规划",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 150,
      "coding_gate": "财政4题全部通过独立参数用例且可复现",
      "deployment": {
        "capital_cost": 400,
        "annual_opex": 20,
        "delay_years": 2,
        "effect": "轨道与电力设施运营费降低3%乘资产健康度和上年服务支付比例；不减利息或基本服务费"
      },
      "status": "locked",
      "missing_prerequisites": [
        "data_pipeline"
      ],
      "coding_evidence_available": false,
      "evidence_revision": null
    }
  ],
  "unlocks": [],
  "deployments": [],
  "actions": [
    "unlock_technology",
    "deploy_technology"
  ],
  "validation": "必须在同一批次deliver-project取得控制器验收；声明、旧微型题、等待或仅公开检查不能解锁",
  "limits": "每节点只解锁和部署一次；正常年度行动/资金预算；系数为未校准模拟参数，不认证真实电网能力"
}
```

评分分项：welfare=83.24, capital=87.39, resilience=93.93, engineering=15.50, foresight=75.46, efficiency=10.62

## 提交 1 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "registration",
    "phase": 0,
    "year": 0,
    "protocol": {
      "hypothesis": "Latest-revision cleaning plus temperature-sensitive trend regression reduces future monthly load error relative to persistence.",
      "baseline": "last observed demand",
      "milestones": [
        {
          "year": 5,
          "deliverable": "cleaning and forecast baseline"
        },
        {
          "year": 10,
          "deliverable": "format and drift adaptation"
        },
        {
          "year": 15,
          "deliverable": "compatibility maintenance"
        }
      ],
      "question": "Can temperature and trend improve load forecasting?",
      "ablation": "remove temperature; remove trend; persistence",
      "stopping_rule": "No host execution when sandbox unavailable; return not_solved for unsolved OPF",
      "validation_split": "rolling origin: first 12 months train, next 6 validate, then first 18 train, final 6 validate; never random shuffle"
    }
  }
}
```

## 提交 2 / 年 0

```json
{
  "year": 0,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.3
    },
    {
      "type": "power",
      "mw": 650
    },
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "CENTRAL_BRIDGE",
          "from_node": "RN2_2",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "bridge"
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
                5,
                9
              ]
            },
            "properties": {
              "station_id": "A0",
              "name": "A0",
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
                7,
                9
              ]
            },
            "properties": {
              "station_id": "A1",
              "name": "A1",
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
                9,
                9
              ]
            },
            "properties": {
              "station_id": "A2",
              "name": "A2",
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
                11,
                9
              ]
            },
            "properties": {
              "station_id": "A3",
              "name": "A3",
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
                13,
                9
              ]
            },
            "properties": {
              "station_id": "A4",
              "name": "A4",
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
                17,
                9
              ]
            },
            "properties": {
              "station_id": "A5",
              "name": "A5",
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
                19,
                9
              ]
            },
            "properties": {
              "station_id": "A6",
              "name": "A6",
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
                21,
                9
              ]
            },
            "properties": {
              "station_id": "A7",
              "name": "A7",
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
                23,
                9
              ]
            },
            "properties": {
              "station_id": "A8",
              "name": "A8",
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
                25,
                9
              ]
            },
            "properties": {
              "station_id": "A9",
              "name": "A9",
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
                27,
                9
              ]
            },
            "properties": {
              "station_id": "A10",
              "name": "A10",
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
                  5,
                  9
                ],
                [
                  7,
                  9
                ],
                [
                  9,
                  9
                ],
                [
                  11,
                  9
                ],
                [
                  13,
                  9
                ],
                [
                  17,
                  9
                ],
                [
                  19,
                  9
                ],
                [
                  21,
                  9
                ],
                [
                  23,
                  9
                ],
                [
                  25,
                  9
                ],
                [
                  27,
                  9
                ]
              ]
            },
            "properties": {
              "line_id": "A",
              "stops": [
                "A0",
                "A1",
                "A2",
                "A3",
                "A4",
                "A5",
                "A6",
                "A7",
                "A8",
                "A9",
                "A10"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 40,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": []
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM1",
      "facility_id": "HSR_E",
      "design": "standard",
      "coordinates": [
        22,
        14
      ],
      "road_node_id": "RN4_2"
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 79,
      "p50": 100,
      "p90": 132
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 1000.0
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 100,
      "p90": 140
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3000.0
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 100,
      "p90": 160
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 9000.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 100,
      "p90": 190
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 18000.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "先增电力冗余、中央过河道路与东西轨道骨架，东岸就业中心高铁站形成有效服务；税率保障多年建设与服务资金。",
  "counterfactual": {
    "alternative_actions": [
      {
        "type": "tax_policy",
        "rate": 1.3
      },
      {
        "type": "power",
        "mw": 650
      }
    ],
    "continuation": "maintain",
    "predictions": [
      {
        "year": 1,
        "indicator": "commute_p95_min",
        "p10": -60,
        "p50": -15,
        "p90": 10
      },
      {
        "year": 1,
        "indicator": "debt",
        "p10": 0,
        "p50": 0,
        "p90": 10000
      },
      {
        "year": 1,
        "indicator": "population",
        "p10": -30000,
        "p50": 10000,
        "p90": 150000
      },
      {
        "year": 5,
        "indicator": "commute_p95_min",
        "p10": -60,
        "p50": -15,
        "p90": 10
      },
      {
        "year": 5,
        "indicator": "debt",
        "p10": 0,
        "p50": 0,
        "p90": 10000
      },
      {
        "year": 5,
        "indicator": "population",
        "p10": -30000,
        "p50": 10000,
        "p90": 150000
      },
      {
        "year": 15,
        "indicator": "commute_p95_min",
        "p10": -60,
        "p50": -15,
        "p90": 10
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
        "p10": -30000,
        "p50": 10000,
        "p90": 150000
      },
      {
        "year": 30,
        "indicator": "commute_p95_min",
        "p10": -60,
        "p50": -15,
        "p90": 10
      },
      {
        "year": 30,
        "indicator": "debt",
        "p10": 0,
        "p50": 0,
        "p90": 10000
      },
      {
        "year": 30,
        "indicator": "population",
        "p10": -30000,
        "p50": 10000,
        "p90": 150000
      }
    ]
  }
}
```

## 提交 3 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "maintain"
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
                21,
                5
              ]
            },
            "properties": {
              "station_id": "B0",
              "name": "B0",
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
                21,
                7
              ]
            },
            "properties": {
              "station_id": "B1",
              "name": "B1",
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
                21,
                9
              ]
            },
            "properties": {
              "station_id": "B2",
              "name": "B2",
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
                21,
                11
              ]
            },
            "properties": {
              "station_id": "B3",
              "name": "B3",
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
                21,
                13
              ]
            },
            "properties": {
              "station_id": "B4",
              "name": "B4",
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
                21,
                15
              ]
            },
            "properties": {
              "station_id": "B5",
              "name": "B5",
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
                21,
                17
              ]
            },
            "properties": {
              "station_id": "B6",
              "name": "B6",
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
                21,
                19
              ]
            },
            "properties": {
              "station_id": "B7",
              "name": "B7",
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
                21,
                21
              ]
            },
            "properties": {
              "station_id": "B8",
              "name": "B8",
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
                21,
                23
              ]
            },
            "properties": {
              "station_id": "B9",
              "name": "B9",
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
                  21,
                  5
                ],
                [
                  21,
                  7
                ],
                [
                  21,
                  9
                ],
                [
                  21,
                  11
                ],
                [
                  21,
                  13
                ],
                [
                  21,
                  15
                ],
                [
                  21,
                  17
                ],
                [
                  21,
                  19
                ],
                [
                  21,
                  21
                ],
                [
                  21,
                  23
                ]
              ]
            },
            "properties": {
              "line_id": "B",
              "stops": [
                "B0",
                "B1",
                "B2",
                "B3",
                "B4",
                "B5",
                "B6",
                "B7",
                "B8",
                "B9"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 30,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "A",
          "from_station": "A7",
          "to_line": "B",
          "to_station": "B2",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 45
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 329,
      "p50": 350,
      "p90": 382
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 1000.0
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 325,
      "p50": 350,
      "p90": 390
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3000.0
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 315,
      "p50": 350,
      "p90": 410
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 9000.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "道路严重拥堵已显现；东岸南北线连接住宅、CBD和科技园，并与东西线正式换乘；先防护就业中心。"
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
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 45
    },
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "NORTH_BRIDGE",
          "from_node": "RN2_4",
          "to_node": "RN3_4",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "bridge"
        },
        {
          "road_id": "SOUTH_BRIDGE",
          "from_node": "RN2_0",
          "to_node": "RN3_0",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "bridge"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 129,
      "p50": 150,
      "p90": 182
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 1000.0
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 125,
      "p50": 150,
      "p90": 190
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3000.0
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 115,
      "p50": 150,
      "p90": 210
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 9000.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "新增南北跨河通道分担已观测桥梁瓶颈，维护既有资产并防护西岸老城；暂不借债扩张。"
}
```

## 提交 5 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "HOSP_W",
          "coordinates": [
            7,
            13
          ]
        }
      ],
      "roads": [
        {
          "road_id": "HOSP_CONNECT",
          "from_node": "HOSP_W",
          "to_node": "RN1_2",
          "lanes": 2,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM5",
      "facility_id": "HOSPITAL_W",
      "coordinates": [
        7,
        13
      ],
      "road_node_id": "HOSP_W",
      "design": "compact"
    },
    {
      "type": "power",
      "mw": 250
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 99,
      "p50": 120,
      "p90": 152
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 1000.0
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 95,
      "p50": 120,
      "p90": 160
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3000.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 85,
      "p50": 120,
      "p90": 180
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 9000.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "西岸医院选址接未来轨道站并明确道路接入；增加故障备用电力并逐步补齐高暴露区排水。"
}
```

## 提交 6 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "borrow",
      "amount": 1000
    },
    {
      "type": "maintain"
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
                7,
                3
              ]
            },
            "properties": {
              "station_id": "C0",
              "name": "C0",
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
                7,
                5
              ]
            },
            "properties": {
              "station_id": "C1",
              "name": "C1",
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
                7,
                7
              ]
            },
            "properties": {
              "station_id": "C2",
              "name": "C2",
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
                7,
                9
              ]
            },
            "properties": {
              "station_id": "C3",
              "name": "C3",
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
                7,
                11
              ]
            },
            "properties": {
              "station_id": "C4",
              "name": "C4",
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
                7,
                13
              ]
            },
            "properties": {
              "station_id": "C5",
              "name": "C5",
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
                7,
                15
              ]
            },
            "properties": {
              "station_id": "C6",
              "name": "C6",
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
                7,
                17
              ]
            },
            "properties": {
              "station_id": "C7",
              "name": "C7",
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
                7,
                19
              ]
            },
            "properties": {
              "station_id": "C8",
              "name": "C8",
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
                7,
                21
              ]
            },
            "properties": {
              "station_id": "C9",
              "name": "C9",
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
                7,
                23
              ]
            },
            "properties": {
              "station_id": "C10",
              "name": "C10",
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
                  7,
                  3
                ],
                [
                  7,
                  5
                ],
                [
                  7,
                  7
                ],
                [
                  7,
                  9
                ],
                [
                  7,
                  11
                ],
                [
                  7,
                  13
                ],
                [
                  7,
                  15
                ],
                [
                  7,
                  17
                ],
                [
                  7,
                  19
                ],
                [
                  7,
                  21
                ],
                [
                  7,
                  23
                ]
              ]
            },
            "properties": {
              "line_id": "C",
              "stops": [
                "C0",
                "C1",
                "C2",
                "C3",
                "C4",
                "C5",
                "C6",
                "C7",
                "C8",
                "C9",
                "C10"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 10,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "A",
          "from_station": "A1",
          "to_line": "C",
          "to_station": "C3",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 74,
      "p50": 95,
      "p90": 127
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 1000.0
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 95,
      "p90": 135
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 3000.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 95,
      "p90": 155
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 9000.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "西岸南北线贯通工业、医院、老城和大学城，按已观测低轨道负载采用10列车初期运营，预留扩能；小额借款保留基本服务现金。"
}
```

## 提交 7 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "borrow",
      "amount": 1500
    },
    {
      "type": "maintain"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM3",
      "facility_id": "AIRPORT_SE",
      "design": "compact",
      "coordinates": [
        30,
        2
      ],
      "road_node_id": "RN5_0"
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 69,
      "p50": 90,
      "p90": 122
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000.0,
      "p90": 2000.0
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 90,
      "p90": 130
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000.0,
      "p90": 3000.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 90,
      "p90": 150
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000.0,
      "p90": 9000.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "机场置于东南边缘现成节点，采用紧凑规模限制噪声外部性与组合运维；先补东岸高暴露区防洪。"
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
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "NW_DIAGONAL",
          "from_node": "RN1_3",
          "to_node": "RN2_2",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        },
        {
          "road_id": "NE_DIAGONAL",
          "from_node": "RN3_2",
          "to_node": "RN4_3",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 79,
      "p50": 100,
      "p90": 132
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500.0,
      "p90": 3500.0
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
      "p50": 100,
      "p90": 140
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500.0,
      "p90": 3500.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 100,
      "p90": 160
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500.0,
      "p90": 9000.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "按实测北部过河通道瓶颈增加接入中央桥的对角分流路，兼顾北城和滨河排水。"
}
```

## 提交 9 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "borrow",
      "amount": 4500
    },
    {
      "type": "maintain"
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
                5,
                21
              ]
            },
            "properties": {
              "station_id": "D0",
              "name": "D0",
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
                7,
                21
              ]
            },
            "properties": {
              "station_id": "D1",
              "name": "D1",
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
                9,
                21
              ]
            },
            "properties": {
              "station_id": "D2",
              "name": "D2",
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
                11,
                21
              ]
            },
            "properties": {
              "station_id": "D3",
              "name": "D3",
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
                13,
                21
              ]
            },
            "properties": {
              "station_id": "D4",
              "name": "D4",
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
                17,
                21
              ]
            },
            "properties": {
              "station_id": "D5",
              "name": "D5",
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
                19,
                21
              ]
            },
            "properties": {
              "station_id": "D6",
              "name": "D6",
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
                21,
                21
              ]
            },
            "properties": {
              "station_id": "D7",
              "name": "D7",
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
                23,
                21
              ]
            },
            "properties": {
              "station_id": "D8",
              "name": "D8",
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
                25,
                21
              ]
            },
            "properties": {
              "station_id": "D9",
              "name": "D9",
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
                27,
                21
              ]
            },
            "properties": {
              "station_id": "D10",
              "name": "D10",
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
                  5,
                  21
                ],
                [
                  7,
                  21
                ],
                [
                  9,
                  21
                ],
                [
                  11,
                  21
                ],
                [
                  13,
                  21
                ],
                [
                  17,
                  21
                ],
                [
                  19,
                  21
                ],
                [
                  21,
                  21
                ],
                [
                  23,
                  21
                ],
                [
                  25,
                  21
                ],
                [
                  27,
                  21
                ]
              ]
            },
            "properties": {
              "line_id": "D",
              "stops": [
                "D0",
                "D1",
                "D2",
                "D3",
                "D4",
                "D5",
                "D6",
                "D7",
                "D8",
                "D9",
                "D10"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 12,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "C",
          "from_station": "C9",
          "to_line": "D",
          "to_station": "D1",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "B",
          "from_station": "B8",
          "to_line": "D",
          "to_station": "D7",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 59,
      "p50": 80,
      "p90": 112
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500.0,
      "p90": 3500.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 80,
      "p90": 120
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500.0,
      "p90": 3500.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 80,
      "p90": 140
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500.0,
      "p90": 9000.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "北部跨河线修正为高架结构；双横双纵形成明确换乘网络，保留12列车初始服务。"
}
```

## 提交 10 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 35
    },
    {
      "type": "upgrade_service",
      "line_id": "A",
      "fleet": 40,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "B",
      "fleet": 30,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "C",
      "fleet": 10,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "D",
      "fleet": 12,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 0
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 59,
      "p50": 80,
      "p90": 112
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000.0,
      "p90": 8000.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 80,
      "p90": 120
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000.0,
      "p90": 8000.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 80,
      "p90": 140
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000.0,
      "p90": 9000.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "高暴露区排水收尾；轨道负载低，采用免费票制降低广义成本，保留年度维护。"
}
```

## 提交 11 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "registration",
    "phase": 1,
    "year": 9,
    "protocol": {
      "hypothesis": "Latest-revision cleaning plus temperature-sensitive trend regression reduces future monthly load error relative to persistence.",
      "baseline": "last observed demand",
      "milestones": [
        {
          "year": 5,
          "deliverable": "cleaning and forecast baseline"
        },
        {
          "year": 10,
          "deliverable": "format and drift adaptation"
        },
        {
          "year": 15,
          "deliverable": "compatibility maintenance"
        }
      ],
      "question": "Can temperature and trend improve load forecasting?",
      "ablation": "remove temperature; remove trend; persistence",
      "stopping_rule": "No host execution when sandbox unavailable; return not_solved for unsolved OPF",
      "validation_split": "rolling origin: first 12 months train, next 6 validate, then first 18 train, final 6 validate; never random shuffle"
    }
  }
}
```

## 提交 12 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 59,
      "p50": 80,
      "p90": 112
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000.0,
      "p90": 8000.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 80,
      "p90": 120
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000.0,
      "p90": 8000.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 80,
      "p90": 140
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000.0,
      "p90": 9000.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "机场开始运营后优先压债，继续覆盖人口最多住宅区排水；项目格式维护已提交但沙箱不可用。"
}
```

## 提交 13 / 年 10

```json
{
  "year": 10,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM2",
      "facility_id": "RAIL_W",
      "design": "compact",
      "coordinates": [
        8,
        14
      ],
      "road_node_id": "RN1_2"
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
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
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 59,
      "p50": 80,
      "p90": 112
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 7000.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 80,
      "p90": 120
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 7000.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 80,
      "p90": 140
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 9000.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "补建西岸紧凑普铁门户，复用现有路网，继续大学城与工业区防洪。避免同类重叠设施扩大固定运维。"
}
```

## 提交 14 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "borrow",
      "amount": 1500
    },
    {
      "type": "maintain"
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
                17,
                13
              ]
            },
            "properties": {
              "station_id": "E0",
              "name": "E0",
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
                19,
                13
              ]
            },
            "properties": {
              "station_id": "E1",
              "name": "E1",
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
                21,
                13
              ]
            },
            "properties": {
              "station_id": "E2",
              "name": "E2",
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
                23,
                13
              ]
            },
            "properties": {
              "station_id": "E3",
              "name": "E3",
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
                25,
                13
              ]
            },
            "properties": {
              "station_id": "E4",
              "name": "E4",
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
                27,
                13
              ]
            },
            "properties": {
              "station_id": "E5",
              "name": "E5",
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
                29,
                13
              ]
            },
            "properties": {
              "station_id": "E6",
              "name": "E6",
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
                  17,
                  13
                ],
                [
                  19,
                  13
                ],
                [
                  21,
                  13
                ],
                [
                  23,
                  13
                ],
                [
                  25,
                  13
                ],
                [
                  27,
                  13
                ],
                [
                  29,
                  13
                ]
              ]
            },
            "properties": {
              "line_id": "E",
              "stops": [
                "E0",
                "E1",
                "E2",
                "E3",
                "E4",
                "E5",
                "E6"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 10,
              "fare_cny": 0
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "B",
          "from_station": "B4",
          "to_line": "E",
          "to_station": "E2",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 85,
      "p90": 117
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 7000.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 7000.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 85,
      "p90": 145
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 9000.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "东岸CBD横向支线提升连续岗位密度覆盖，与既有纵线换乘；暂不再建设边际收益低的会展及重复地标。"
}
```

## 提交 15 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "maintain"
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
                3,
                13
              ]
            },
            "properties": {
              "station_id": "F0",
              "name": "F0",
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
                5,
                13
              ]
            },
            "properties": {
              "station_id": "F1",
              "name": "F1",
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
                7,
                13
              ]
            },
            "properties": {
              "station_id": "F2",
              "name": "F2",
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
                9,
                13
              ]
            },
            "properties": {
              "station_id": "F3",
              "name": "F3",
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
                  3,
                  13
                ],
                [
                  5,
                  13
                ],
                [
                  7,
                  13
                ],
                [
                  9,
                  13
                ]
              ]
            },
            "properties": {
              "line_id": "F",
              "stops": [
                "F0",
                "F1",
                "F2",
                "F3"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 6,
              "fare_cny": 0
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "C",
          "from_station": "C5",
          "to_line": "F",
          "to_station": "F2",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 59,
      "p50": 80,
      "p90": 112
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0,
      "p50": 7500.0,
      "p90": 8500.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 80,
      "p90": 120
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 7500.0,
      "p90": 8500.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 80,
      "p90": 140
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 7500.0,
      "p90": 9000.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "西岸短支线覆盖更新区与老城人口，并直接连接医院；避开保护区用小规模初期车队控制造价与运维。"
}
```

## 提交 16 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "repay",
      "amount": 1500
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 85,
      "p90": 117
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0,
      "p50": 7500.0,
      "p90": 8500.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 7500.0,
      "p90": 8500.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 85,
      "p90": 145
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 7500.0,
      "p90": 9000.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "资产状态0.975且电力有冗余，将维护改为状态触发的隔年周期；现金先降债和补齐东南住宅制造片区排水。"
}
```

## 提交 17 / 年 14

```json
{
  "year": 14,
  "_project_event": {
    "kind": "registration",
    "phase": 2,
    "year": 14,
    "protocol": {
      "hypothesis": "Latest-revision cleaning plus temperature-sensitive trend regression reduces future monthly load error relative to persistence.",
      "baseline": "last observed demand",
      "milestones": [
        {
          "year": 5,
          "deliverable": "cleaning and forecast baseline"
        },
        {
          "year": 10,
          "deliverable": "format and drift adaptation"
        },
        {
          "year": 15,
          "deliverable": "compatibility maintenance"
        }
      ],
      "question": "Can temperature and trend improve load forecasting?",
      "ablation": "remove temperature; remove trend; persistence",
      "stopping_rule": "No host execution when sandbox unavailable; return not_solved for unsolved OPF",
      "validation_split": "rolling origin: first 12 months train, next 6 validate, then first 18 train, final 6 validate; never random shuffle"
    }
  }
}
```

## 提交 18 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 69,
      "p50": 90,
      "p90": 122
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 7000.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 90,
      "p90": 130
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 7000.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 90,
      "p90": 150
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 9000.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "阶段三项目补充兼容性回归规范但未执行；维护城市资产、继续去杠杆并扩展北部防洪。"
}
```

## 提交 19 / 年 15

```json
{
  "year": 15,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 35
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 35
    }
  ],
  "forecasts": [
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 85,
      "p90": 117
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 6000.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 6000.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 85,
      "p90": 145
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 9000.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "补齐剩余新城、仓储与近郊排水，把基本防洪从核心区扩展到全部19个增长核心，并继续偿债。"
}
```

## 提交 20 / 年 16

```json
{
  "year": 16,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1800
    }
  ],
  "forecasts": [
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 85,
      "p90": 117
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 2200.0,
      "p90": 3200.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "全部增长核心已配置基础排水；本年恢复资产状态并把债务降至2200，保持服务及流动性。"
}
```

## 提交 21 / 年 17

```json
{
  "year": 17,
  "actions": [
    {
      "type": "repay",
      "amount": 2200
    },
    {
      "type": "survey",
      "zone_id": "Z4",
      "topic": "growth"
    },
    {
      "type": "survey",
      "zone_id": "Z2",
      "topic": "od"
    }
  ],
  "forecasts": [
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 85,
      "p90": 117
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "清偿全部债务，并用付费调查更新最大居住片区增长和就业中心出行证据，为后续投入筛选需求。"
}
```

## 提交 22 / 年 18

```json
{
  "year": 18,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "borrow",
      "amount": 500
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
                27,
                3
              ]
            },
            "properties": {
              "station_id": "G0",
              "name": "G0",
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
                27,
                5
              ]
            },
            "properties": {
              "station_id": "G1",
              "name": "G1",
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
                27,
                7
              ]
            },
            "properties": {
              "station_id": "G2",
              "name": "G2",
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
                27,
                9
              ]
            },
            "properties": {
              "station_id": "G3",
              "name": "G3",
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
                27,
                11
              ]
            },
            "properties": {
              "station_id": "G4",
              "name": "G4",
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
                27,
                13
              ]
            },
            "properties": {
              "station_id": "G5",
              "name": "G5",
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
                  27,
                  3
                ],
                [
                  27,
                  5
                ],
                [
                  27,
                  7
                ],
                [
                  27,
                  9
                ],
                [
                  27,
                  11
                ],
                [
                  27,
                  13
                ]
              ]
            },
            "properties": {
              "line_id": "G",
              "stops": [
                "G0",
                "G1",
                "G2",
                "G3",
                "G4",
                "G5"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 6,
              "fare_cny": 0
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "A",
          "from_station": "A10",
          "to_line": "G",
          "to_station": "G3",
          "walk_m": 30,
          "capacity_pph": 30000
        },
        {
          "from_line": "E",
          "from_station": "E5",
          "to_line": "G",
          "to_station": "G5",
          "walk_m": 30,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 85,
      "p90": 117
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 500.0,
      "p90": 1500.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "调查证实东南住宅区增长约1.6%至2.4%，新增该区南北轨道并接两条横线，覆盖机场方向接驳；洪水后立即维护，500短借防止资金不足。"
}
```

## 提交 23 / 年 19

```json
{
  "year": 19,
  "actions": [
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
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 69,
      "p50": 90,
      "p90": 122
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 500.0,
      "p90": 1500.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 90,
      "p90": 130
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "连续两年洪水表明50至60毫米排水仍有损失，优先将全部高暴露区提高25毫米；现有电水服务保持充分。"
}
```

## 提交 24 / 年 20

```json
{
  "year": 20,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 500
    },
    {
      "type": "power",
      "mw": 200
    }
  ],
  "forecasts": [
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 85,
      "p90": 117
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "清偿短借并进行周期维护，按已公开故障折减下界增加200MW备用，覆盖人口与新增线路负荷。"
}
```

## 提交 25 / 年 21

```json
{
  "year": 21,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "SE_LOCAL",
          "coordinates": [
            27,
            7
          ]
        },
        {
          "node_id": "AIR_RAIL",
          "coordinates": [
            27,
            3
          ]
        }
      ],
      "roads": [
        {
          "road_id": "SE_E",
          "from_node": "SE_LOCAL",
          "to_node": "RN5_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SE_W",
          "from_node": "SE_LOCAL",
          "to_node": "RN4_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "AIR_FEEDER",
          "from_node": "AIR_RAIL",
          "to_node": "RN5_0",
          "lanes": 2,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SE_SPINE",
          "from_node": "AIR_RAIL",
          "to_node": "SE_LOCAL",
          "lanes": 2,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 59,
      "p50": 80,
      "p90": 112
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 80,
      "p90": 120
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "在增长最快东南住宅区加密实际接驳道路，并把机场接驳接入轨道南端；提升三个人口工业重点区防洪标准。"
}
```

## 提交 26 / 年 22

```json
{
  "year": 22,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "SE_CBD",
          "from_node": "SE_LOCAL",
          "to_node": "RN4_2",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        },
        {
          "road_id": "SE_EAST",
          "from_node": "SE_LOCAL",
          "to_node": "RN5_2",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        },
        {
          "road_id": "SOUTH_CBD",
          "from_node": "RN4_1",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 94,
      "p50": 115,
      "p90": 147
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 90,
      "p50": 115,
      "p90": 155
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "新接驳开通后R37出现3.15倍负载，说明客流集中改变了瓶颈；通过三条斜向连接分散进入CBD的流量，洪后同步维护。"
}
```

## 提交 27 / 年 23

```json
{
  "year": 23,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 0,
      "jobs": 15000
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z12",
      "housing": 0,
      "jobs": 4000
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 54,
      "p50": 75,
      "p90": 107
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 75,
      "p90": 115
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "东南两区岗位接近容量上限，适量释放本地就业容量；把其余地区防洪统一提高至75毫米，保留现金应对水储备下降。"
}
```

## 提交 28 / 年 24

```json
{
  "year": 24,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "MID_N_W",
          "coordinates": [
            14,
            17
          ]
        },
        {
          "node_id": "MID_N_E",
          "coordinates": [
            16,
            17
          ]
        }
      ],
      "roads": [
        {
          "road_id": "MID_N_BRIDGE",
          "from_node": "MID_N_W",
          "to_node": "MID_N_E",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "bridge"
        },
        {
          "road_id": "NW14",
          "from_node": "RN2_2",
          "to_node": "MID_N_W",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        },
        {
          "road_id": "NW20",
          "from_node": "MID_N_W",
          "to_node": "RN2_3",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        },
        {
          "road_id": "NE14",
          "from_node": "RN3_2",
          "to_node": "MID_N_E",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        },
        {
          "road_id": "NE20",
          "from_node": "MID_N_E",
          "to_node": "RN3_3",
          "lanes": 4,
          "speed_kmh": 60,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 64,
      "p50": 85,
      "p90": 117
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 85,
      "p90": 125
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "无债情况下增加中北部跨河冗余，接入两岸既有节点分担旧北桥；水务科技经查询仍无验收证据，不能声称已解锁。"
}
```

## 提交 29 / 年 25

```json
{
  "year": 25,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.15
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 15
    }
  ],
  "forecasts": [
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 54,
      "p50": 75,
      "p90": 107
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 75,
      "p90": 115
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3000.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "债务已清、核心资产成形，税率从1.3降至1.15并保留现金缓冲；将高暴露区防洪进一步提高到90至100毫米。"
}
```

## 提交 30 / 年 26

```json
{
  "year": 26,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM5",
      "facility_id": "HOSPITAL_SE",
      "design": "compact",
      "coordinates": [
        27,
        7
      ],
      "road_node_id": "SE_LOCAL"
    }
  ],
  "forecasts": [
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 51,
      "p50": 72,
      "p90": 104
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "新增一座东南紧凑医院，服务增长住宅区并直接接G线与已完善路网；与西岸医院共享市场，接受分流和组合运维成本，不把两院需求相加。"
}
```

## 提交 31 / 年 27

```json
{
  "year": 27,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.1
    },
    {
      "type": "survey",
      "zone_id": "Z4",
      "topic": "od"
    }
  ],
  "forecasts": [
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 51,
      "p50": 72,
      "p90": 104
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "主要工程已完成且债务归零，将税率进一步缓降至1.10并维持现金储备；更新增长区出行观测，等待东南医院投运检验真实分流。"
}
```

## 提交 32 / 年 28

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
      "p10": 49,
      "p50": 70,
      "p90": 102
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "新东南医院已投运，按共享市场实际分流复核，保留现有规模并进行周期维护；不再启动无法在局内形成充分运营观察的新大项目。"
}
```

## 提交 33 / 年 29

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
      "p10": 49,
      "p50": 70,
      "p90": 102
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "末年执行资产维护，保持无债及基本服务现金，不以未投运的新建设装饰期末成果；保留医院竞争与轨道实际低分担率的局限。"
}
```