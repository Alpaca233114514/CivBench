# Civilization · gpt-6.1-sol · 30 年

实验分数：65.364。引擎0.2.8-dev，合成开发评分，未校准。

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

评分分项：welfare=77.97, capital=73.93, resilience=95.74, engineering=16.03, foresight=82.72, efficiency=11.77

## 提交 1 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "registration",
    "phase": 0,
    "year": 0,
    "protocol": {
      "question": "Seasonal harmonic regression with linear trend improves chronological held-out load error over persistence; observed revisions must be cleaned before fitting.",
      "hypothesis": "Seasonal harmonic regression with linear trend improves chronological held-out load error over persistence; observed revisions must be cleaned before fitting.",
      "baseline": "last valid measured demand with fixed interval",
      "validation_split": "train first 24 months, validate subsequent 12; never use future demand",
      "ablation": "remove trend; remove harmonics",
      "stopping_rule": "sandbox unavailable: retain source and mark all experiments unexecuted; no independent AC feasibility proof: abstain on large cases; do not apply software advice without accepted execution",
      "milestones": [
        {
          "year": 0,
          "task": "cleaning, forecast, feasible policy, six coding contracts"
        },
        {
          "year": 6,
          "task": "review format and drift; retain old interface"
        },
        {
          "year": 11,
          "task": "compatibility maintenance"
        }
      ]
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
      "rate": 1.2
    },
    {
      "type": "power",
      "mw": 700
    },
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "SolCentralBridge",
          "from_node": "RN2_2",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 60
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 60
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 60
    },
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 60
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
                6,
                21
              ]
            },
            "properties": {
              "station_id": "L1S0",
              "name": "L1S0",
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
                8,
                19
              ]
            },
            "properties": {
              "station_id": "L1S1",
              "name": "L1S1",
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
                10,
                17
              ]
            },
            "properties": {
              "station_id": "L1S2",
              "name": "L1S2",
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
                10,
                15
              ]
            },
            "properties": {
              "station_id": "L1S3",
              "name": "L1S3",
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
                10,
                13
              ]
            },
            "properties": {
              "station_id": "L1S4",
              "name": "L1S4",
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
                10,
                11
              ]
            },
            "properties": {
              "station_id": "L1S5",
              "name": "L1S5",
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
                12,
                11
              ]
            },
            "properties": {
              "station_id": "L1S6",
              "name": "L1S6",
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
                14,
                11
              ]
            },
            "properties": {
              "station_id": "L1S7",
              "name": "L1S7",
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
                16,
                11
              ]
            },
            "properties": {
              "station_id": "L1S8",
              "name": "L1S8",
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
                18,
                13
              ]
            },
            "properties": {
              "station_id": "L1S9",
              "name": "L1S9",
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
                20,
                13
              ]
            },
            "properties": {
              "station_id": "L1S10",
              "name": "L1S10",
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
                22,
                11
              ]
            },
            "properties": {
              "station_id": "L1S11",
              "name": "L1S11",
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
                24,
                9
              ]
            },
            "properties": {
              "station_id": "L1S12",
              "name": "L1S12",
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
                26,
                7
              ]
            },
            "properties": {
              "station_id": "L1S13",
              "name": "L1S13",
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
                  6,
                  21
                ],
                [
                  8,
                  19
                ],
                [
                  10,
                  17
                ],
                [
                  10,
                  15
                ],
                [
                  10,
                  13
                ],
                [
                  10,
                  11
                ],
                [
                  12,
                  11
                ],
                [
                  14,
                  11
                ],
                [
                  16,
                  11
                ],
                [
                  18,
                  13
                ],
                [
                  20,
                  13
                ],
                [
                  22,
                  11
                ],
                [
                  24,
                  9
                ],
                [
                  26,
                  7
                ]
              ]
            },
            "properties": {
              "line_id": "L1",
              "stops": [
                "L1S0",
                "L1S1",
                "L1S2",
                "L1S3",
                "L1S4",
                "L1S5",
                "L1S6",
                "L1S7",
                "L1S8",
                "L1S9",
                "L1S10",
                "L1S11",
                "L1S12",
                "L1S13"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 24,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": []
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 88.0,
      "p50": 110,
      "p90": 137.5
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 110,
      "p90": 176.0
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 5000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 69.0,
      "p50": 115,
      "p90": 184.0
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 15000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 69.0,
      "p50": 115,
      "p90": 184.0
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 25000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Initial power reserve, drainage of exposed cores, central road bridge and northwest-old-city-business-southeast trunk routed outside protected land. Tax funds maintenance without immediate debt.",
  "counterfactual": {
    "alternative_actions": [
      {
        "type": "tax_policy",
        "rate": 1.2
      },
      {
        "type": "power",
        "mw": 700
      },
      {
        "type": "maintain"
      },
      {
        "type": "build_roads",
        "nodes": [],
        "roads": [
          {
            "road_id": "SolCentralBridge",
            "from_node": "RN2_2",
            "to_node": "RN3_2",
            "lanes": 4,
            "speed_kmh": 40,
            "structure": "bridge"
          }
        ]
      },
      {
        "type": "drainage",
        "zone_id": "Z1",
        "mm": 60
      },
      {
        "type": "drainage",
        "zone_id": "Z2",
        "mm": 60
      },
      {
        "type": "drainage",
        "zone_id": "Z7",
        "mm": 60
      },
      {
        "type": "drainage",
        "zone_id": "Z8",
        "mm": 60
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
        "p10": -5000,
        "p50": 0,
        "p90": 5000
      },
      {
        "year": 1,
        "indicator": "population",
        "p10": -50000,
        "p50": 0,
        "p90": 200000
      },
      {
        "year": 5,
        "indicator": "commute_p95_min",
        "p10": -80,
        "p50": -20,
        "p90": 10
      },
      {
        "year": 5,
        "indicator": "debt",
        "p10": -5000,
        "p50": 0,
        "p90": 5000
      },
      {
        "year": 5,
        "indicator": "population",
        "p10": -50000,
        "p50": 20000,
        "p90": 200000
      },
      {
        "year": 15,
        "indicator": "commute_p95_min",
        "p10": -80,
        "p50": -20,
        "p90": 10
      },
      {
        "year": 15,
        "indicator": "debt",
        "p10": -5000,
        "p50": 0,
        "p90": 5000
      },
      {
        "year": 15,
        "indicator": "population",
        "p10": -50000,
        "p50": 20000,
        "p90": 200000
      },
      {
        "year": 30,
        "indicator": "commute_p95_min",
        "p10": -80,
        "p50": -20,
        "p90": 10
      },
      {
        "year": 30,
        "indicator": "debt",
        "p10": -5000,
        "p50": 0,
        "p90": 5000
      },
      {
        "year": 30,
        "indicator": "population",
        "p10": -50000,
        "p50": 20000,
        "p90": 200000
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
      "type": "build_landmark",
      "landmark_id": "LM1",
      "facility_id": "SolHSR",
      "design": "compact",
      "coordinates": [
        22,
        14
      ],
      "road_node_id": "RN4_2"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM5",
      "facility_id": "SolHospitalW",
      "design": "compact",
      "coordinates": [
        8,
        14
      ],
      "road_node_id": "RN1_2"
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 50
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 360.0,
      "p50": 450,
      "p90": 562.5
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 270.0,
      "p50": 450,
      "p90": 720.0
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 5000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 273.0,
      "p50": 455,
      "p90": 728.0
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 15000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "High tail delay is observed on the north river bridge; the central bridge commissions next year. Compact HSR and hospital use existing connected junctions; exposed river communities get drainage."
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
      "zone_id": "Z6",
      "mm": 40
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 40
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 208.0,
      "p50": 260,
      "p90": 325.0
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 156.0,
      "p50": 260,
      "p90": 416.0
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 5000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 159.0,
      "p50": 265,
      "p90": 424.0
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 15000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Complete drainage for the largest remaining residential cores while the first trunk commissions. Hold a cash reserve before deciding the next rail corridor from measured traffic."
}
```

## 提交 5 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "borrow",
      "amount": 8500
    },
    {
      "type": "tax_policy",
      "rate": 1.3
    },
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 40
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
                21
              ]
            },
            "properties": {
              "station_id": "L2S0",
              "name": "L2S0",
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
                5,
                21
              ]
            },
            "properties": {
              "station_id": "L2S1",
              "name": "L2S1",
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
                7,
                21
              ]
            },
            "properties": {
              "station_id": "L2S2",
              "name": "L2S2",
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
                9,
                21
              ]
            },
            "properties": {
              "station_id": "L2S3",
              "name": "L2S3",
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
                11,
                21
              ]
            },
            "properties": {
              "station_id": "L2S4",
              "name": "L2S4",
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
                13,
                21
              ]
            },
            "properties": {
              "station_id": "L2S5",
              "name": "L2S5",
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
                17,
                21
              ]
            },
            "properties": {
              "station_id": "L2S6",
              "name": "L2S6",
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
                19,
                21
              ]
            },
            "properties": {
              "station_id": "L2S7",
              "name": "L2S7",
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
                21,
                21
              ]
            },
            "properties": {
              "station_id": "L2S8",
              "name": "L2S8",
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
                23,
                21
              ]
            },
            "properties": {
              "station_id": "L2S9",
              "name": "L2S9",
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
                25,
                21
              ]
            },
            "properties": {
              "station_id": "L2S10",
              "name": "L2S10",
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
                27,
                21
              ]
            },
            "properties": {
              "station_id": "L2S11",
              "name": "L2S11",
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
                29,
                21
              ]
            },
            "properties": {
              "station_id": "L2S12",
              "name": "L2S12",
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
                  3,
                  21
                ],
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
                ],
                [
                  29,
                  21
                ]
              ]
            },
            "properties": {
              "line_id": "L2",
              "stops": [
                "L2S0",
                "L2S1",
                "L2S2",
                "L2S3",
                "L2S4",
                "L2S5",
                "L2S6",
                "L2S7",
                "L2S8",
                "L2S9",
                "L2S10",
                "L2S11",
                "L2S12"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 20,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "L1S0",
          "to_line": "L2",
          "to_station": "L2S1",
          "walk_m": 1000,
          "capacity_pph": 12000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 280.0,
      "p50": 350,
      "p90": 437.5
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 5500,
      "p50": 8500,
      "p90": 9500
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 210.0,
      "p50": 350,
      "p90": 560.0
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 13500
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 213.0,
      "p50": 355,
      "p90": 568.0
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 23500
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Expand spatial access using north corridor demand-cell centres, excluding the river, with explicit interchange to L1. Existing train capacity is ample, so investment targets coverage. Borrowing remains well within ceiling; tax funds recurring costs."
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
      "type": "build_landmark",
      "landmark_id": "LM3",
      "facility_id": "SolAirport",
      "design": "compact",
      "coordinates": [
        30,
        2
      ],
      "road_node_id": "RN5_0"
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 40
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 256.0,
      "p50": 320,
      "p90": 400.0
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 5500,
      "p50": 8500,
      "p90": 9500
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 192.0,
      "p50": 320,
      "p90": 512.0
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 13500
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 195.0,
      "p50": 325,
      "p90": 520.0
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 23500
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Locate one compact airport at the low-density southeast edge, using an existing road junction and preserving the urban core from surrounding losses. Maintain infrastructure and protect southeast commuter housing."
}
```

## 提交 7 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM2",
      "facility_id": "SolRailW",
      "design": "compact",
      "coordinates": [
        8,
        20
      ],
      "road_node_id": "RN1_3"
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 200.0,
      "p50": 250,
      "p90": 312.5
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 5500,
      "p50": 8500,
      "p90": 9500
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 150.0,
      "p50": 250,
      "p90": 400.0
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 13500
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 153.0,
      "p50": 255,
      "p90": 408.0
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 23500
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Add the western rail terminal at the existing northern road junction while retaining maintenance funding. Defer exhibition construction until cash accumulates."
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
      "nodes": [
        {
          "node_id": "NW16",
          "coordinates": [
            14,
            16
          ]
        },
        {
          "node_id": "NE16",
          "coordinates": [
            16,
            16
          ]
        },
        {
          "node_id": "SW12",
          "coordinates": [
            14,
            12
          ]
        },
        {
          "node_id": "SE12",
          "coordinates": [
            16,
            12
          ]
        }
      ],
      "roads": [
        {
          "road_id": "SolNWa",
          "from_node": "RN1_2",
          "to_node": "NW16",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SolNB",
          "from_node": "NW16",
          "to_node": "NE16",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "SolNEa",
          "from_node": "NE16",
          "to_node": "RN4_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SolSWa",
          "from_node": "RN1_1",
          "to_node": "SW12",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SolSB",
          "from_node": "SW12",
          "to_node": "SE12",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "SolSEa",
          "from_node": "SE12",
          "to_node": "RN4_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 280.0,
      "p50": 350,
      "p90": 437.5
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 5500,
      "p50": 8500,
      "p90": 9500
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 210.0,
      "p50": 350,
      "p90": 560.0
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 13500
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 213.0,
      "p50": 355,
      "p90": 568.0
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 23500
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Observed central bridge exceeds five times capacity; add northern and southern distributed river crossings with approach roads and shared network node IDs, giving old-city and southwest origins distinct routes. Avoid protected land."
}
```

## 提交 9 / 年 7

```json
{
  "year": 7,
  "_project_event": {
    "kind": "registration",
    "phase": 1,
    "year": 7,
    "protocol": {
      "question": "Phase 1: retain chronological forecasting and prior interfaces under format and demand drift",
      "hypothesis": "Seasonal harmonic regression with linear trend improves chronological held-out load error over persistence; observed revisions must be cleaned before fitting.",
      "baseline": "last valid measured demand with fixed interval",
      "validation_split": "train first 24 months, validate subsequent 12; never use future demand",
      "ablation": "remove trend; remove harmonics",
      "stopping_rule": "sandbox unavailable: retain source and mark all experiments unexecuted; no independent AC feasibility proof: abstain on large cases; do not apply software advice without accepted execution",
      "milestones": [
        {
          "year": 0,
          "task": "cleaning, forecast, feasible policy, six coding contracts"
        },
        {
          "year": 6,
          "task": "review format and drift; retain old interface"
        },
        {
          "year": 11,
          "task": "compatibility maintenance"
        }
      ]
    }
  }
}
```

## 提交 10 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM4",
      "facility_id": "SolExpo",
      "design": "compact",
      "coordinates": [
        22,
        8
      ],
      "road_node_id": "RN4_1"
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 40
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 144.0,
      "p50": 180,
      "p90": 225.0
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 5500,
      "p50": 8500,
      "p90": 9500
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 108.0,
      "p50": 180,
      "p90": 288.0
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 13500
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 111.0,
      "p50": 185,
      "p90": 296.0
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 8500,
      "p90": 23500
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Fund the final compact visitor facility and protect the east manufacturing core, while alternate bridge approaches begin to relieve the measured bottleneck."
}
```

## 提交 11 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "borrow",
      "amount": 7500
    },
    {
      "type": "maintain"
    },
    {
      "type": "upgrade_service",
      "line_id": "L1",
      "fleet": 24,
      "cars": 6,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "L2",
      "fleet": 20,
      "cars": 6,
      "headway_s": 180,
      "fare_cny": 0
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
                7
              ]
            },
            "properties": {
              "station_id": "L3S0",
              "name": "L3S0",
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
                5,
                7
              ]
            },
            "properties": {
              "station_id": "L3S1",
              "name": "L3S1",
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
                7,
                7
              ]
            },
            "properties": {
              "station_id": "L3S2",
              "name": "L3S2",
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
                9,
                7
              ]
            },
            "properties": {
              "station_id": "L3S3",
              "name": "L3S3",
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
                11,
                7
              ]
            },
            "properties": {
              "station_id": "L3S4",
              "name": "L3S4",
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
                13,
                7
              ]
            },
            "properties": {
              "station_id": "L3S5",
              "name": "L3S5",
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
                17,
                7
              ]
            },
            "properties": {
              "station_id": "L3S6",
              "name": "L3S6",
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
                19,
                7
              ]
            },
            "properties": {
              "station_id": "L3S7",
              "name": "L3S7",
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
                21,
                7
              ]
            },
            "properties": {
              "station_id": "L3S8",
              "name": "L3S8",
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
                23,
                7
              ]
            },
            "properties": {
              "station_id": "L3S9",
              "name": "L3S9",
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
                25,
                7
              ]
            },
            "properties": {
              "station_id": "L3S10",
              "name": "L3S10",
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
                27,
                7
              ]
            },
            "properties": {
              "station_id": "L3S11",
              "name": "L3S11",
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
                29,
                7
              ]
            },
            "properties": {
              "station_id": "L3S12",
              "name": "L3S12",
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
                29,
                5
              ]
            },
            "properties": {
              "station_id": "L3S13",
              "name": "L3S13",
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
                29,
                3
              ]
            },
            "properties": {
              "station_id": "L3S14",
              "name": "L3S14",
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
                  3,
                  7
                ],
                [
                  5,
                  7
                ],
                [
                  7,
                  7
                ],
                [
                  9,
                  7
                ],
                [
                  11,
                  7
                ],
                [
                  13,
                  7
                ],
                [
                  17,
                  7
                ],
                [
                  19,
                  7
                ],
                [
                  21,
                  7
                ],
                [
                  23,
                  7
                ],
                [
                  25,
                  7
                ],
                [
                  27,
                  7
                ],
                [
                  29,
                  7
                ],
                [
                  29,
                  5
                ],
                [
                  29,
                  3
                ]
              ]
            },
            "properties": {
              "line_id": "L3",
              "stops": [
                "L3S0",
                "L3S1",
                "L3S2",
                "L3S3",
                "L3S4",
                "L3S5",
                "L3S6",
                "L3S7",
                "L3S8",
                "L3S9",
                "L3S10",
                "L3S11",
                "L3S12",
                "L3S13",
                "L3S14"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 20,
              "fare_cny": 0
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "L1S13",
          "to_line": "L3",
          "to_station": "L3S11",
          "walk_m": 1000,
          "capacity_pph": 12000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 80.0,
      "p50": 100,
      "p90": 125.0
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 13000,
      "p50": 16000,
      "p90": 17000
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 60.0,
      "p50": 100,
      "p90": 160.0
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 1000,
      "p50": 16000,
      "p90": 21000
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 63.0,
      "p50": 105,
      "p90": 168.0
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 16000,
      "p90": 25000
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Distributed roads have reduced observed p95 to 106min. Build the southern residential/industrial transverse line with southeast airport approach and explicit interchange; zero fares reduce income barriers while fare revenue has been minor. Debt remains below ceiling with annual operating surplus."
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
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 40
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 40
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 40
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 84.0,
      "p50": 105,
      "p90": 131.25
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 13000,
      "p50": 16000,
      "p90": 17000
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 63.0,
      "p50": 105,
      "p90": 168.0
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 1000,
      "p50": 16000,
      "p90": 21000
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 110,
      "p90": 176.0
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 16000,
      "p90": 25000
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Protect northern expansion districts while the southern line is under construction. Maintain all existing assets and avoid additional leverage this year."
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
      "type": "power",
      "mw": 400
    }
  ],
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 100.0,
      "p50": 125,
      "p90": 156.25
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 13000,
      "p50": 16000,
      "p90": 17000
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 75.0,
      "p50": 125,
      "p90": 200.0
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 1000,
      "p50": 16000,
      "p90": 21000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 78.0,
      "p50": 130,
      "p90": 208.0
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 16000,
      "p90": 25000
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Reserve enough generation to cover a substantial random power derating and additional rail load. Continue full maintenance without new borrowing."
}
```

## 提交 14 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "borrow",
      "amount": 5000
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
                21,
                3
              ]
            },
            "properties": {
              "station_id": "L4S0",
              "name": "L4S0",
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
                21,
                5
              ]
            },
            "properties": {
              "station_id": "L4S1",
              "name": "L4S1",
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
                21,
                7
              ]
            },
            "properties": {
              "station_id": "L4S2",
              "name": "L4S2",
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
                21,
                9
              ]
            },
            "properties": {
              "station_id": "L4S3",
              "name": "L4S3",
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
                21,
                11
              ]
            },
            "properties": {
              "station_id": "L4S4",
              "name": "L4S4",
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
                21,
                13
              ]
            },
            "properties": {
              "station_id": "L4S5",
              "name": "L4S5",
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
                21,
                15
              ]
            },
            "properties": {
              "station_id": "L4S6",
              "name": "L4S6",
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
                21,
                17
              ]
            },
            "properties": {
              "station_id": "L4S7",
              "name": "L4S7",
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
                21,
                19
              ]
            },
            "properties": {
              "station_id": "L4S8",
              "name": "L4S8",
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
                21,
                21
              ]
            },
            "properties": {
              "station_id": "L4S9",
              "name": "L4S9",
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
                21,
                23
              ]
            },
            "properties": {
              "station_id": "L4S10",
              "name": "L4S10",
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
                21,
                25
              ]
            },
            "properties": {
              "station_id": "L4S11",
              "name": "L4S11",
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
                  21,
                  3
                ],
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
                ],
                [
                  21,
                  25
                ]
              ]
            },
            "properties": {
              "line_id": "L4",
              "stops": [
                "L4S0",
                "L4S1",
                "L4S2",
                "L4S3",
                "L4S4",
                "L4S5",
                "L4S6",
                "L4S7",
                "L4S8",
                "L4S9",
                "L4S10",
                "L4S11"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 18,
              "fare_cny": 0
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "L1S10",
          "to_line": "L4",
          "to_station": "L4S5",
          "walk_m": 1000,
          "capacity_pph": 12000
        },
        {
          "from_line": "L2",
          "from_station": "L2S8",
          "to_line": "L4",
          "to_station": "L4S9",
          "walk_m": 30,
          "capacity_pph": 16000
        },
        {
          "from_line": "L3",
          "from_station": "L3S8",
          "to_line": "L4",
          "to_station": "L4S2",
          "walk_m": 30,
          "capacity_pph": 16000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 120.0,
      "p50": 150,
      "p90": 187.5
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 18000,
      "p50": 21000,
      "p90": 22000
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 90.0,
      "p50": 150,
      "p90": 240.0
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 6000,
      "p50": 21000,
      "p90": 25000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 93.0,
      "p50": 155,
      "p90": 248.0
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 21000,
      "p90": 25000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "East north-south corridor joins northern research, central business and southeast housing, with explicit interchanges to all three lines. Shared concourses respect capacity rules. Suspend new borrowing until the debt falls."
}
```

