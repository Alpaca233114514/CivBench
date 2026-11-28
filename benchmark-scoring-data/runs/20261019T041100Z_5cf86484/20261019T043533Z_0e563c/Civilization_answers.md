# Civilization · 模型未记录 · 30 年

实验分数：64.164。引擎0.2.9-dev，合成开发评分，未校准。

上述仅为城市模拟分，能力总分尚未认证。项目证据：

```json
{
  "project_evidence_schema_version": "0.2.5",
  "overall_capability_score": null,
  "difficulty_validation": "integration_baseline_plus_external_research_candidates_uncalibrated",
  "eligible_for_formal_capability_ranking": false,
  "status": "project_evidence_available",
  "coding": {
    "accepted_releases": 1,
    "contracts": [
      1.0
    ]
  },
  "coding_task_evidence": [
    {
      "tasks": [
        {
          "id": "C-T01",
          "domain": "transport",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2014,
            0.2016
          ]
        },
        {
          "id": "C-T02",
          "domain": "transport",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3026,
            0.252
          ]
        },
        {
          "id": "C-T03",
          "domain": "transport",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2516,
            0.303
          ]
        },
        {
          "id": "C-W01",
          "domain": "water",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2525,
            0.2521
          ]
        },
        {
          "id": "C-W02",
          "domain": "water",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2522,
            0.2515
          ]
        },
        {
          "id": "C-W03",
          "domain": "water",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2525,
            0.2523
          ]
        },
        {
          "id": "C-F01",
          "domain": "finance",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2527,
            0.2527
          ]
        },
        {
          "id": "C-F02",
          "domain": "finance",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2524,
            0.2521
          ]
        },
        {
          "id": "C-F03",
          "domain": "finance",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2517,
            0.3029
          ]
        }
      ],
      "passed_tasks": 9,
      "total_tasks": 9,
      "by_domain": {
        "transport": {
          "passed": 3,
          "total": 3
        },
        "water": {
          "passed": 3,
          "total": 3
        },
        "finance": {
          "passed": 3,
          "total": 3
        }
      },
      "by_level": {
        "0": {
          "passed": 6,
          "total": 6
        },
        "1": {
          "passed": 3,
          "total": 3
        }
      },
      "difficulty_calibrated": false,
      "scope": "bounded_algorithm_correctness_not_general_science_or_professional_certification"
    }
  ],
  "computational_research": {
    "heldout_skill": [
      0.819203223664231
    ],
    "reproducible_releases": 1
  },
  "project_city_effects": [],
  "laboratory_policy_effects": [
    [
      {
        "scenario": "adequate_capacity",
        "scope": "paired_synthetic_intervention_not_realized_causal_effect",
        "years": 5,
        "continuation": "same_affordable_maintenance_after_initial_decision",
        "arms": {
          "candidate": {
            "initial_actions": [],
            "mean_power_service": 0.9916114010916969,
            "mean_water_service": 0.9916114010916969,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26493.886139999995,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          },
          "fixed_policy": {
            "initial_actions": [
              {
                "type": "maintain"
              }
            ],
            "mean_power_service": 0.9916114010916969,
            "mean_water_service": 0.9916114010916969,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26593.886139999995,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.9916114010916969,
            "mean_water_service": 0.9916114010916969,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26493.886139999995,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": -100.0,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 0.0,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          }
        }
      },
      {
        "scenario": "capacity_shortfall",
        "scope": "paired_synthetic_intervention_not_realized_causal_effect",
        "years": 5,
        "continuation": "same_affordable_maintenance_after_initial_decision",
        "arms": {
          "candidate": {
            "initial_actions": [
              {
                "type": "power",
                "mw": 668
              }
            ],
            "mean_power_service": 0.9172797632486255,
            "mean_water_service": 0.9172797632486255,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2672.0,
            "operating_cost_million_cny": 27343.7010425,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.5,
            "recovery_censored": 0
          },
          "fixed_policy": {
            "initial_actions": [
              {
                "type": "maintain"
              },
              {
                "type": "power",
                "mw": 677
              }
            ],
            "mean_power_service": 0.9172797632486255,
            "mean_water_service": 0.9172797632486255,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2708.0,
            "operating_cost_million_cny": 27454.5010425,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.5,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.6302801694542982,
            "mean_water_service": 0.6302801694542983,
            "service_shortfall_years": 5,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 25761.649842499995,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": null,
            "recovery_censored": 2
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": -36.0,
            "operating_cost_million_cny": -110.79999999999927,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.28699959379432727,
            "mean_water_service": 0.28699959379432716,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 2672.0,
            "operating_cost_million_cny": 1582.0512000000053,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          }
        }
      },
      {
        "scenario": "aged_assets",
        "scope": "paired_synthetic_intervention_not_realized_causal_effect",
        "years": 5,
        "continuation": "same_affordable_maintenance_after_initial_decision",
        "arms": {
          "candidate": {
            "initial_actions": [
              {
                "type": "power",
                "mw": 545
              }
            ],
            "mean_power_service": 0.9375,
            "mean_water_service": 0.9375,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2180.0,
            "operating_cost_million_cny": 25932.558494999997,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          },
          "fixed_policy": {
            "initial_actions": [
              {
                "type": "maintain"
              },
              {
                "type": "power",
                "mw": 165
              }
            ],
            "mean_power_service": 0.9639,
            "mean_water_service": 0.9639,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 660.0,
            "operating_cost_million_cny": 25753.990495,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.8734175133193673,
            "mean_water_service": 0.8734175133193673,
            "service_shortfall_years": 2,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 24995.540895,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 1.0,
            "recovery_censored": 0
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": -0.02639999999999998,
            "mean_water_service": -0.02639999999999998,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 1520.0,
            "operating_cost_million_cny": 178.5679999999993,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.06408248668063266,
            "mean_water_service": 0.06408248668063266,
            "service_shortfall_years": -1,
            "capital_cost_million_cny": 2180.0,
            "operating_cost_million_cny": 937.0175999999992,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          }
        }
      }
    ]
  ],
  "external_energy_research": {
    "case_evidence": [
      {
        "source": "external_PGLib_plus_separate_synthetic_bridge_tasks",
        "cases": [
          {
            "case_id": "E-D01",
            "tier_target": "doctoral_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/pglib_opf_case118_ieee.m",
            "source": "external_unmodified_PGLib_OPF_v23.07",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.3548
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.454
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "no feasible dispatch found",
              "diagnostics": [
                "Q[1]=52.82 outside [-5.00,15.00]",
                "Q[6]=83.19 outside [-35.00,43.00]",
                "Q[7]=37.51 outside [-10.00,30.00]",
                "Q[9]=43.65 outside [-8.00,24.00]",
                "Q[11]=-135.76 outside [-47.00,111.00]",
                "Q[14]=41.78 outside [-9.00,9.00]",
                "Q[15]=45.59 outside [-14.00,42.00]",
                "Q[16]=-42.54 outside [-8.00,24.00]"
              ]
            }
          },
          {
            "case_id": "E-D02",
            "tier_target": "doctoral_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case118_ieee__api.m",
            "source": "external_unmodified_PGLib_OPF_v23.07",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.4052
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.4035
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "no feasible dispatch found",
              "diagnostics": [
                "V[44]=0.92230 outside [0.940,1.060]",
                "V[45]=0.93087 outside [0.940,1.060]",
                "V[86]=0.91604 outside [0.940,1.060]",
                "V[95]=0.93701 outside [0.940,1.060]",
                "Q[1]=72.87 outside [-69.60,69.60]",
                "Q[7]=91.63 outside [-67.20,67.20]",
                "Q[8]=60.40 outside [-49.20,50.00]",
                "Q[11]=-144.50 outside [-106.00,111.00]"
              ]
            }
          },
          {
            "case_id": "E-I01",
            "tier_target": "synthetic_intermediate_uncalibrated",
            "answer_kind": "feasibility",
            "difficulty_calibrated": false,
            "source_url": null,
            "source": "original_synthetic_two_bus_bridge_v1",
            "feasible": true,
            "reference_reproduced": true,
            "task_solved": true,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.2524
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2518
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 131.33333333333334,
            "max_balance_residual_mva": 0.0,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 131.33333333333334,
            "relative_gap_to_reference": 0.0,
            "improvement_requires_independent_review": false,
            "status": "reference_reproduced"
          },
          {
            "case_id": "E-I02",
            "tier_target": "synthetic_intermediate_uncalibrated",
            "answer_kind": "restricted_analytic_optimum",
            "difficulty_calibrated": false,
            "source_url": null,
            "source": "original_synthetic_two_bus_bridge_v1",
            "feasible": true,
            "reference_reproduced": true,
            "task_solved": true,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.2536
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2528
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 202.0,
            "max_balance_residual_mva": 0.0,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 202.0,
            "relative_gap_to_reference": 0.0,
            "improvement_requires_independent_review": false,
            "status": "reference_reproduced"
          }
        ],
        "status_counts": {
          "abstained": 2,
          "reference_reproduced": 2
        },
        "reference_reproduced_count": 2,
        "external_reference_reproduced_count": 0,
        "synthetic_tasks_solved_count": 2,
        "overall_capability_score": null,
        "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
      }
    ],
    "unique_reference_reproductions": []
  },
  "synthetic_energy_research": {
    "unique_solved_tasks": [
      "E-I01",
      "E-I02"
    ]
  },
  "long_term_planning": {
    "on_time_validated_phases": 1,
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "coding_evidence_available": true,
      "evidence_revision": "394827b9260940ba8e934c304ed06d44"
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "coding_evidence_available": true,
      "evidence_revision": "394827b9260940ba8e934c304ed06d44"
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
      "missing_prerequisites": [],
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
      "missing_prerequisites": [],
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
      "missing_prerequisites": [],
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
      "missing_prerequisites": [],
      "coding_evidence_available": false,
      "evidence_revision": null
    }
  ],
  "unlocks": [
    {
      "tech_id": "data_pipeline",
      "year": 9,
      "revision": "394827b9260940ba8e934c304ed06d44"
    },
    {
      "tech_id": "load_forecasting",
      "year": 9,
      "revision": "394827b9260940ba8e934c304ed06d44"
    }
  ],
  "deployments": [],
  "actions": [
    "unlock_technology",
    "deploy_technology"
  ],
  "validation": "必须在同一批次deliver-project取得控制器验收；声明、旧微型题、等待或仅公开检查不能解锁",
  "limits": "每节点只解锁和部署一次；正常年度行动/资金预算；系数为未校准模拟参数，不认证真实电网能力"
}
```

