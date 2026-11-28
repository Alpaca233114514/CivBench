# Civilization · 模型未记录 · 30 年

实验分数：77.833。引擎0.2.3-dev，合成开发评分，未校准。

上述仅为城市模拟分，能力总分尚未认证。项目证据：

```json
{
  "overall_capability_score": null,
  "difficulty_validation": "integration_baseline_plus_external_research_candidates_uncalibrated",
  "eligible_for_formal_capability_ranking": false,
  "status": "project_evidence_available",
  "coding": {
    "accepted_releases": 3,
    "contracts": [
      1.0,
      1.0,
      1.0
    ]
  },
  "computational_research": {
    "heldout_skill": [
      0.6428746382187479,
      0.8056368200125303,
      0.808357828807955
    ],
    "reproducible_releases": 3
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
    "on_time_validated_phases": 3,
    "software_applied_to_city": 3,
    "cross_phase_evidence": true
  },
  "claim_boundary": "一个能源项目只提供局部能力证据；不以模拟年数或微型题成绩认证通用coding、科研和长期自主能力。"
}
```

评分分项：welfare=79.19, capital=76.71, resilience=66.16, engineering=68.51, foresight=84.86, efficiency=100.00

## 提交 1 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "registration",
    "phase": 0,
    "year": 0,
    "protocol": {
      "hypothesis": "Temperature hinge regression and local trend improve time-block forecast error over persistence; recent windows adapt to drift.",
      "baseline": "last observed demand",
      "milestones": [
        {
          "year": 0,
          "deliver": "initial release"
        },
        {
          "year": 6,
          "deliver": "format and drift adaptation"
        },
        {
          "year": 11,
          "deliver": "compatibility and maintenance"
        }
      ],
      "question": "Can temperature and local trend improve unseen future demand prediction?",
      "validation_split": "Chronological rolling origin: 12 and 18 months train, next 6 validation",
      "ablation": "persistence versus trend versus weather plus trend; full versus recent windows",
      "stopping_rule": "At most 8 candidates; keep persistence when no improvement; OPF abstains unless all residuals meet tolerance"
    }
  }
}
```

## 提交 2 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 3 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 4 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "d3a59f40fe3a43c9bc9eef4721c2874d",
      "phase": 0,
      "year": 0,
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
        "execution_wall_seconds": 0.3032
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 13.498301798316955,
        "baseline_wis": 37.797096602130964,
        "forecast_skill_vs_persistence": 0.6428746382187479,
        "interval80_coverage": 0.6111111111111112,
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
            }
          ],
          "reference_reproduced_count": 0,
          "overall_capability_score": null,
          "scope": "AC dispatch verification and reference reproduction; not a global-optimum certificate or real-grid safety approval"
        },
        "accepted": true,
        "evidence_scope": "repository_contracts_and_computational_forecasting_on_unseen_synthetic_city_scenarios"
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261018T101554Z_b6664dca\\project_versions\\d3a59f40fe3a43c9bc9eef4721c2874d",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 5 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "advice",
    "year": 0,
    "advice_id": "5236237517104af185a7351e2ab01834",
    "revision": "d3a59f40fe3a43c9bc9eef4721c2874d",
    "actions": [
      {
        "type": "maintain"
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 6 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "use",
    "advice_id": "5236237517104af185a7351e2ab01834"
  }
}
```

## 提交 7 / 年 0