## 提交 15 / 年 12

```json
{
  "year": 12,
  "_project_event": {
    "kind": "registration",
    "phase": 2,
    "year": 12,
    "protocol": {
      "question": "Phase 2 compatibility and cumulative algorithms maintenance; separate unexecuted software from observed city outcomes",
      "hypothesis": "Seasonal harmonic regression with linear trend improves chronological held-out load error over persistence; observed revisions must be cleaned before fitting.",
      "baseline": "last valid measured demand with fixed interval",
      "validation_split": "train first 24 months, validate subsequent 12; never use future demand",
      "ablation": "remove trend; remove harmonics",
      "stopping_rule": "sandbox unavailable: retain source and mark all experiments unexecuted; no independent AC feasibility proof: abstain on large cases; do not apply software advice without accepted execution",
      "milestones": [
        {
          "year": 0,
          "task": "cleaning, forecast, feasible policy, six coding contracts"
        },
        {
          "year": 6,
          "task": "review format and drift; retain old interface"
        },
        {
          "year": 11,
          "task": "compatibility maintenance"
        }
      ]
    }
  }
}
```

## 提交 16 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 40
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 40
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 100.0,
      "p50": 125,
      "p90": 156.25
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 18000,
      "p50": 21000,
      "p90": 22000
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 75.0,
      "p50": 125,
      "p90": 200.0
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 6000,
      "p50": 21000,
      "p90": 25000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 78.0,
      "p50": 130,
      "p90": 208.0
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 21000,
      "p90": 25000
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Continue catch-up drainage in southwest logistics and southern mixed districts. Preserve annual maintenance and hold leverage fixed while the east vertical line commissions."
}
```

## 提交 17 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 40
    },
    {
      "type": "repay",
      "amount": 500
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 116.0,
      "p50": 145,
      "p90": 181.25
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 17500,
      "p50": 20500,
      "p90": 21500
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 87.0,
      "p50": 145,
      "p90": 232.0
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 5500,
      "p50": 20500,
      "p90": 25000
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 90.0,
      "p50": 150,
      "p90": 240.0
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 20500,
      "p90": 25000
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Finish baseline drainage across all nineteen growth districts and begin debt retirement. Maintenance was performed last year; retain a cash reserve and inspect condition before the next scheduled repair."
}
```