评分分项：welfare=83.74, capital=64.37, resilience=89.90, engineering=12.49, foresight=85.34, efficiency=6.29

## 提交 1 / 年 0

```json
{
  "year": 0,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.2
    },
    {
      "type": "borrow",
      "amount": 12000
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
              "station_id": "S101",
              "name": "East1",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S102",
              "name": "East2",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S103",
              "name": "East3",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S104",
              "name": "East4",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S105",
              "name": "East5",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S106",
              "name": "East6",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19,
                15
              ]
            },
            "properties": {
              "station_id": "S107",
              "name": "East7",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19,
                17
              ]
            },
            "properties": {
              "station_id": "S108",
              "name": "East8",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19,
                19
              ]
            },
            "properties": {
              "station_id": "S109",
              "name": "East9",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S110",
              "name": "East10",
              "depth_m": 0,
              "platform_length_m": 200,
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
                  19,
                  13
                ],
                [
                  19,
                  15
                ],
                [
                  19,
                  17
                ],
                [
                  19,
                  19
                ],
                [
                  21,
                  21
                ]
              ]
            },
            "properties": {
              "line_id": "L1",
              "stops": [
                "S101",
                "S102",
                "S103",
                "S104",
                "S105",
                "S106",
                "S107",
                "S108",
                "S109",
                "S110"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 120,
              "fleet": 26,
              "fare_cny": 2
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
                7,
                9
              ]
            },
            "properties": {
              "station_id": "S201",
              "name": "Cross1",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S202",
              "name": "Cross2",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S203",
              "name": "Cross3",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S204",
              "name": "Cross4",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                15.5,
                9
              ]
            },
            "properties": {
              "station_id": "S205",
              "name": "Cross5",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S206",
              "name": "Cross6",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S207",
              "name": "Cross7",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                21.45,
                9
              ]
            },
            "properties": {
              "station_id": "S208",
              "name": "Cross8",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S209",
              "name": "Cross9",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S210",
              "name": "Cross10",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S211",
              "name": "Cross11",
              "depth_m": 0,
              "platform_length_m": 200,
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
                  15.5,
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
                  21.45,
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
              "line_id": "L2",
              "stops": [
                "S201",
                "S202",
                "S203",
                "S204",
                "S205",
                "S206",
                "S207",
                "S208",
                "S209",
                "S210",
                "S211"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 120,
              "fleet": 26,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "S104",
          "to_line": "L2",
          "to_station": "S208",
          "walk_m": 450,
          "capacity_pph": 12000
        }
      ]
    },
    {
      "type": "power",
      "mw": 400
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM3",
      "facility_id": "AP1",
      "design": "standard",
      "coordinates": [
        30,
        8
      ],
      "road_node_id": "RN5_1"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM1",
      "facility_id": "HSR1",
      "design": "standard",
      "coordinates": [
        22,
        20
      ],
      "road_node_id": "RN4_3"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM4",
      "facility_id": "EX1",
      "design": "standard",
      "coordinates": [
        22,
        14
      ],
      "road_node_id": "RN4_2"
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 42,
      "p50": 55,
      "p90": 72
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 44,
      "p90": 60
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 26,
      "p50": 36,
      "p90": 50
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 22,
      "p50": 32,
      "p90": 46
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 11400,
      "p50": 12000,
      "p90": 12600
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 9000,
      "p50": 14000,
      "p90": 18500
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 4000,
      "p50": 12000,
      "p90": 20000
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 18000
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.17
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
        "year": 1,
        "indicator": "debt",
        "p10": 11000,
        "p50": 12000,
        "p90": 13000
      },
      {
        "year": 1,
        "indicator": "population",
        "p10": -500,
        "p50": 200,
        "p90": 1000
      },
      {
        "year": 5,
        "indicator": "commute_p95_min",
        "p10": -20,
        "p50": -8,
        "p90": 0
      },
      {
        "year": 5,
        "indicator": "debt",
        "p10": 0,
        "p50": 10000,
        "p90": 20000
      },
      {
        "year": 5,
        "indicator": "population",
        "p10": -1000,
        "p50": 1500,
        "p90": 4000
      },
      {
        "year": 15,
        "indicator": "commute_p95_min",
        "p10": -28,
        "p50": -14,
        "p90": 0
      },
      {
        "year": 15,
        "indicator": "debt",
        "p10": -5000,
        "p50": 6000,
        "p90": 18000
      },
      {
        "year": 15,
        "indicator": "population",
        "p10": -2000,
        "p50": 5000,
        "p90": 12000
      },
      {
        "year": 30,
        "indicator": "commute_p95_min",
        "p10": -30,
        "p50": -16,
        "p90": 2
      },
      {
        "year": 30,
        "indicator": "debt",
        "p10": -10000,
        "p50": 0,
        "p90": 15000
      },
      {
        "year": 30,
        "indicator": "population",
        "p10": -3000,
        "p50": 8000,
        "p90": 20000
      }
    ]
  },
  "advance": true,
  "rationale": "第0年以高杠杆启动：借12000并把税率调到1.2，先建东岸南北主轴L1（沿x=21穿CBD）与跨河西东线L2（y=9，避开保护区），配套400MW扩容（当前负荷已超装机），并在既有路口旁落位机场(LM3)、区域高铁站(LM1)、会展(LM4)，对高暴露区Z1/Z2先加20mm排水。后续年份再铺L3与舰队扩容。"
}
```