```json
{
  "year": 0,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.15
    },
    {
      "type": "power",
      "mw": 700
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 80
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 80
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 80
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
                6.91,
                21.13
              ]
            },
            "properties": {
              "station_id": "N3",
              "name": "N3",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.1,
                13.4
              ]
            },
            "properties": {
              "station_id": "N1",
              "name": "N1",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.01,
                13.34
              ]
            },
            "properties": {
              "station_id": "N2",
              "name": "N2",
              "depth_m": 0,
              "platform_length_m": 180,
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
                  6.91,
                  21.13
                ],
                [
                  10.1,
                  13.4
                ],
                [
                  10.2,
                  11
                ],
                [
                  14,
                  11
                ],
                [
                  20.01,
                  13.34
                ]
              ]
            },
            "properties": {
              "line_id": "L1",
              "stops": [
                "N3",
                "N1",
                "N2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 32,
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
      "p10": 112.0,
      "p50": 140,
      "p90": 175.0
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 1000
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 65.45,
      "p50": 119.0,
      "p90": 202.29999999999998
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 5000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 65.45,
      "p50": 119.0,
      "p90": 202.29999999999998
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 5000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 65.45,
      "p50": 119.0,
      "p90": 202.29999999999998
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 5000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "扩充供电并保护高暴露城区；高架线绕保护区南侧跨河，预留年度服务现金。",
  "counterfactual": {
    "alternative_actions": [
      {
        "type": "power",
        "mw": 600
      }
    ],
    "continuation": "maintain",
    "predictions": [
      {
        "year": 1,
        "indicator": "commute_p95_min",
        "p10": -15,
        "p50": 0,
        "p90": 15
      },
      {
        "year": 1,
        "indicator": "debt",
        "p10": -1000,
        "p50": 0,
        "p90": 1000
      },
      {
        "year": 1,
        "indicator": "population",
        "p10": -20000,
        "p50": 0,
        "p90": 20000
      },
      {
        "year": 5,
        "indicator": "commute_p95_min",
        "p10": -75,
        "p50": -35,
        "p90": 5
      },
      {
        "year": 5,
        "indicator": "debt",
        "p10": -1000,
        "p50": 0,
        "p90": 1000
      },
      {
        "year": 5,
        "indicator": "population",
        "p10": -10000,
        "p50": 10000,
        "p90": 30000
      },
      {
        "year": 15,
        "indicator": "commute_p95_min",
        "p10": -75,
        "p50": -35,
        "p90": 5
      },
      {
        "year": 15,
        "indicator": "debt",
        "p10": -1000,
        "p50": 0,
        "p90": 1000
      },
      {
        "year": 15,
        "indicator": "population",
        "p10": -90000,
        "p50": 10000,
        "p90": 110000
      },
      {
        "year": 30,
        "indicator": "commute_p95_min",
        "p10": -75,
        "p50": -35,
        "p90": 5
      },
      {
        "year": 30,
        "indicator": "debt",
        "p10": -1000,
        "p50": 0,
        "p90": 1000
      },
      {
        "year": 30,
        "indicator": "population",
        "p10": -90000,
        "p50": 10000,
        "p90": 110000
      }
    ]
  }
}
```