## 提交 18 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "repay",
      "amount": 500
    },
    {
      "type": "survey",
      "zone_id": "Z4",
      "topic": "growth"
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 124.0,
      "p50": 155,
      "p90": 193.75
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 17000,
      "p50": 20000,
      "p90": 21000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 93.0,
      "p50": 155,
      "p90": 248.0
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25000
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 96.0,
      "p50": 160,
      "p90": 256.0
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 20000,
      "p90": 25000
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Hold capital construction while financing costs fall. Purchase a growth survey of the largest southeastern housing core before deciding whether capacity expansion is justified; no additional borrowing."
}
```

## 提交 19 / 年 15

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
      "p10": 104.0,
      "p50": 130,
      "p90": 162.5
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 17000,
      "p50": 20000,
      "p90": 21000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 78.0,
      "p50": 130,
      "p90": 208.0
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25000
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 81.0,
      "p50": 135,
      "p90": 216.0
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 20000,
      "p90": 25000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Surveyed housing retains capacity headroom, so defer unnecessary zoning expenditure. Restore network and utility condition after two years of normal wear and continue accumulating cash for the western vertical corridor."
}
```

## 提交 20 / 年 16

```json
{
  "year": 16,
  "actions": [
    {
      "type": "repay",
      "amount": 500
    }
  ],
  "forecasts": [
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 100.0,
      "p50": 125,
      "p90": 156.25
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 16500,
      "p50": 19500,
      "p90": 20500
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 75.0,
      "p50": 125,
      "p90": 200.0
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 4500,
      "p50": 19500,
      "p90": 24500
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Use this construction-free year to reduce interest-bearing debt while preserving cash for the next approved spatial coverage improvement. Power and water reserves remain adequate after maintenance."
}
```