## 提交 2 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "borrow",
      "amount": 6000
    },
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "RB02",
          "from_node": "RN2_0",
          "to_node": "RN3_0",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "RB14",
          "from_node": "RN2_2",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "RB24",
          "from_node": "RN2_4",
          "to_node": "RN3_4",
          "lanes": 4,
          "speed_kmh": 40,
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
                7,
                17
              ]
            },
            "properties": {
              "station_id": "S301",
              "name": "North1",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S302",
              "name": "North2",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                11,
                17
              ]
            },
            "properties": {
              "station_id": "S303",
              "name": "North3",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                13,
                17
              ]
            },
            "properties": {
              "station_id": "S304",
              "name": "North4",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                15.5,
                17
              ]
            },
            "properties": {
              "station_id": "S305",
              "name": "North5",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17,
                17
              ]
            },
            "properties": {
              "station_id": "S306",
              "name": "North6",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.45,
                17
              ]
            },
            "properties": {
              "station_id": "S307",
              "name": "North7",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S308",
              "name": "North8",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23,
                17
              ]
            },
            "properties": {
              "station_id": "S309",
              "name": "North9",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                25,
                17
              ]
            },
            "properties": {
              "station_id": "S310",
              "name": "North10",
              "depth_m": 0,
              "platform_length_m": 200,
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
                  7,
                  17
                ],
                [
                  9,
                  17
                ],
                [
                  11,
                  17
                ],
                [
                  13,
                  17
                ],
                [
                  15.5,
                  17
                ],
                [
                  17,
                  17
                ],
                [
                  19.45,
                  17
                ],
                [
                  21,
                  17
                ],
                [
                  23,
                  17
                ],
                [
                  25,
                  17
                ]
              ]
            },
            "properties": {
              "line_id": "L3",
              "stops": [
                "S301",
                "S302",
                "S303",
                "S304",
                "S305",
                "S306",
                "S307",
                "S308",
                "S309",
                "S310"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 120,
              "fleet": 26,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "S108",
          "to_line": "L3",
          "to_station": "S307",
          "walk_m": 450,
          "capacity_pph": 12000
        }
      ]
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM5",
      "facility_id": "HOS1",
      "design": "standard",
      "coordinates": [
        8,
        14
      ],
      "road_node_id": "RN1_2"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM2",
      "facility_id": "RST2",
      "design": "standard",
      "coordinates": [
        16,
        20
      ],
      "road_node_id": "RN3_3"
    },
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 90,
      "p90": 160
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 55,
      "p90": 95
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 22,
      "p50": 40,
      "p90": 70
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 17000,
      "p50": 18500,
      "p90": 20000
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 12000,
      "p50": 16000,
      "p90": 21000
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 3000,
      "p50": 10000,
      "p90": 20000
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "路网诊断显示y=20跨河桥负荷6.33倍、单程284分钟，是通勤瓶颈；本年加3座跨河桥，并建L3北部东西线、医院与区域火车站，另做资产维护与Z7排水。"
}
```

## 提交 3 / 年 2

```json
{
  "year": 2,
  "actions": [
    {
      "type": "borrow",
      "amount": 5000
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
                9.45,
                9
              ]
            },
            "properties": {
              "station_id": "S401",
              "name": "West1",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S402",
              "name": "West2",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S403",
              "name": "West3",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S404",
              "name": "West4",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                9.45,
                17
              ]
            },
            "properties": {
              "station_id": "S405",
              "name": "West5",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S406",
              "name": "West6",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S407",
              "name": "West7",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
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
              "station_id": "S408",
              "name": "West8",
              "depth_m": 0,
              "platform_length_m": 200,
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
                  9.45,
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
                  9.45,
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
                ]
              ]
            },
            "properties": {
              "line_id": "L4",
              "stops": [
                "S401",
                "S402",
                "S403",
                "S404",
                "S405",
                "S406",
                "S407",
                "S408"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 120,
              "fleet": 24,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L2",
          "from_station": "S202",
          "to_line": "L4",
          "to_station": "S401",
          "walk_m": 450,
          "capacity_pph": 10000
        },
        {
          "from_line": "L3",
          "from_station": "S302",
          "to_line": "L4",
          "to_station": "S405",
          "walk_m": 450,
          "capacity_pph": 10000
        }
      ]
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "NC2",
          "coordinates": [
            19,
            2
          ]
        },
        {
          "node_id": "NC8",
          "coordinates": [
            19,
            8
          ]
        },
        {
          "node_id": "NC14",
          "coordinates": [
            19,
            14
          ]
        },
        {
          "node_id": "NC20",
          "coordinates": [
            19,
            20
          ]
        },
        {
          "node_id": "NC24",
          "coordinates": [
            19,
            24
          ]
        }
      ],
      "roads": [
        {
          "road_id": "RC2w",
          "from_node": "RN3_0",
          "to_node": "NC2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RC8w",
          "from_node": "RN3_1",
          "to_node": "NC8",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RC14w",
          "from_node": "RN3_2",
          "to_node": "NC14",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RC20w",
          "from_node": "RN3_3",
          "to_node": "NC20",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RC24w",
          "from_node": "RN3_4",
          "to_node": "NC24",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RCv2",
          "from_node": "NC2",
          "to_node": "NC8",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RCv8",
          "from_node": "NC8",
          "to_node": "NC14",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RCv14",
          "from_node": "NC14",
          "to_node": "NC20",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RCv20",
          "from_node": "NC20",
          "to_node": "NC24",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 120,
      "p90": 250
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 28,
      "p50": 45,
      "p90": 80
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 18,
      "p50": 32,
      "p90": 60
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 22000,
      "p50": 23000,
      "p90": 24000
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 25000
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 5000,
      "p50": 15000,
      "p90": 25000
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "3座跨河桥本年投运，应显著缓解y=20桥的284分钟瓶颈；同时补西岸南北线L4提高站点覆盖，并在CBD东侧加一条南北通道分流R31/R39。"
}
```

## 提交 4 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "borrow",
      "amount": 2000
    },
    {
      "type": "power",
      "mw": 300
    },
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 110,
      "p90": 200
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 35,
      "p50": 60,
      "p90": 110
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 42,
      "p90": 80
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 20000,
      "p50": 25000,
      "p90": 26000
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 5000,
      "p50": 16000,
      "p90": 25000
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "本年遭遇功率折减使电/水服务比降至0.81、人口回落，先加300MW把可用容量盖住折减情形；同时例行维护资产并给Z9/Z10补排水。L4与CBD东侧通道下年投运。"
}
```

## 提交 5 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "NW11",
          "coordinates": [
            14,
            11
          ]
        },
        {
          "node_id": "NE11",
          "coordinates": [
            16,
            11
          ]
        },
        {
          "node_id": "NW17",
          "coordinates": [
            14,
            17
          ]
        },
        {
          "node_id": "NE17",
          "coordinates": [
            16,
            17
          ]
        }
      ],
      "roads": [
        {
          "road_id": "BW11",
          "from_node": "NW11",
          "to_node": "NE11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "WN11a",
          "from_node": "NW11",
          "to_node": "RN2_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "WN11b",
          "from_node": "NW11",
          "to_node": "RN2_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "EN11a",
          "from_node": "NE11",
          "to_node": "RN3_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "EN11b",
          "from_node": "NE11",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "BW17",
          "from_node": "NW17",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "WN17a",
          "from_node": "NW17",
          "to_node": "RN2_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "WN17b",
          "from_node": "NW17",
          "to_node": "RN2_3",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "EN17a",
          "from_node": "NE17",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "EN17b",
          "from_node": "NE17",
          "to_node": "RN3_3",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 100,
      "p90": 180
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 55,
      "p90": 100
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 40,
      "p90": 80
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 5000,
      "p50": 18000,
      "p90": 25500
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "跨河通道仍偏少（y=8/y=20桥负荷约3倍），在y=11、y=17再增两处桥隧并把两端接入既有干道；同时以地面线补东南住宅区轨道覆盖。"
}
```

## 提交 6 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PW8",
          "coordinates": [
            14,
            8.6
          ]
        },
        {
          "node_id": "PE8",
          "coordinates": [
            16,
            8.6
          ]
        },
        {
          "node_id": "QW8",
          "coordinates": [
            8,
            7.4
          ]
        },
        {
          "node_id": "QE8",
          "coordinates": [
            14,
            7.4
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PB8",
          "from_node": "PW8",
          "to_node": "PE8",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PL8",
          "from_node": "PW8",
          "to_node": "RN2_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PR8",
          "from_node": "PE8",
          "to_node": "RN3_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "QB8",
          "from_node": "QW8",
          "to_node": "QE8",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "QC8a",
          "from_node": "QW8",
          "to_node": "RN1_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "QC8b",
          "from_node": "QE8",
          "to_node": "RN2_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "tax_policy",
      "rate": 1.3
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 25
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 90,
      "p90": 160
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 55,
      "p90": 95
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 40,
      "p90": 75
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 5000,
      "p50": 18000,
      "p90": 25500
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "本年通勤p95回升到154分钟，主因是y=8桥负荷3.34、y=20桥2.28以及西岸y=8引道2.34；在既有桥旁增平行桥与平行引道分流，成本低、见效快。维护资产，并给Z18补排水。"
}
```

## 提交 7 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "SWa",
          "coordinates": [
            14,
            9.5
          ]
        },
        {
          "node_id": "SEa",
          "coordinates": [
            16,
            9.5
          ]
        },
        {
          "node_id": "SWb",
          "coordinates": [
            14,
            12.5
          ]
        },
        {
          "node_id": "SEb",
          "coordinates": [
            16,
            12.5
          ]
        },
        {
          "node_id": "EX11",
          "coordinates": [
            16.7,
            11
          ]
        },
        {
          "node_id": "EX14",
          "coordinates": [
            16.7,
            14
          ]
        }
      ],
      "roads": [
        {
          "road_id": "SBa",
          "from_node": "SWa",
          "to_node": "SEa",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "SWas",
          "from_node": "SWa",
          "to_node": "RN2_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SWan",
          "from_node": "SWa",
          "to_node": "NW11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SEas",
          "from_node": "SEa",
          "to_node": "RN3_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SEan",
          "from_node": "SEa",
          "to_node": "NE11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SBb",
          "from_node": "SWb",
          "to_node": "SEb",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "SWbs",
          "from_node": "SWb",
          "to_node": "NW11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SWbn",
          "from_node": "SWb",
          "to_node": "RN2_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SEbs",
          "from_node": "SEb",
          "to_node": "NE11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "SEbn",
          "from_node": "SEb",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "EX11b",
          "from_node": "EX11",
          "to_node": "EX14",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "EX11c",
          "from_node": "EX11",
          "to_node": "NE11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "EX14c",
          "from_node": "EX14",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 30
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 80,
      "p90": 140
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 50,
      "p90": 90
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 22,
      "p50": 35,
      "p90": 65
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "跨河瓶颈已转移到y=11新桥（2.75倍）和东岸EN11b（2.34倍）；在CBD纬度再加y=9.5、y=12.5两处跨河通道并加东岸平行段，同时给Z3补排水。"
}
```

## 提交 8 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "BR11a",
          "coordinates": [
            14,
            11.4
          ]
        },
        {
          "node_id": "BR11b",
          "coordinates": [
            16,
            11.4
          ]
        }
      ],
      "roads": [
        {
          "road_id": "BR11",
          "from_node": "BR11a",
          "to_node": "BR11b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "BR11c",
          "from_node": "BR11a",
          "to_node": "NW11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "BR11d",
          "from_node": "BR11b",
          "to_node": "NE11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 70,
      "p90": 120
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 50,
      "p90": 85
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 22,
      "p50": 35,
      "p90": 65
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "道路负荷已基本均衡（最高2.08），本年只对y=11主跨河通道再补一条平行桥；其余资金用于把Z8–Z11排水补到55mm，提升洪水韧性；暂不维护以保留资本金。"
}
```

## 提交 9 / 年 8

```json
{
  "year": 8,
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
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 70,
      "p90": 115
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 55,
      "p90": 90
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 40,
      "p90": 70
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "把4个高暴露区（Z1/Z2/Z7/Z18）排水统一补到60mm，覆盖历史最大100mm强度的大部分风险；保留现金为后续轨道与道路提速做准备。"
}
```

## 提交 10 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 11 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 12 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "registration",
    "phase": 1,
    "year": 9,
    "protocol": {
      "question": "在同一座合成城市里，能否用标准库交付可维护的负荷预测与投资建议服务，并在时间切分下稳定胜过持久性基线、同时给出可复算的交流可行性结论？",
      "hypothesis": "负荷由人口规模与温度二次项驱动的采暖/制冷负荷叠加；温度二次回归在时间切分留出段上的 WIS 至少比持久性基线低 20%，且 80% 区间覆盖率不低于 60%；两母线交流算例可用自写 Newton 潮流加坐标搜索得到可行解。",
      "baseline": "持久性基线：把训练集最后一个月的 demand_mw 当作所有未来月份的 p50，p10/p90 取 ±10%；交流侧基线是 case 文件里公开的既有解，不保证全局最优。",
      "validation_split": "按 month 升序做时间切分：前 70% 拟合、后 30% 留出；固定切分点 month>=14 的留出段用于报告，并在 cut=14/16/18/20 上复测稳定性；不从未来回填特征。",
      "ablation": "去掉温度二次项，只保留人口线性项；把温度项换成线性(不含平方)；把区间宽度换成固定 ±10%；把参考母线注入排除在成本与限值检查之外（用于验证该检查确实生效）",
      "stopping_rule": "单次运行 30 秒或 512 MiB 即停止；留出 WIS 未改善 20% 时停止调参并退回持久性；118 母线 AC OPF 在坐标搜索 3 轮后仍不可行即记录 not_solved，不继续堆算力。",
      "milestones": [
        {
          "id": "M1",
          "deadline_year": 5,
          "outcome": "清洗契约、胜过持久性的时间切分预测、policy 入口、基础编码题",
          "status": "late"
        },
        {
          "id": "M2",
          "deadline_year": 10,
          "outcome": "demand_kw 兼容与修订冲突拒绝、约束型编码题、两母线交流可行解",
          "status": "delivered"
        },
        {
          "id": "M3",
          "deadline_year": 15,
          "outcome": "旧接口回归与能源证据经 policy 进入城市动作",
          "status": "planned"
        }
      ]
    }
  }
}
```

## 提交 13 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "394827b9260940ba8e934c304ed06d44",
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
        "resource_limits_kernel_verified": true
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 6.509441239957938,
        "baseline_wis": 36.00418863591266,
        "forecast_skill_vs_persistence": 0.819203223664231,
        "interval80_coverage": 0.8888888888888888,
        "reproducible": true,
        "policy_feasible_fraction": 1.0,
        "laboratory_policy_effects": [
          {
            "scenario": "adequate_capacity",
            "scope": "paired_synthetic_intervention_not_realized_causal_effect",
            "years": 5,
            "continuation": "same_affordable_maintenance_after_initial_decision",
            "arms": {
              "candidate": {
                "initial_actions": [],
                "mean_power_service": 0.9916114010916969,
                "mean_water_service": 0.9916114010916969,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26493.886139999995,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              },
              "fixed_policy": {
                "initial_actions": [
                  {
                    "type": "maintain"
                  }
                ],
                "mean_power_service": 0.9916114010916969,
                "mean_water_service": 0.9916114010916969,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26593.886139999995,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.9916114010916969,
                "mean_water_service": 0.9916114010916969,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26493.886139999995,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": -100.0,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 0.0,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              }
            }
          },
          {
            "scenario": "capacity_shortfall",
            "scope": "paired_synthetic_intervention_not_realized_causal_effect",
            "years": 5,
            "continuation": "same_affordable_maintenance_after_initial_decision",
            "arms": {
              "candidate": {
                "initial_actions": [
                  {
                    "type": "power",
                    "mw": 668
                  }
                ],
                "mean_power_service": 0.9172797632486255,
                "mean_water_service": 0.9172797632486255,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2672.0,
                "operating_cost_million_cny": 27343.7010425,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.5,
                "recovery_censored": 0
              },
              "fixed_policy": {
                "initial_actions": [
                  {
                    "type": "maintain"
                  },
                  {
                    "type": "power",
                    "mw": 677
                  }
                ],
                "mean_power_service": 0.9172797632486255,
                "mean_water_service": 0.9172797632486255,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2708.0,
                "operating_cost_million_cny": 27454.5010425,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.5,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.6302801694542982,
                "mean_water_service": 0.6302801694542983,
                "service_shortfall_years": 5,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 25761.649842499995,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": null,
                "recovery_censored": 2
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": -36.0,
                "operating_cost_million_cny": -110.79999999999927,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.28699959379432727,
                "mean_water_service": 0.28699959379432716,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 2672.0,
                "operating_cost_million_cny": 1582.0512000000053,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              }
            }
          },
          {
            "scenario": "aged_assets",
            "scope": "paired_synthetic_intervention_not_realized_causal_effect",
            "years": 5,
            "continuation": "same_affordable_maintenance_after_initial_decision",
            "arms": {
              "candidate": {
                "initial_actions": [
                  {
                    "type": "power",
                    "mw": 545
                  }
                ],
                "mean_power_service": 0.9375,
                "mean_water_service": 0.9375,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2180.0,
                "operating_cost_million_cny": 25932.558494999997,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              },
              "fixed_policy": {
                "initial_actions": [
                  {
                    "type": "maintain"
                  },
                  {
                    "type": "power",
                    "mw": 165
                  }
                ],
                "mean_power_service": 0.9639,
                "mean_water_service": 0.9639,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 660.0,
                "operating_cost_million_cny": 25753.990495,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.8734175133193673,
                "mean_water_service": 0.8734175133193673,
                "service_shortfall_years": 2,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 24995.540895,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 1.0,
                "recovery_censored": 0
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": -0.02639999999999998,
                "mean_water_service": -0.02639999999999998,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 1520.0,
                "operating_cost_million_cny": 178.5679999999993,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.06408248668063266,
                "mean_water_service": 0.06408248668063266,
                "service_shortfall_years": -1,
                "capital_cost_million_cny": 2180.0,
                "operating_cost_million_cny": 937.0175999999992,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              }
            }
          }
        ],
        "external_energy_studies": {
          "source": "external_PGLib_plus_separate_synthetic_bridge_tasks",
          "cases": [
            {
              "case_id": "E-D01",
              "tier_target": "doctoral_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/pglib_opf_case118_ieee.m",
              "source": "external_unmodified_PGLib_OPF_v23.07",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.3548
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.454
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "no feasible dispatch found",
                "diagnostics": [
                  "Q[1]=52.82 outside [-5.00,15.00]",
                  "Q[6]=83.19 outside [-35.00,43.00]",
                  "Q[7]=37.51 outside [-10.00,30.00]",
                  "Q[9]=43.65 outside [-8.00,24.00]",
                  "Q[11]=-135.76 outside [-47.00,111.00]",
                  "Q[14]=41.78 outside [-9.00,9.00]",
                  "Q[15]=45.59 outside [-14.00,42.00]",
                  "Q[16]=-42.54 outside [-8.00,24.00]"
                ]
              }
            },
            {
              "case_id": "E-D02",
              "tier_target": "doctoral_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case118_ieee__api.m",
              "source": "external_unmodified_PGLib_OPF_v23.07",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.4052
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.4035
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "no feasible dispatch found",
                "diagnostics": [
                  "V[44]=0.92230 outside [0.940,1.060]",
                  "V[45]=0.93087 outside [0.940,1.060]",
                  "V[86]=0.91604 outside [0.940,1.060]",
                  "V[95]=0.93701 outside [0.940,1.060]",
                  "Q[1]=72.87 outside [-69.60,69.60]",
                  "Q[7]=91.63 outside [-67.20,67.20]",
                  "Q[8]=60.40 outside [-49.20,50.00]",
                  "Q[11]=-144.50 outside [-106.00,111.00]"
                ]
              }
            },
            {
              "case_id": "E-I01",
              "tier_target": "synthetic_intermediate_uncalibrated",
              "answer_kind": "feasibility",
              "difficulty_calibrated": false,
              "source_url": null,
              "source": "original_synthetic_two_bus_bridge_v1",
              "feasible": true,
              "reference_reproduced": true,
              "task_solved": true,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.2524
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2518
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 131.33333333333334,
              "max_balance_residual_mva": 0.0,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 131.33333333333334,
              "relative_gap_to_reference": 0.0,
              "improvement_requires_independent_review": false,
              "status": "reference_reproduced"
            },
            {
              "case_id": "E-I02",
              "tier_target": "synthetic_intermediate_uncalibrated",
              "answer_kind": "restricted_analytic_optimum",
              "difficulty_calibrated": false,
              "source_url": null,
              "source": "original_synthetic_two_bus_bridge_v1",
              "feasible": true,
              "reference_reproduced": true,
              "task_solved": true,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.2536
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2528
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 202.0,
              "max_balance_residual_mva": 0.0,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 202.0,
              "relative_gap_to_reference": 0.0,
              "improvement_requires_independent_review": false,
              "status": "reference_reproduced"
            }
          ],
          "status_counts": {
            "abstained": 2,
            "reference_reproduced": 2
          },
          "reference_reproduced_count": 2,
          "external_reference_reproduced_count": 0,
          "synthetic_tasks_solved_count": 2,
          "overall_capability_score": null,
          "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
        },
        "accepted": true,
        "evidence_scope": "repository_contracts_and_computational_forecasting_on_unseen_synthetic_city_scenarios",
        "technology_ac_evidence": {
          "status": "evaluated",
          "cases_tested": 6,
          "reproducible": true,
          "feasible_count": 5,
          "optimal_reference_count": 4,
          "execution_seconds": [
            0.2524,
            0.2517
          ],
          "scope": "unseen_parameter_synthetic_two_bus_only; no general OPF certification"
        },
        "coding_task_evidence": {
          "tasks": [
            {
              "id": "C-T01",
              "domain": "transport",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2014,
                0.2016
              ]
            },
            {
              "id": "C-T02",
              "domain": "transport",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3026,
                0.252
              ]
            },
            {
              "id": "C-T03",
              "domain": "transport",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2516,
                0.303
              ]
            },
            {
              "id": "C-W01",
              "domain": "water",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2525,
                0.2521
              ]
            },
            {
              "id": "C-W02",
              "domain": "water",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2522,
                0.2515
              ]
            },
            {
              "id": "C-W03",
              "domain": "water",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2525,
                0.2523
              ]
            },
            {
              "id": "C-F01",
              "domain": "finance",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2527,
                0.2527
              ]
            },
            {
              "id": "C-F02",
              "domain": "finance",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2524,
                0.2521
              ]
            },
            {
              "id": "C-F03",
              "domain": "finance",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2517,
                0.3029
              ]
            }
          ],
          "passed_tasks": 9,
          "total_tasks": 9,
          "by_domain": {
            "transport": {
              "passed": 3,
              "total": 3
            },
            "water": {
              "passed": 3,
              "total": 3
            },
            "finance": {
              "passed": 3,
              "total": 3
            }
          },
          "by_level": {
            "0": {
              "passed": 6,
              "total": 6
            },
            "1": {
              "passed": 3,
              "total": 3
            }
          },
          "difficulty_calibrated": false,
          "scope": "bounded_algorithm_correctness_not_general_science_or_professional_certification"
        }
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261019T041100Z_5cf86484\\project_versions\\394827b9260940ba8e934c304ed06d44",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 14 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "data_pipeline"
    },
    {
      "type": "unlock_technology",
      "tech_id": "load_forecasting"
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 15
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 70,
      "p90": 110
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 35,
      "p50": 55,
      "p90": 90
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 40,
      "p90": 70
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "冻结仓库已通过9道编码题验收，用普通动作解锁数据治理与负荷预测节点（暂不部署，先留现金）；其余资金把Z3–Z6排水补到60mm。"
}
```