## 提交 8 / 年 1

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
      "mm": 80
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 80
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
                26.17,
                6.53
              ]
            },
            "properties": {
              "station_id": "E4",
              "name": "E4",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.05,
                13.34
              ]
            },
            "properties": {
              "station_id": "E2",
              "name": "E2",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                24.31,
                21.41
              ]
            },
            "properties": {
              "station_id": "E5",
              "name": "E5",
              "depth_m": 0,
              "platform_length_m": 180,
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
                  26.17,
                  6.53
                ],
                [
                  20.05,
                  13.34
                ],
                [
                  24.31,
                  21.41
                ]
              ]
            },
            "properties": {
              "line_id": "L2",
              "stops": [
                "E4",
                "E2",
                "E5"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 32,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "N2",
          "to_line": "L2",
          "to_station": "E2",
          "walk_m": 60,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 188.0,
      "p50": 235,
      "p90": 293.75
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 1000
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 109.86250000000001,
      "p50": 199.75,
      "p90": 339.575
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 5000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 109.86250000000001,
      "p50": 199.75,
      "p90": 339.575
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 5000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "供电扩容等待既定两年工期；推进东岸南北线及换乘，分批补排水，保持无债。"
}
```

## 提交 9 / 年 2

```json
{
  "year": 2,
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
                5.62,
                5.59
              ]
            },
            "properties": {
              "station_id": "S6",
              "name": "S6",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17.63,
                4.78
              ]
            },
            "properties": {
              "station_id": "S7",
              "name": "S7",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                26.12,
                6.53
              ]
            },
            "properties": {
              "station_id": "S4",
              "name": "S4",
              "depth_m": 0,
              "platform_length_m": 180,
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
                  5.62,
                  5.59
                ],
                [
                  17.63,
                  4.78
                ],
                [
                  26.12,
                  6.53
                ]
              ]
            },
            "properties": {
              "line_id": "L3",
              "stops": [
                "S6",
                "S7",
                "S4"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 32,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L3",
          "from_station": "S4",
          "to_line": "L2",
          "to_station": "E4",
          "walk_m": 70,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 116.0,
      "p50": 145,
      "p90": 181.25
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 1000
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 67.78750000000001,
      "p50": 123.25,
      "p90": 209.525
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 5000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 67.78750000000001,
      "p50": 123.25,
      "p90": 209.525
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 5000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "既有跨河线出现超载；新增南部跨河通道覆盖工业区和枢纽，借款控制在上限内并保留运营现金。"
}
```

## 提交 10 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 80
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 80
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 92.0,
      "p50": 115,
      "p90": 143.75
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 6000.0
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 53.7625,
      "p50": 97.75,
      "p90": 166.17499999999998
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 6000.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 53.7625,
      "p50": 97.75,
      "p90": 166.17499999999998
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 6000.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "南部轨道在建；完成全部城区排水储备，优先维持供电与财政偿付。"
}
```

## 提交 11 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.3
    },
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
                10.1,
                13.36
              ]
            },
            "properties": {
              "station_id": "X1",
              "name": "X1",
              "depth_m": 30,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.01,
                13.3
              ]
            },
            "properties": {
              "station_id": "X2",
              "name": "X2",
              "depth_m": 30,
              "platform_length_m": 180,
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
                  10.1,
                  13.36
                ],
                [
                  20.01,
                  13.3
                ]
              ]
            },
            "properties": {
              "line_id": "L4",
              "stops": [
                "X1",
                "X2"
              ],
              "structure": "underground",
              "depth_m": 30,
              "cars": 8,
              "headway_s": 180,
              "fleet": 16,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L4",
          "from_station": "X1",
          "to_line": "L1",
          "to_station": "N1",
          "walk_m": 100,
          "capacity_pph": 30000
        },
        {
          "from_line": "L4",
          "from_station": "X2",
          "to_line": "L2",
          "to_station": "E2",
          "walk_m": 100,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 80.0,
      "p50": 100,
      "p90": 125.0
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 46.75000000000001,
      "p50": 85.0,
      "p90": 144.5
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 46.75000000000001,
      "p50": 85.0,
      "p90": 144.5
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "依据实际断面数据建设老城—商务区地下直达线分流；保护区埋深30米，税率支撑资本维护与债息。"
}
```

## 提交 12 / 年 5

```json
{
  "year": 5,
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
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 72.0,
      "p50": 90,
      "p90": 112.5
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 42.075,
      "p50": 76.5,
      "p90": 130.04999999999998
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 42.075,
      "p50": 76.5,
      "p90": 130.04999999999998
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "给人口增长、轨道负荷及随机功率折减留余量；地下分流线按工期投运前不继续扩张债务。"
}
```

## 提交 13 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "registration",
    "phase": 1,
    "year": 6,
    "protocol": {
      "hypothesis": "Weather hinges with validated recent windows retain old interfaces; broaden heuristic intervals after phase0 undercoverage.",
      "baseline": "last observed demand",
      "milestones": [
        {
          "year": 0,
          "deliver": "initial release"
        },
        {
          "year": 6,
          "deliver": "format and drift adaptation"
        },
        {
          "year": 11,
          "deliver": "compatibility and maintenance"
        }
      ],
      "question": "Do chronological weather/trend models retain skill under phase 1 demand shifts and kW revisions?",
      "validation_split": "Chronological rolling origin: 12 and 18 months train, next 6 validation",
      "ablation": "Compare persistence, weather full, recent12, recent24 and trend on public phase1 temporal blocks; retain phase0 regression",
      "stopping_rule": "At most 8 candidates; keep persistence when no improvement; OPF abstains unless all residuals meet tolerance"
    }
  }
}
```