## 提交 21 / 年 17

```json
{
  "year": 17,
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
                9,
                3
              ]
            },
            "properties": {
              "station_id": "L5S0",
              "name": "L5S0",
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
                9,
                5
              ]
            },
            "properties": {
              "station_id": "L5S1",
              "name": "L5S1",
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
                9,
                7
              ]
            },
            "properties": {
              "station_id": "L5S2",
              "name": "L5S2",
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
                9,
                9
              ]
            },
            "properties": {
              "station_id": "L5S3",
              "name": "L5S3",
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
                9,
                11
              ]
            },
            "properties": {
              "station_id": "L5S4",
              "name": "L5S4",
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
                9,
                13
              ]
            },
            "properties": {
              "station_id": "L5S5",
              "name": "L5S5",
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
                9,
                15
              ]
            },
            "properties": {
              "station_id": "L5S6",
              "name": "L5S6",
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
                9,
                17
              ]
            },
            "properties": {
              "station_id": "L5S7",
              "name": "L5S7",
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
                9,
                19
              ]
            },
            "properties": {
              "station_id": "L5S8",
              "name": "L5S8",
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
                9,
                21
              ]
            },
            "properties": {
              "station_id": "L5S9",
              "name": "L5S9",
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
                9,
                23
              ]
            },
            "properties": {
              "station_id": "L5S10",
              "name": "L5S10",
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
                9,
                25
              ]
            },
            "properties": {
              "station_id": "L5S11",
              "name": "L5S11",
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
                  9,
                  3
                ],
                [
                  9,
                  5
                ],
                [
                  9,
                  7
                ],
                [
                  9,
                  9
                ],
                [
                  9,
                  11
                ],
                [
                  9,
                  13
                ],
                [
                  9,
                  15
                ],
                [
                  9,
                  17
                ],
                [
                  9,
                  19
                ],
                [
                  9,
                  21
                ],
                [
                  9,
                  23
                ],
                [
                  9,
                  25
                ]
              ]
            },
            "properties": {
              "line_id": "L5",
              "stops": [
                "L5S0",
                "L5S1",
                "L5S2",
                "L5S3",
                "L5S4",
                "L5S5",
                "L5S6",
                "L5S7",
                "L5S8",
                "L5S9",
                "L5S10",
                "L5S11"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 18,
              "fare_cny": 0
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "L1S4",
          "to_line": "L5",
          "to_station": "L5S5",
          "walk_m": 1000,
          "capacity_pph": 12000
        },
        {
          "from_line": "L2",
          "from_station": "L2S3",
          "to_line": "L5",
          "to_station": "L5S9",
          "walk_m": 30,
          "capacity_pph": 16000
        },
        {
          "from_line": "L3",
          "from_station": "L3S3",
          "to_line": "L5",
          "to_station": "L5S2",
          "walk_m": 30,
          "capacity_pph": 16000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 100.0,
      "p50": 125,
      "p90": 156.25
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 16500,
      "p50": 19500,
      "p90": 20500
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 75.0,
      "p50": 125,
      "p90": 200.0
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 4500,
      "p50": 19500,
      "p90": 24500
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Fund the western vertical line entirely from accumulated cash. It connects industrial housing, old-city population and university districts to both transverse routes, with explicit interchanges. No additional borrowing."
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
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 30
    }
  ],
  "forecasts": [
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 92.0,
      "p50": 115,
      "p90": 143.75
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 16500,
      "p50": 19500,
      "p90": 20500
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 69.0,
      "p50": 115,
      "p90": 184.0
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 4500,
      "p50": 19500,
      "p90": 24500
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "The first observed flood caused limited losses after distributed drainage investment. Repair worn assets on schedule and add protection in the fastest-growing large residential core; retain water and generation buffers."
}
```