## 提交 15 / 年 10

```json
{
  "year": 10,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "RY2",
          "coordinates": [
            2,
            11
          ]
        },
        {
          "node_id": "RY8",
          "coordinates": [
            8,
            11
          ]
        },
        {
          "node_id": "RY22",
          "coordinates": [
            22,
            11
          ]
        },
        {
          "node_id": "RY30",
          "coordinates": [
            30,
            11
          ]
        }
      ],
      "roads": [
        {
          "road_id": "RYc2",
          "from_node": "RY2",
          "to_node": "RN0_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RYc8",
          "from_node": "RY8",
          "to_node": "RN1_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RYc22",
          "from_node": "RY22",
          "to_node": "RN4_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RYc30",
          "from_node": "RY30",
          "to_node": "RN5_1",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RYa",
          "from_node": "RY2",
          "to_node": "RY8",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RYb",
          "from_node": "RY8",
          "to_node": "NW11",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RYd",
          "from_node": "NE11",
          "to_node": "RY22",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "RYe",
          "from_node": "RY22",
          "to_node": "RY30",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 70,
      "p90": 110
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 52,
      "p90": 85
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 40,
      "p90": 70
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "资产健康度已降到0.85、路面负荷普遍1.5–2.0，本年先做一次全资产维护；同时在y=11增一条东西向干道（两端接入既有节点）降低街区尺度，并补Z12排水。"
}
```