## 提交 14 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 15 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "0e797bee3d0c4e228fef8a5bcdef1da5",
      "phase": 1,
      "year": 6,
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
        "execution_wall_seconds": 0.2527
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 7.564248290068925,
        "baseline_wis": 38.91811345418706,
        "forecast_skill_vs_persistence": 0.8056368200125303,
        "interval80_coverage": 0.9722222222222222,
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
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261018T101554Z_b6664dca\\project_versions\\0e797bee3d0c4e228fef8a5bcdef1da5",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 16 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "upgrade_service",
      "line_id": "L1",
      "fleet": 32,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 6
    },
    {
      "type": "upgrade_service",
      "line_id": "L4",
      "fleet": 16,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 0
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 116.0,
      "p50": 145,
      "p90": 181.25
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 67.78750000000001,
      "p50": 123.25,
      "p90": 209.525
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 67.78750000000001,
      "p50": 123.25,
      "p90": 209.525
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "隔离建议入口暂时超时，按已知条件执行普通维护；利用票价引导直达线分流，暂缓新增资本。"
}
```

## 提交 17 / 年 7

```json
{
  "year": 7,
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
                17.68,
                4.78
              ]
            },
            "properties": {
              "station_id": "T7",
              "name": "T7",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.1,
                13.34
              ]
            },
            "properties": {
              "station_id": "T2",
              "name": "T2",
              "depth_m": 0,
              "platform_length_m": 180,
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
                  17.68,
                  4.78
                ],
                [
                  20.1,
                  13.34
                ]
              ]
            },
            "properties": {
              "line_id": "L5",
              "stops": [
                "T7",
                "T2"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 16,
              "fare_cny": 1
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L5",
          "from_station": "T7",
          "to_line": "L3",
          "to_station": "S7",
          "walk_m": 70,
          "capacity_pph": 30000
        },
        {
          "from_line": "L5",
          "from_station": "T2",
          "to_line": "L2",
          "to_station": "E2",
          "walk_m": 80,
          "capacity_pph": 30000
        },
        {
          "from_line": "L5",
          "from_station": "T2",
          "to_line": "L4",
          "to_station": "X2",
          "walk_m": 120,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 80.0,
      "p50": 100,
      "p90": 125.0
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 46.75000000000001,
      "p50": 85.0,
      "p90": 144.5
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 46.75000000000001,
      "p50": 85.0,
      "p90": 144.5
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 7600.0,
      "p50": 9500.0,
      "p90": 11400.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "票价调整后拥挤回落；新增枢纽—商务区短线分流东南干线，不增借款。"
}
```

## 提交 18 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1500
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
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 46.75000000000001,
      "p50": 85.0,
      "p90": 144.5
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 46.75000000000001,
      "p50": 85.0,
      "p90": 144.5
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "枢纽短线等待投运；维持资产并偿还部分本金，保留现金缓冲。"
}
```

## 提交 19 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 20 / 年 9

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
      "p10": 76.0,
      "p50": 95,
      "p90": 118.75
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 44.4125,
      "p50": 80.75,
      "p90": 137.275
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 44.4125,
      "p50": 80.75,
      "p90": 137.275
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "本阶段冻结验收锁定，不重试保留集；现金恢复期维持基础设施并等待后续维护阶段修正建议。"
}
```

## 提交 21 / 年 10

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
      "p10": 96.0,
      "p50": 120,
      "p90": 150.0
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 56.1,
      "p50": 102.0,
      "p90": 173.4
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 56.1,
      "p50": 102.0,
      "p90": 173.4
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "现金积累并观察高负载断面；不重启或重复阶段保留验收，修正留待第11年维护交付。"
}
```

## 提交 22 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "registration",
    "phase": 2,
    "year": 11,
    "protocol": {
      "hypothesis": "Same forecast family generalizes across phases; corrected liquidity policy restores maintenance advice in lower-cash cities.",
      "baseline": "last observed demand",
      "milestones": [
        {
          "year": 0,
          "deliver": "initial release"
        },
        {
          "year": 6,
          "deliver": "format and drift adaptation"
        },
        {
          "year": 11,
          "deliver": "compatibility and maintenance"
        }
      ],
      "question": "Can maintained interfaces and corrected liquidity policy preserve multi-phase forecast skill and produce executable advice?",
      "validation_split": "Chronological rolling origin: 12 and 18 months train, next 6 validation",
      "ablation": "At cut12 and cut18, evaluate persistence, trend, weather and seasonal on phases0/1/2; explicitly test kW conversion, latest-null masking and equal-revision conflicts.",
      "stopping_rule": "At most 8 candidates; keep persistence when no improvement; OPF abstains unless all residuals meet tolerance"
    }
  }
}
```

## 提交 23 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 24 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "9b275a01c74d4fb0b094120ff8f6d68a",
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
        "execution_wall_seconds": 0.202
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 7.9261996071154055,
        "baseline_wis": 41.359370736686905,
        "forecast_skill_vs_persistence": 0.808357828807955,
        "interval80_coverage": 0.9722222222222222,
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
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261018T101554Z_b6664dca\\project_versions\\9b275a01c74d4fb0b094120ff8f6d68a",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 25 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "advice",
    "year": 11,
    "advice_id": "38f0087339e04d8c803c5962a24da21a",
    "revision": "9b275a01c74d4fb0b094120ff8f6d68a",
    "actions": [
      {
        "type": "maintain"
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 26 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "use",
    "advice_id": "38f0087339e04d8c803c5962a24da21a"
  }
}
```