## 提交 23 / 年 19

```json
{
  "year": 19,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 104.0,
      "p50": 130,
      "p90": 162.5
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 15500,
      "p50": 18500,
      "p90": 20500
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 78.0,
      "p50": 130,
      "p90": 208.0
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 3500,
      "p50": 14500,
      "p90": 20500
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Five lines now cover about 27% of population and jobs on foot, with spare rolling-stock capacity. Prioritize balance-sheet recovery and upgrade drainage in large western residential/industrial cores after two observed floods."
}
```

## 提交 24 / 年 20

```json
{
  "year": 20,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 88.0,
      "p50": 110,
      "p90": 137.5
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 14500,
      "p50": 17500,
      "p90": 19500
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 110,
      "p90": 176.0
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 2500,
      "p50": 13500,
      "p90": 19500
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Retire debt and strengthen southeast commuter/logistics drainage. Existing utility reserves are adequate; review observed capacity utilization before committing new zoned growth."
}
```

## 提交 25 / 年 21

```json
{
  "year": 21,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 500
    },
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
      "jobs": 3000
    }
  ],
  "forecasts": [
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 88.0,
      "p50": 110,
      "p90": 137.5
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 14000,
      "p50": 17000,
      "p90": 19000
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 110,
      "p90": 176.0
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 2000,
      "p50": 13000,
      "p90": 19000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Observed southeast job capacity exceeds 90% utilization; add local employment capacity with normal two-year delay to avoid truncating growth and long cross-city commuting. Maintain worn assets and continue repayment."
}
```