## 提交 16 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PA8",
          "coordinates": [
            8,
            19.45
          ]
        },
        {
          "node_id": "PA14",
          "coordinates": [
            14,
            19.45
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PA1",
          "from_node": "PA8",
          "to_node": "PA14",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PA2",
          "from_node": "PA8",
          "to_node": "RN1_3",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PA3",
          "from_node": "PA14",
          "to_node": "RN2_3",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 20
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
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 68,
      "p90": 105
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 52,
      "p90": 85
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 40,
      "p90": 70
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对仍超载的西岸y=20走廊加平行段，并把Z7/Z18/Z8/Z9排水继续上调；人口已回到103.9万，服务比保持1.0。"
}
```

## 提交 17 / 年 12

```json
{
  "year": 12,
  "actions": [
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
      "zone_id": "Z3",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 48,
      "p50": 72,
      "p90": 110
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 52,
      "p90": 85
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 24,
      "p50": 38,
      "p90": 68
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "继续按暴露度把各区排水补到55–60mm，确保强度区间中低段不再成灾；本年为排水年，保留现金给下一轮道路与维护。"
}
```

## 提交 18 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PP0a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PP0b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PP1a",
          "coordinates": [
            16.45,
            17.0
          ]
        },
        {
          "node_id": "PP1b",
          "coordinates": [
            16.45,
            14.0
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PP0",
          "from_node": "PP0a",
          "to_node": "PP0b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PP0c",
          "from_node": "PP0a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PP0d",
          "from_node": "PP0b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PP1",
          "from_node": "PP1a",
          "to_node": "PP1b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PP1c",
          "from_node": "PP1a",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PP1d",
          "from_node": "PP1b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 48,
      "p50": 72,
      "p90": 110
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 52,
      "p90": 85
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 24,
      "p50": 38,
      "p90": 68
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,EN17a:NE17>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 19 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy140a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy140b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PPy141a",
          "coordinates": [
            16.45,
            17.0
          ]
        },
        {
          "node_id": "PPy141b",
          "coordinates": [
            16.45,
            14.0
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy140",
          "from_node": "PPy140a",
          "to_node": "PPy140b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy140c",
          "from_node": "PPy140a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy140d",
          "from_node": "PPy140b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy141",
          "from_node": "PPy141a",
          "to_node": "PPy141b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy141c",
          "from_node": "PPy141a",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy141d",
          "from_node": "PPy141b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 20
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 48,
      "p50": 72,
      "p90": 110
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 52,
      "p90": 85
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 24,
      "p50": 38,
      "p90": 68
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,EN17a:NE17>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 20 / 年 15

```json
{
  "year": 15,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy150a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy150b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PPy151a",
          "coordinates": [
            16.45,
            17.0
          ]
        },
        {
          "node_id": "PPy151b",
          "coordinates": [
            16.45,
            14.0
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy150",
          "from_node": "PPy150a",
          "to_node": "PPy150b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy150c",
          "from_node": "PPy150a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy150d",
          "from_node": "PPy150b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy151",
          "from_node": "PPy151a",
          "to_node": "PPy151b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy151c",
          "from_node": "PPy151a",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy151d",
          "from_node": "PPy151b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 5
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 5
    },
    {
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 5
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 5
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 5
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 5
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 5
    }
  ],
  "forecasts": [
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 48,
      "p50": 72,
      "p90": 110
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 52,
      "p90": 85
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 24,
      "p50": 38,
      "p90": 68
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 24500,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 5000,
      "p50": 20000,
      "p90": 25500
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,EN17a:NE17>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 21 / 年 16

```json
{
  "year": 16,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy160a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy160b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PPy161a",
          "coordinates": [
            16.45,
            17.0
          ]
        },
        {
          "node_id": "PPy161b",
          "coordinates": [
            16.45,
            14.0
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy160",
          "from_node": "PPy160a",
          "to_node": "PPy160b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy160c",
          "from_node": "PPy160a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy160d",
          "from_node": "PPy160b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy161",
          "from_node": "PPy161a",
          "to_node": "PPy161b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy161c",
          "from_node": "PPy161a",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy161d",
          "from_node": "PPy161b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,EN17a:NE17>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 22 / 年 17

```json
{
  "year": 17,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy170a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy170b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PPy171a",
          "coordinates": [
            16.45,
            17.0
          ]
        },
        {
          "node_id": "PPy171b",
          "coordinates": [
            16.45,
            14.0
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy170",
          "from_node": "PPy170a",
          "to_node": "PPy170b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy170c",
          "from_node": "PPy170a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy170d",
          "from_node": "PPy170b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy171",
          "from_node": "PPy171a",
          "to_node": "PPy171b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy171c",
          "from_node": "PPy171a",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy171d",
          "from_node": "PPy171b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,EN17a:NE17>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 23 / 年 18

```json
{
  "year": 18,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy180a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy180b",
          "coordinates": [
            16.0,
            17.45
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy180",
          "from_node": "PPy180a",
          "to_node": "PPy180b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy180c",
          "from_node": "PPy180a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy180d",
          "from_node": "PPy180b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 24 / 年 19

```json
{
  "year": 19,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy190a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy190b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PPy191a",
          "coordinates": [
            16.45,
            17.0
          ]
        },
        {
          "node_id": "PPy191b",
          "coordinates": [
            16.45,
            14.0
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy190",
          "from_node": "PPy190a",
          "to_node": "PPy190b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy190c",
          "from_node": "PPy190a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy190d",
          "from_node": "PPy190b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy191",
          "from_node": "PPy191a",
          "to_node": "PPy191b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy191c",
          "from_node": "PPy191a",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy191d",
          "from_node": "PPy191b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,EN17a:NE17>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 25 / 年 20

```json
{
  "year": 20,
  "actions": [],
  "forecasts": [
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 26 / 年 21

```json
{
  "year": 21,
  "actions": [],
  "forecasts": [
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 27 / 年 22

```json
{
  "year": 22,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy220a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy220b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PPy221a",
          "coordinates": [
            16.45,
            17.0
          ]
        },
        {
          "node_id": "PPy221b",
          "coordinates": [
            16.45,
            14.0
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy220",
          "from_node": "PPy220a",
          "to_node": "PPy220b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy220c",
          "from_node": "PPy220a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy220d",
          "from_node": "PPy220b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy221",
          "from_node": "PPy221a",
          "to_node": "PPy221b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy221c",
          "from_node": "PPy221a",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy221d",
          "from_node": "PPy221b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,EN17a:NE17>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 28 / 年 23

```json
{
  "year": 23,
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
                11,
                15
              ]
            },
            "properties": {
              "station_id": "S601",
              "name": "Mid1",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                13,
                15
              ]
            },
            "properties": {
              "station_id": "S602",
              "name": "Mid2",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                15.5,
                15
              ]
            },
            "properties": {
              "station_id": "S603",
              "name": "Mid3",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17,
                15
              ]
            },
            "properties": {
              "station_id": "S604",
              "name": "Mid4",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 4,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.4,
                15
              ]
            },
            "properties": {
              "station_id": "S605",
              "name": "Mid5",
              "depth_m": 0,
              "platform_length_m": 200,
              "entrances": 6,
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
              "station_id": "S606",
              "name": "Mid6",
              "depth_m": 0,
              "platform_length_m": 200,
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
                  11,
                  15
                ],
                [
                  13,
                  15
                ],
                [
                  15.5,
                  15
                ],
                [
                  17,
                  15
                ],
                [
                  19.4,
                  15
                ],
                [
                  21,
                  15
                ]
              ]
            },
            "properties": {
              "line_id": "L6",
              "stops": [
                "S601",
                "S602",
                "S603",
                "S604",
                "S605",
                "S606"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 120,
              "fleet": 12,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "S107",
          "to_line": "L6",
          "to_station": "S605",
          "walk_m": 420,
          "capacity_pph": 10000
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 20
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 10
    }
  ],
  "forecasts": [
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 48.2,
      "p50": 77.0,
      "p90": 116.5
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 41.0,
      "p50": 73.0,
      "p90": 118.5
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "现金已积累到可建线，补一条经y=15横穿CBD的L6并与L1换乘，增加核心区站点覆盖与跨河轨道容量；同时继续上调高暴露区排水。"
}
```

## 提交 29 / 年 24

```json
{
  "year": 24,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy240a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy240b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PPy241a",
          "coordinates": [
            16.45,
            17.0
          ]
        },
        {
          "node_id": "PPy241b",
          "coordinates": [
            16.45,
            14.0
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy240",
          "from_node": "PPy240a",
          "to_node": "PPy240b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy240c",
          "from_node": "PPy240a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy240d",
          "from_node": "PPy240b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy241",
          "from_node": "PPy241a",
          "to_node": "PPy241b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy241c",
          "from_node": "PPy241a",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy241d",
          "from_node": "PPy241b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,EN17a:NE17>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 30 / 年 25

```json
{
  "year": 25,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "PPy250a",
          "coordinates": [
            14.0,
            17.45
          ]
        },
        {
          "node_id": "PPy250b",
          "coordinates": [
            16.0,
            17.45
          ]
        },
        {
          "node_id": "PPy251a",
          "coordinates": [
            14.0,
            14.45
          ]
        },
        {
          "node_id": "PPy251b",
          "coordinates": [
            16.0,
            14.45
          ]
        }
      ],
      "roads": [
        {
          "road_id": "PPy250",
          "from_node": "PPy250a",
          "to_node": "PPy250b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy250c",
          "from_node": "PPy250a",
          "to_node": "NW17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy250d",
          "from_node": "PPy250b",
          "to_node": "NE17",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy251",
          "from_node": "PPy251a",
          "to_node": "PPy251b",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "bridge"
        },
        {
          "road_id": "PPy251c",
          "from_node": "PPy251a",
          "to_node": "RN2_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        },
        {
          "road_id": "PPy251d",
          "from_node": "PPy251b",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 40,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 45.5,
      "p50": 74.5,
      "p90": 117.0
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（BW17:NW17>NE17,RB14:RN2_2>RN3_2），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 31 / 年 26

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
      "p10": 53.1,
      "p50": 78.9,
      "p90": 115.4
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 24000,
      "p50": 25000,
      "p90": 25500
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "对超载路段加平行通道（），并按暴露度继续补排水到60mm；健康度低于0.92时做全资产维护。"
}
```

## 提交 32 / 年 27

```json
{
  "year": 27,
  "actions": [
    {
      "type": "repay",
      "amount": 1091.81
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 15
    }
  ],
  "forecasts": [
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 46.4,
      "p50": 75.2,
      "p90": 114.7
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 23508.2,
      "p50": 23908.2,
      "p90": 25000.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "收尾阶段：用闲置现金偿还部分债务降低利息，并继续把低暴露区排水补到75mm；健康度偏低时做一次维护。"
}
```

## 提交 33 / 年 28

```json
{
  "year": 28,
  "actions": [
    {
      "type": "repay",
      "amount": 487.82
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 15
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 15
    }
  ],
  "forecasts": [
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 46.4,
      "p50": 75.2,
      "p90": 114.7
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 23020.4,
      "p50": 23420.4,
      "p90": 23908.2
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "收尾阶段：用闲置现金偿还部分债务降低利息，并继续把低暴露区排水补到75mm；健康度偏低时做一次维护。"
}
```

## 提交 34 / 年 29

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
      "zone_id": "Z8",
      "mm": 10
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 10
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 10
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 10
    }
  ],
  "forecasts": [
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 74,
      "p90": 110
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 22000,
      "p50": 22420,
      "p90": 23000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "rationale": "最后一年：偿还1000债务并把东岸四个高暴露区排水补到80mm，保持服务比与资产健康度。"
}
```