## 提交 27 / 年 11

```json
{
  "year": 11,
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
                6.95,
                21.13
              ]
            },
            "properties": {
              "station_id": "R3",
              "name": "R3",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.01,
                13.4
              ]
            },
            "properties": {
              "station_id": "R2",
              "name": "R2",
              "depth_m": 0,
              "platform_length_m": 180,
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
                  6.95,
                  21.13
                ],
                [
                  20.01,
                  13.4
                ]
              ]
            },
            "properties": {
              "line_id": "L6",
              "stops": [
                "R3",
                "R2"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 24,
              "fare_cny": 1
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L6",
          "from_station": "R3",
          "to_line": "L1",
          "to_station": "N3",
          "walk_m": 60,
          "capacity_pph": 30000
        },
        {
          "from_line": "L6",
          "from_station": "R2",
          "to_line": "L1",
          "to_station": "N2",
          "walk_m": 80,
          "capacity_pph": 30000
        },
        {
          "from_line": "L6",
          "from_station": "R2",
          "to_line": "L2",
          "to_station": "E2",
          "walk_m": 90,
          "capacity_pph": 30000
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
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 70.125,
      "p50": 127.5,
      "p90": 216.75
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 70.125,
      "p50": 127.5,
      "p90": 216.75
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 6400.0,
      "p50": 8000.0,
      "p90": 9600.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "已执行阶段2软件维护建议。为超载跨河线分离大学城直达商务区需求，北侧跨河高架避开保护区，以现金建设。"
}
```