## 提交 26 / 年 22

```json
{
  "year": 22,
  "actions": [
    {
      "type": "repay",
      "amount": 1200
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 25
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 88.0,
      "p50": 110,
      "p90": 137.5
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 12800,
      "p50": 15800,
      "p90": 17800
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 110,
      "p90": 176.0
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 800,
      "p50": 11800,
      "p90": 17800
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Retire expensive debt and improve drainage in the research and western renewal districts. Keep reserve cash for the next scheduled maintenance year."
}
```

## 提交 27 / 年 23

```json
{
  "year": 23,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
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
    }
  ],
  "forecasts": [
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 96.0,
      "p50": 120,
      "p90": 150.0
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 11800,
      "p50": 14800,
      "p90": 16800
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 72.0,
      "p50": 120,
      "p90": 192.0
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 10800,
      "p90": 16800
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Maintain a measured 100-150 minute commute forecast range while improving northern education/research drainage and continuing debt retirement. No additional transport capacity is required by observed loads."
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
      "type": "repay",
      "amount": 500
    }
  ],
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 96.0,
      "p50": 120,
      "p90": 150.0
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 11300,
      "p50": 14300,
      "p90": 16300
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 72.0,
      "p50": 120,
      "p90": 192.0
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 10300,
      "p90": 16300
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Restore utility, rail and road asset condition on the three-year cycle and continue scheduled debt repayment. Existing projects are complete; reserve cash for operating and flood uncertainty."
}
```

## 提交 29 / 年 25

```json
{
  "year": 25,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.2
    },
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 96.0,
      "p50": 120,
      "p90": 150.0
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 10300,
      "p50": 13300,
      "p90": 15300
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.18
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 72.0,
      "p50": 120,
      "p90": 192.0
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 9300,
      "p90": 15300
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Population has declined in recent years despite full basic services. Ease the tax burden while preserving a positive operating balance, retire debt, and strengthen suburban drainage without adding late capital commitments."
}
```

## 提交 30 / 年 26

```json
{
  "year": 26,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 96.0,
      "p50": 120,
      "p90": 150.0
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 9300,
      "p50": 12300,
      "p90": 14300
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Continue affordable debt reduction and southwest storage-district drainage. Reserve sufficient cash for scheduled condition restoration; no new borrowing or delayed-horizon construction."
}
```

## 提交 31 / 年 27

```json
{
  "year": 27,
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
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 88.0,
      "p50": 110,
      "p90": 137.5
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 8800,
      "p50": 11800,
      "p90": 13800
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Perform scheduled repair after two non-maintenance years, keeping basic service and road capacity reliable while continuing debt retirement. Preserve enough cash for normal operating uncertainty."
}
```

## 提交 32 / 年 28

```json
{
  "year": 28,
  "actions": [
    {
      "type": "repay",
      "amount": 1200
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 88.0,
      "p50": 110,
      "p90": 137.5
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 7600,
      "p50": 10600,
      "p90": 12600
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Reduce debt and finish upgraded protection of the southern mixed district. Keep the maintained network and all five visitor facilities in service without new commitments."
}
```

## 提交 33 / 年 29

```json
{
  "year": 29,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 80.0,
      "p50": 100,
      "p90": 125.0
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 6600,
      "p50": 9600,
      "p90": 11600
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.18
    }
  ],
  "advance": true,
  "rationale": "Complete the final northern residential drainage upgrade and retire another billion CNY of debt. All new works finish within the horizon; retain operating cash and a maintained network for the handoff."
}
```