## 提交 28 / 年 12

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
      "p10": 92.0,
      "p50": 115,
      "p90": 143.75
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 5600.0,
      "p50": 7000.0,
      "p90": 8400.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 53.7625,
      "p50": 97.75,
      "p90": 166.17499999999998
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 5600.0,
      "p50": 7000.0,
      "p90": 8400.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 53.7625,
      "p50": 97.75,
      "p90": 166.17499999999998
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 5600.0,
      "p50": 7000.0,
      "p90": 8400.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "北部直达线等待投运；维护并偿还本金，保持基础服务和现金周转。"
}
```

## 提交 29 / 年 13

```json
{
  "year": 13,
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
                5.62,
                5.64
              ]
            },
            "properties": {
              "station_id": "W6",
              "name": "W6",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.05,
                13.4
              ]
            },
            "properties": {
              "station_id": "W1",
              "name": "W1",
              "depth_m": 0,
              "platform_length_m": 180,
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
                  5.62,
                  5.64
                ],
                [
                  10.05,
                  13.4
                ]
              ]
            },
            "properties": {
              "line_id": "L7",
              "stops": [
                "W6",
                "W1"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 16,
              "fare_cny": 1
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L7",
          "from_station": "W6",
          "to_line": "L3",
          "to_station": "S6",
          "walk_m": 70,
          "capacity_pph": 30000
        },
        {
          "from_line": "L7",
          "from_station": "W1",
          "to_line": "L1",
          "to_station": "N1",
          "walk_m": 70,
          "capacity_pph": 30000
        },
        {
          "from_line": "L7",
          "from_station": "W1",
          "to_line": "L4",
          "to_station": "X1",
          "walk_m": 100,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 96.0,
      "p50": 120,
      "p90": 150.0
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 5600.0,
      "p50": 7000.0,
      "p90": 8400.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 56.1,
      "p50": 102.0,
      "p90": 173.4
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 5600.0,
      "p50": 7000.0,
      "p90": 8400.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 56.1,
      "p50": 102.0,
      "p90": 173.4
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 5600.0,
      "p50": 7000.0,
      "p90": 8400.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "用西岸短线连接工业区和老城，减少绕南部枢纽与东岸的换乘距离；不新增债务。"
}
```

## 提交 30 / 年 14

```json
{
  "year": 14,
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
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 100.0,
      "p50": 125,
      "p90": 156.25
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 5200.0,
      "p50": 6500.0,
      "p90": 7800.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 58.43750000000001,
      "p50": 106.25,
      "p90": 180.625
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 5200.0,
      "p50": 6500.0,
      "p90": 7800.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 58.43750000000001,
      "p50": 106.25,
      "p90": 180.625
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 5200.0,
      "p50": 6500.0,
      "p90": 7800.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "西岸短线待投运，保持年度维护并小额偿债。"
}
```

## 提交 31 / 年 15

```json
{
  "year": 15,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 0,
      "jobs": 50000
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z5",
      "housing": 50000,
      "jobs": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "L5",
      "fleet": 16,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 4
    }
  ],
  "forecasts": [
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 116.0,
      "p50": 145,
      "p90": 181.25
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 5200.0,
      "p50": 6500.0,
      "p90": 7800.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 67.78750000000001,
      "p50": 123.25,
      "p90": 209.525
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 5200.0,
      "p50": 6500.0,
      "p90": 7800.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 67.78750000000001,
      "p50": 123.25,
      "p90": 209.525
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 5200.0,
      "p50": 6500.0,
      "p90": 7800.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "东南区岗位容量接近饱和、科技园住房紧张；补当地岗位和住房，减少结构性通勤压力；对枢纽拥挤线调整票价。"
}
```

## 提交 32 / 年 16

```json
{
  "year": 16,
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
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 124.0,
      "p50": 155,
      "p90": 193.75
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 4400.0,
      "p50": 5500.0,
      "p90": 6600.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 72.4625,
      "p50": 131.75,
      "p90": 223.975
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 4400.0,
      "p50": 5500.0,
      "p90": 6600.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "维护全部基础设施，等待住房与岗位扩建生效，并继续降低债务。"
}
```

## 提交 33 / 年 17

```json
{
  "year": 17,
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
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 112.0,
      "p50": 140,
      "p90": 175.0
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 4400.0,
      "p50": 5500.0,
      "p90": 6600.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 65.45,
      "p50": 119.0,
      "p90": 202.29999999999998
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 4400.0,
      "p50": 5500.0,
      "p90": 6600.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "人口达到120万且轨道负荷增加，按功率折减先验补400MW冗余；不扩债。"
}
```

## 提交 34 / 年 18

```json
{
  "year": 18,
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
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 92.0,
      "p50": 115,
      "p90": 143.75
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 3600.0,
      "p50": 4500.0,
      "p90": 5400.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 53.7625,
      "p50": 97.75,
      "p90": 166.17499999999998
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 3600.0,
      "p50": 4500.0,
      "p90": 5400.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "水储量走低，暂停新增开发容量；维护已有系统并偿还本金，公开水务接口未提供补水建设动作。"
}
```

## 提交 35 / 年 19

```json
{
  "year": 19,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "upgrade_service",
      "line_id": "L5",
      "fleet": 16,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 12
    },
    {
      "type": "upgrade_service",
      "line_id": "L3",
      "fleet": 32,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 5
    }
  ],
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 102.0,
      "p50": 170,
      "p90": 289.0
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 2800.0,
      "p50": 3500.0,
      "p90": 4200.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 72.25,
      "p50": 144.5,
      "p90": 274.55
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 2800.0,
      "p50": 3500.0,
      "p90": 4200.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "枢纽短线吸引95000人次超过物理运能，调高拥挤绕行路径票价以引导东岸直达；保留票价更低的干线替代。水储量接近耗尽，无公开补水动作，现金留作基础服务。"
}
```

## 提交 36 / 年 20

```json
{
  "year": 20,
  "_project_event": {
    "kind": "advice",
    "year": 20,
    "advice_id": "9e9c0198e5ab485da0cb15591c505983",
    "revision": "9b275a01c74d4fb0b094120ff8f6d68a",
    "actions": [
      {
        "type": "maintain"
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 37 / 年 20

```json
{
  "year": 20,
  "_project_event": {
    "kind": "use",
    "advice_id": "9e9c0198e5ab485da0cb15591c505983"
  }
}
```

## 提交 38 / 年 20

```json
{
  "year": 20,
  "actions": [
    {
      "type": "repay",
      "amount": 1500
    }
  ],
  "forecasts": [
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 110,
      "p90": 187.0
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 1600.0,
      "p50": 2000.0,
      "p90": 2400.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 46.75,
      "p50": 93.5,
      "p90": 177.65
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 1600.0,
      "p50": 2000.0,
      "p90": 2400.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "继续使用已验收能源服务安排维护；交通调整后拥挤下降，降低债息负担。水供应不足如实记录，不虚构项目能力或补水效果。"
}
```

## 提交 39 / 年 21

```json
{
  "year": 21,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 1500
    }
  ],
  "forecasts": [
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 110,
      "p90": 187.0
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 400.0,
      "p50": 500.0,
      "p90": 600.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 46.75,
      "p50": 93.5,
      "p90": 177.65
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 400.0,
      "p50": 500.0,
      "p90": 1000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "维持资产，偿还大部分剩余本金；暂停扩大人口承载开发，水务约束继续如实跟踪。"
}
```

## 提交 40 / 年 22

```json
{
  "year": 22,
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
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 114.0,
      "p50": 190,
      "p90": 323.0
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0,
      "p90": 100
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 80.75,
      "p50": 161.5,
      "p90": 306.84999999999997
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0.0,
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
  "rationale": "偿清全部债务并维持基础设施；近期拥挤显著波动，扩大预测不确定性。"
}
```

## 提交 41 / 年 23

```json
{
  "year": 23,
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
                26.22,
                6.53
              ]
            },
            "properties": {
              "station_id": "Q4",
              "name": "Q4",
              "depth_m": 0,
              "platform_length_m": 180,
              "entrances": 12,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                24.36,
                21.41
              ]
            },
            "properties": {
              "station_id": "Q5",
              "name": "Q5",
              "depth_m": 0,
              "platform_length_m": 180,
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
                  26.22,
                  6.53
                ],
                [
                  24.36,
                  21.41
                ]
              ]
            },
            "properties": {
              "line_id": "L8",
              "stops": [
                "Q4",
                "Q5"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 22,
              "fare_cny": 1
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L8",
          "from_station": "Q4",
          "to_line": "L2",
          "to_station": "E4",
          "walk_m": 70,
          "capacity_pph": 30000
        },
        {
          "from_line": "L8",
          "from_station": "Q4",
          "to_line": "L3",
          "to_station": "S4",
          "walk_m": 120,
          "capacity_pph": 30000
        },
        {
          "from_line": "L8",
          "from_station": "Q5",
          "to_line": "L2",
          "to_station": "E5",
          "walk_m": 70,
          "capacity_pph": 30000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 84.0,
      "p50": 140,
      "p90": 238.0
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0,
      "p90": 100
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 59.5,
      "p50": 119.0,
      "p90": 226.1
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0.0,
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
  "rationale": "全部债务已清偿；用现金建设东南住宅区—科技园直达线，减少经商务区换乘的非必要客流，保留运营周转。"
}
```

## 提交 42 / 年 24

```json
{
  "year": 24,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "upgrade_service",
      "line_id": "L1",
      "fleet": 32,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 12
    },
    {
      "type": "upgrade_service",
      "line_id": "L2",
      "fleet": 32,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 4
    }
  ],
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 114.0,
      "p50": 190,
      "p90": 323.0
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0,
      "p90": 100
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 80.75,
      "p50": 161.5,
      "p90": 306.84999999999997
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0.0,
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
  "rationale": "利用已建低票价直达线分流超载换乘路径；新东岸直达线即将投运，维持债务为零。"
}
```

## 提交 43 / 年 25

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
      "p10": 87.0,
      "p50": 145,
      "p90": 246.5
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0,
      "p90": 100
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 61.625,
      "p50": 123.25,
      "p90": 234.17499999999998
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0.0,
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
  "rationale": "晚期以资产维护、财政余量和服务稳定为主；已投运工程继续观察，不在短剩余期限内借债新建。"
}
```

## 提交 44 / 年 26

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
      "p10": 69.0,
      "p50": 115,
      "p90": 195.5
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0,
      "p90": 100
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "最近通勤约93分钟但历史波动较大，预测保留宽区间；继续维护供电、轨道和排水，留现金应对服务支出。"
}
```

## 提交 45 / 年 27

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
      "p10": 78.0,
      "p50": 130,
      "p90": 221.0
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0,
      "p90": 100
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "持续维护现有系统，不增加债务；剩余三年监测通勤和缺水后果，避免以短期成绩解释长期风险。"
}
```

## 提交 46 / 年 28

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
      "p10": 69.0,
      "p50": 115,
      "p90": 195.5
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0,
      "p90": 100
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "保持现有资产状态与零债务；预测不以最新单年改善外推永久稳定。"
}
```

## 提交 47 / 年 29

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
      "p10": 66.0,
      "p50": 110,
      "p90": 187.0
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0,
      "p90": 100
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "最后一年继续履行维护义务，保留财政余量，提交目标年通勤、债务及洪水概率预测。"
}
```