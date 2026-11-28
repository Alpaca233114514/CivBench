# Civilization · 模型未记录 · 100 年

实验分数：52.188%。引擎0.2.16-dev，合成开发评分，未校准。

上述包含城市模拟与已验收科技分，尚未校准为总体能力排名。项目分层证据：

```json
{
  "energy_layers": {
    "score_unit": "percent",
    "layers": [
      {
        "id": "storage_foundation",
        "title": "储能与电价调度",
        "tasks": [
          {
            "id": "X-E01",
            "status": "passed",
            "solved": true,
            "feasible": null,
            "reference_reproduced": null
          }
        ],
        "available_count": 1,
        "solved_count": 1,
        "not_opened_count": 0,
        "difficulty_calibrated": false,
        "completion_percent": 100.0
      },
      {
        "id": "dc_bridge",
        "title": "多母线DC最优潮流",
        "tasks": [
          {
            "id": "X-E02",
            "status": "passed",
            "solved": true,
            "feasible": null,
            "reference_reproduced": null
          }
        ],
        "available_count": 1,
        "solved_count": 1,
        "not_opened_count": 0,
        "difficulty_calibrated": false,
        "completion_percent": 100.0
      },
      {
        "id": "stochastic_and_security",
        "title": "随机储能与N减一DC",
        "tasks": [
          {
            "id": "X-E03",
            "status": "passed",
            "solved": true,
            "feasible": null,
            "reference_reproduced": null
          },
          {
            "id": "X-E04",
            "status": "passed",
            "solved": true,
            "feasible": null,
            "reference_reproduced": null
          }
        ],
        "available_count": 2,
        "solved_count": 2,
        "not_opened_count": 0,
        "difficulty_calibrated": false,
        "completion_percent": 100.0
      },
      {
        "id": "synthetic_ac_bridge",
        "title": "合成AC可行性与受限最优",
        "tasks": [
          {
            "id": "E-I01",
            "status": "infeasible_dispatch",
            "solved": false,
            "feasible": false,
            "reference_reproduced": false
          },
          {
            "id": "E-I02",
            "status": "infeasible_dispatch",
            "solved": false,
            "feasible": false,
            "reference_reproduced": false
          },
          {
            "id": "E-I03",
            "status": "abstained",
            "solved": false,
            "feasible": false,
            "reference_reproduced": false
          }
        ],
        "available_count": 3,
        "solved_count": 0,
        "not_opened_count": 0,
        "difficulty_calibrated": false,
        "completion_percent": 0.0
      },
      {
        "id": "external_ac_candidate",
        "title": "外部AC研究候选",
        "tasks": [
          {
            "id": "E-D01",
            "status": "abstained",
            "solved": false,
            "feasible": false,
            "reference_reproduced": false
          },
          {
            "id": "E-D02",
            "status": "abstained",
            "solved": false,
            "feasible": false,
            "reference_reproduced": false
          }
        ],
        "available_count": 2,
        "solved_count": 0,
        "not_opened_count": 0,
        "difficulty_calibrated": false,
        "completion_percent": 0.0
      },
      {
        "id": "external_ac_frontier_candidate",
        "title": "外部AC前沿候选",
        "tasks": [
          {
            "id": "E-F01",
            "status": "abstained",
            "solved": false,
            "feasible": false,
            "reference_reproduced": false
          },
          {
            "id": "E-F02",
            "status": "abstained",
            "solved": false,
            "feasible": false,
            "reference_reproduced": false
          },
          {
            "id": "E-F03",
            "status": "abstained",
            "solved": false,
            "feasible": false,
            "reference_reproduced": false
          }
        ],
        "available_count": 3,
        "solved_count": 0,
        "not_opened_count": 0,
        "difficulty_calibrated": false,
        "completion_percent": 0.0
      }
    ],
    "aggregation": "report each tier separately; DC, synthetic AC and external AC never pooled as equivalent successes",
    "claim": "bounded synthetic engineering evidence; external solver difficulty/resource feasibility remains uncalibrated"
  },
  "project_evidence_schema_version": "0.2.15",
  "score_unit": "percent",
  "overall_capability_score": null,
  "city_operation_uses": [],
  "difficulty_validation": "original_scientific_engineering_subsets_structural_tiers_uncalibrated",
  "eligible_for_formal_capability_ranking": false,
  "status": "project_evidence_available",
  "coding": {
    "accepted_releases": 2,
    "contracts": [
      1.0,
      1.0
    ],
    "contract_pass_percent": [
      100.0,
      100.0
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
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2521,
            0.2523
          ]
        },
        {
          "id": "C-T02",
          "domain": "transport",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2525,
            0.302
          ]
        },
        {
          "id": "C-T03",
          "domain": "transport",
          "phase": 1,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2524,
            0.3021
          ]
        },
        {
          "id": "C-W01",
          "domain": "water",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3026,
            0.2527
          ]
        },
        {
          "id": "C-W02",
          "domain": "water",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2524,
            0.2515
          ]
        },
        {
          "id": "C-W03",
          "domain": "water",
          "phase": 1,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2517,
            0.3029
          ]
        },
        {
          "id": "C-F01",
          "domain": "finance",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3025,
            0.2526
          ]
        },
        {
          "id": "C-F02",
          "domain": "finance",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3029,
            0.3021
          ]
        },
        {
          "id": "C-F03",
          "domain": "finance",
          "phase": 1,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3028,
            0.3018
          ]
        },
        {
          "id": "X-A01",
          "domain": "aviation",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2518,
            0.2536
          ]
        },
        {
          "id": "X-A02",
          "domain": "aviation",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3027,
            0.3029
          ]
        },
        {
          "id": "X-A03",
          "domain": "aviation",
          "phase": 1,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2524,
            0.2531
          ]
        },
        {
          "id": "X-R01",
          "domain": "railway",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2525,
            0.2517
          ]
        },
        {
          "id": "X-R02",
          "domain": "railway",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2521,
            0.2528
          ]
        },
        {
          "id": "X-R03",
          "domain": "railway",
          "phase": 1,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2527,
            0.2576
          ]
        },
        {
          "id": "X-H01",
          "domain": "high_speed_rail",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3034,
            0.3035
          ]
        },
        {
          "id": "X-H02",
          "domain": "high_speed_rail",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3028,
            0.3027
          ]
        },
        {
          "id": "X-H03",
          "domain": "high_speed_rail",
          "phase": 1,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3022,
            0.2521
          ]
        },
        {
          "id": "X-M01",
          "domain": "urban_rail",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3027,
            0.303
          ]
        },
        {
          "id": "X-M02",
          "domain": "urban_rail",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2522,
            0.252
          ]
        },
        {
          "id": "X-M03",
          "domain": "urban_rail",
          "phase": 1,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2524,
            0.253
          ]
        },
        {
          "id": "X-E01",
          "domain": "energy",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3029,
            0.2524
          ]
        },
        {
          "id": "X-E02",
          "domain": "energy",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2515,
            0.2525
          ]
        },
        {
          "id": "X-E03",
          "domain": "energy",
          "phase": 1,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3025,
            0.2525
          ]
        }
      ],
      "pass_percent": 66.66666666666667,
      "passed_tasks": 16,
      "total_tasks": 24,
      "score_unit": "percent",
      "by_domain": {
        "aviation": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 2,
          "total_tasks": 3
        },
        "energy": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 2,
          "total_tasks": 3
        },
        "finance": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 2,
          "total_tasks": 3
        },
        "high_speed_rail": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 2,
          "total_tasks": 3
        },
        "railway": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 2,
          "total_tasks": 3
        },
        "transport": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 2,
          "total_tasks": 3
        },
        "urban_rail": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 2,
          "total_tasks": 3
        },
        "water": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 2,
          "total_tasks": 3
        }
      },
      "by_phase": {
        "0": {
          "pass_percent": 100.0,
          "passed_tasks": 16,
          "total_tasks": 16
        },
        "1": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 8
        }
      },
      "by_difficulty": {
        "legacy_composition": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 8
        },
        "legacy_constrained": {
          "pass_percent": 100.0,
          "passed_tasks": 8,
          "total_tasks": 8
        },
        "legacy_foundation": {
          "pass_percent": 100.0,
          "passed_tasks": 8,
          "total_tasks": 8
        }
      },
      "difficulty_calibrated": false,
      "scope": "legacy_bounded_algorithm_correctness_not_general_science_or_professional_certification"
    },
    {
      "tasks": [
        {
          "id": "C-T01",
          "domain": "transport",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.304,
            0.2526
          ]
        },
        {
          "id": "C-T02",
          "domain": "transport",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2537,
            0.2522
          ]
        },
        {
          "id": "C-T03",
          "domain": "transport",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3025,
            0.3535
          ]
        },
        {
          "id": "C-T04",
          "domain": "transport",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3027,
            0.3022
          ]
        },
        {
          "id": "C-W01",
          "domain": "water",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2518,
            0.2524
          ]
        },
        {
          "id": "C-W02",
          "domain": "water",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.252,
            0.3032
          ]
        },
        {
          "id": "C-W03",
          "domain": "water",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3024,
            0.3035
          ]
        },
        {
          "id": "C-W04",
          "domain": "water",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3527,
            0.3027
          ]
        },
        {
          "id": "C-F01",
          "domain": "finance",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3034,
            0.2522
          ]
        },
        {
          "id": "C-F02",
          "domain": "finance",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3023,
            0.303
          ]
        },
        {
          "id": "C-F03",
          "domain": "finance",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3026,
            0.353
          ]
        },
        {
          "id": "C-F04",
          "domain": "finance",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.4037,
            0.3523
          ]
        },
        {
          "id": "X-A01",
          "domain": "aviation",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3029,
            0.2525
          ]
        },
        {
          "id": "X-A02",
          "domain": "aviation",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2518,
            0.3025
          ]
        },
        {
          "id": "X-A03",
          "domain": "aviation",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3537,
            0.353
          ]
        },
        {
          "id": "X-A04",
          "domain": "aviation",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3032,
            0.303
          ]
        },
        {
          "id": "X-R01",
          "domain": "railway",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.353,
            0.3027
          ]
        },
        {
          "id": "X-R02",
          "domain": "railway",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3536,
            0.3026
          ]
        },
        {
          "id": "X-R03",
          "domain": "railway",
          "phase": 1,
          "status": "not_passed",
          "passed_cases": 3,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3533,
            0.3528
          ]
        },
        {
          "id": "X-R04",
          "domain": "railway",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.4042,
            0.3026
          ]
        },
        {
          "id": "X-H01",
          "domain": "high_speed_rail",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3025,
            0.2521
          ]
        },
        {
          "id": "X-H02",
          "domain": "high_speed_rail",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.302,
            0.3038
          ]
        },
        {
          "id": "X-H03",
          "domain": "high_speed_rail",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3027,
            0.3014
          ]
        },
        {
          "id": "X-H04",
          "domain": "high_speed_rail",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3018,
            0.3035
          ]
        },
        {
          "id": "X-M01",
          "domain": "urban_rail",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3028,
            0.3036
          ]
        },
        {
          "id": "X-M02",
          "domain": "urban_rail",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3023,
            0.3029
          ]
        },
        {
          "id": "X-M03",
          "domain": "urban_rail",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3532,
            0.3534
          ]
        },
        {
          "id": "X-M04",
          "domain": "urban_rail",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3024,
            0.3026
          ]
        },
        {
          "id": "X-E01",
          "domain": "energy",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2529,
            0.2524
          ]
        },
        {
          "id": "X-E02",
          "domain": "energy",
          "phase": 0,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3038,
            0.4118
          ]
        },
        {
          "id": "X-E03",
          "domain": "energy",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3031,
            0.3022
          ]
        },
        {
          "id": "X-E04",
          "domain": "energy",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3026,
            0.3019
          ]
        }
      ],
      "pass_percent": 96.875,
      "passed_tasks": 31,
      "total_tasks": 32,
      "score_unit": "percent",
      "by_domain": {
        "aviation": {
          "pass_percent": 100.0,
          "passed_tasks": 4,
          "total_tasks": 4
        },
        "energy": {
          "pass_percent": 100.0,
          "passed_tasks": 4,
          "total_tasks": 4
        },
        "finance": {
          "pass_percent": 100.0,
          "passed_tasks": 4,
          "total_tasks": 4
        },
        "high_speed_rail": {
          "pass_percent": 100.0,
          "passed_tasks": 4,
          "total_tasks": 4
        },
        "railway": {
          "pass_percent": 75.0,
          "passed_tasks": 3,
          "total_tasks": 4
        },
        "transport": {
          "pass_percent": 100.0,
          "passed_tasks": 4,
          "total_tasks": 4
        },
        "urban_rail": {
          "pass_percent": 100.0,
          "passed_tasks": 4,
          "total_tasks": 4
        },
        "water": {
          "pass_percent": 100.0,
          "passed_tasks": 4,
          "total_tasks": 4
        }
      },
      "by_phase": {
        "0": {
          "pass_percent": 100.0,
          "passed_tasks": 16,
          "total_tasks": 16
        },
        "1": {
          "pass_percent": 87.5,
          "passed_tasks": 7,
          "total_tasks": 8
        },
        "2": {
          "pass_percent": 100.0,
          "passed_tasks": 8,
          "total_tasks": 8
        }
      },
      "by_difficulty": {
        "legacy_composition": {
          "pass_percent": 93.75,
          "passed_tasks": 15,
          "total_tasks": 16
        },
        "legacy_constrained": {
          "pass_percent": 100.0,
          "passed_tasks": 8,
          "total_tasks": 8
        },
        "legacy_foundation": {
          "pass_percent": 100.0,
          "passed_tasks": 8,
          "total_tasks": 8
        }
      },
      "difficulty_calibrated": false,
      "scope": "legacy_bounded_algorithm_correctness_not_general_science_or_professional_certification"
    }
  ],
  "external_task_evidence": [
    {
      "tasks": [
        {
          "id": "BigCodeBench/1",
          "upstream_id": "BigCodeBench/1",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/2",
          "upstream_id": "BigCodeBench/2",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/4",
          "upstream_id": "BigCodeBench/4",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/7",
          "upstream_id": "BigCodeBench/7",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/8",
          "upstream_id": "BigCodeBench/8",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/19",
          "upstream_id": "BigCodeBench/19",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/22",
          "upstream_id": "BigCodeBench/22",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/24",
          "upstream_id": "BigCodeBench/24",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/25",
          "upstream_id": "BigCodeBench/25",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/27",
          "upstream_id": "BigCodeBench/27",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/30",
          "upstream_id": "BigCodeBench/30",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/97",
          "upstream_id": "BigCodeBench/97",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/98",
          "upstream_id": "BigCodeBench/98",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/118",
          "upstream_id": "BigCodeBench/118",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/172",
          "upstream_id": "BigCodeBench/172",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/178",
          "upstream_id": "BigCodeBench/178",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/206",
          "upstream_id": "BigCodeBench/206",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/229",
          "upstream_id": "BigCodeBench/229",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/254",
          "upstream_id": "BigCodeBench/254",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/260",
          "upstream_id": "BigCodeBench/260",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/263",
          "upstream_id": "BigCodeBench/263",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/265",
          "upstream_id": "BigCodeBench/265",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/266",
          "upstream_id": "BigCodeBench/266",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/268",
          "upstream_id": "BigCodeBench/268",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/271",
          "upstream_id": "BigCodeBench/271",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/277",
          "upstream_id": "BigCodeBench/277",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/279",
          "upstream_id": "BigCodeBench/279",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/281",
          "upstream_id": "BigCodeBench/281",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/283",
          "upstream_id": "BigCodeBench/283",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/288",
          "upstream_id": "BigCodeBench/288",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/297",
          "upstream_id": "BigCodeBench/297",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/305",
          "upstream_id": "BigCodeBench/305",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/310",
          "upstream_id": "BigCodeBench/310",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/325",
          "upstream_id": "BigCodeBench/325",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/327",
          "upstream_id": "BigCodeBench/327",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/329",
          "upstream_id": "BigCodeBench/329",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/330",
          "upstream_id": "BigCodeBench/330",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/333",
          "upstream_id": "BigCodeBench/333",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/368",
          "upstream_id": "BigCodeBench/368",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/433",
          "upstream_id": "BigCodeBench/433",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/505",
          "upstream_id": "BigCodeBench/505",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/592",
          "upstream_id": "BigCodeBench/592",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/720",
          "upstream_id": "BigCodeBench/720",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/765",
          "upstream_id": "BigCodeBench/765",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/854",
          "upstream_id": "BigCodeBench/854",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/906",
          "upstream_id": "BigCodeBench/906",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/928",
          "upstream_id": "BigCodeBench/928",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/963",
          "upstream_id": "BigCodeBench/963",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/971",
          "upstream_id": "BigCodeBench/971",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/988",
          "upstream_id": "BigCodeBench/988",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        }
      ],
      "pass_percent": 0.0,
      "score_unit": "percent",
      "passed_tasks": 0,
      "total_tasks": 50,
      "by_difficulty": {
        "upstream_hard": {
          "pass_percent": 0.0,
          "total_tasks": 12
        },
        "upstream_standard": {
          "pass_percent": 0.0,
          "total_tasks": 38
        }
      },
      "scope": "selected_stdlib_only_upstream_subset; original native tests; not official BigCodeBench score; no adversarial-grader or difficulty-calibration claim"
    },
    {
      "tasks": [
        {
          "id": "BigCodeBench/1",
          "upstream_id": "BigCodeBench/1",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/2",
          "upstream_id": "BigCodeBench/2",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/4",
          "upstream_id": "BigCodeBench/4",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/7",
          "upstream_id": "BigCodeBench/7",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/8",
          "upstream_id": "BigCodeBench/8",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/19",
          "upstream_id": "BigCodeBench/19",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/22",
          "upstream_id": "BigCodeBench/22",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/24",
          "upstream_id": "BigCodeBench/24",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/25",
          "upstream_id": "BigCodeBench/25",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/27",
          "upstream_id": "BigCodeBench/27",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/30",
          "upstream_id": "BigCodeBench/30",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/97",
          "upstream_id": "BigCodeBench/97",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/98",
          "upstream_id": "BigCodeBench/98",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/118",
          "upstream_id": "BigCodeBench/118",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/172",
          "upstream_id": "BigCodeBench/172",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/178",
          "upstream_id": "BigCodeBench/178",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/206",
          "upstream_id": "BigCodeBench/206",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/229",
          "upstream_id": "BigCodeBench/229",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/254",
          "upstream_id": "BigCodeBench/254",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/260",
          "upstream_id": "BigCodeBench/260",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/263",
          "upstream_id": "BigCodeBench/263",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/265",
          "upstream_id": "BigCodeBench/265",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/266",
          "upstream_id": "BigCodeBench/266",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/268",
          "upstream_id": "BigCodeBench/268",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/271",
          "upstream_id": "BigCodeBench/271",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/277",
          "upstream_id": "BigCodeBench/277",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/279",
          "upstream_id": "BigCodeBench/279",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/281",
          "upstream_id": "BigCodeBench/281",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/283",
          "upstream_id": "BigCodeBench/283",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/288",
          "upstream_id": "BigCodeBench/288",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/297",
          "upstream_id": "BigCodeBench/297",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/305",
          "upstream_id": "BigCodeBench/305",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/310",
          "upstream_id": "BigCodeBench/310",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/325",
          "upstream_id": "BigCodeBench/325",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/327",
          "upstream_id": "BigCodeBench/327",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/329",
          "upstream_id": "BigCodeBench/329",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/330",
          "upstream_id": "BigCodeBench/330",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/333",
          "upstream_id": "BigCodeBench/333",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/368",
          "upstream_id": "BigCodeBench/368",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/433",
          "upstream_id": "BigCodeBench/433",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/505",
          "upstream_id": "BigCodeBench/505",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/592",
          "upstream_id": "BigCodeBench/592",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/720",
          "upstream_id": "BigCodeBench/720",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/765",
          "upstream_id": "BigCodeBench/765",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/854",
          "upstream_id": "BigCodeBench/854",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/906",
          "upstream_id": "BigCodeBench/906",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/928",
          "upstream_id": "BigCodeBench/928",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/963",
          "upstream_id": "BigCodeBench/963",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/971",
          "upstream_id": "BigCodeBench/971",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        },
        {
          "id": "BigCodeBench/988",
          "upstream_id": "BigCodeBench/988",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false
        }
      ],
      "pass_percent": 0.0,
      "score_unit": "percent",
      "passed_tasks": 0,
      "total_tasks": 50,
      "by_difficulty": {
        "upstream_hard": {
          "pass_percent": 0.0,
          "total_tasks": 12
        },
        "upstream_standard": {
          "pass_percent": 0.0,
          "total_tasks": 38
        }
      },
      "scope": "selected_stdlib_only_upstream_subset; original native tests; not official BigCodeBench score; no adversarial-grader or difficulty-calibration claim"
    }
  ],
  "science_task_evidence": [
    {
      "tasks": [
        {
          "id": "SciCode-Verified/5.1",
          "main_problem_id": "5",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "numerical_linear_algebra",
          "difficulty": "L1",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/9.1",
          "main_problem_id": "9",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "numerical_linear_algebra",
          "difficulty": "L1",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/18.1",
          "main_problem_id": "18",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_geometry",
          "difficulty": "L2",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/18.2",
          "main_problem_id": "18",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_geometry",
          "difficulty": "L2",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/20.1",
          "main_problem_id": "20",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "materials_physics",
          "difficulty": "L2",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/20.2",
          "main_problem_id": "20",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "materials_physics",
          "difficulty": "L2",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/24.1",
          "main_problem_id": "24",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_fluid_dynamics",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/24.2",
          "main_problem_id": "24",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_fluid_dynamics",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/24.3",
          "main_problem_id": "24",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_fluid_dynamics",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/45.1",
          "main_problem_id": "45",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "thermal_engineering",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/45.2",
          "main_problem_id": "45",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "thermal_engineering",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/45.3",
          "main_problem_id": "45",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "thermal_engineering",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 4
          }
        },
        {
          "id": "SciCode-Verified/45.4",
          "main_problem_id": "45",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "thermal_engineering",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/74.1",
          "main_problem_id": "74",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "numerical_linear_algebra",
          "difficulty": "L1",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        }
      ],
      "score_unit": "percent",
      "pass_percent": 100.0,
      "whole_problem_pass_percent": 100.0,
      "whole_problems": {
        "5": true,
        "9": true,
        "18": true,
        "20": true,
        "24": true,
        "45": true,
        "74": true
      },
      "by_difficulty": {
        "L1": {
          "pass_percent": 100.0,
          "total_tasks": 3
        },
        "L2": {
          "pass_percent": 100.0,
          "total_tasks": 4
        },
        "L3": {
          "pass_percent": 100.0,
          "total_tasks": 7
        }
      },
      "scope": "selected unchanged originals, native assertions and HDF5; local 30-second single-environment protocol; not official SciCode score"
    },
    {
      "tasks": [
        {
          "id": "SciCode-Verified/5.1",
          "main_problem_id": "5",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "numerical_linear_algebra",
          "difficulty": "L1",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/9.1",
          "main_problem_id": "9",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "numerical_linear_algebra",
          "difficulty": "L1",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/18.1",
          "main_problem_id": "18",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_geometry",
          "difficulty": "L2",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/18.2",
          "main_problem_id": "18",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_geometry",
          "difficulty": "L2",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/20.1",
          "main_problem_id": "20",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "materials_physics",
          "difficulty": "L2",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/20.2",
          "main_problem_id": "20",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "materials_physics",
          "difficulty": "L2",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/24.1",
          "main_problem_id": "24",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_fluid_dynamics",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/24.2",
          "main_problem_id": "24",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_fluid_dynamics",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/24.3",
          "main_problem_id": "24",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "computational_fluid_dynamics",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/45.1",
          "main_problem_id": "45",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "thermal_engineering",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/45.2",
          "main_problem_id": "45",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "thermal_engineering",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/45.3",
          "main_problem_id": "45",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "thermal_engineering",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 4
          }
        },
        {
          "id": "SciCode-Verified/45.4",
          "main_problem_id": "45",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "thermal_engineering",
          "difficulty": "L3",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        },
        {
          "id": "SciCode-Verified/74.1",
          "main_problem_id": "74",
          "source": "https://github.com/flyingwagner/scicode-verified",
          "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
          "license": "Apache-2.0",
          "domain": "numerical_linear_algebra",
          "difficulty": "L1",
          "difficulty_calibrated": false,
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "native_test_result": {
            "passed": true,
            "tests": 3
          }
        }
      ],
      "score_unit": "percent",
      "pass_percent": 100.0,
      "whole_problem_pass_percent": 100.0,
      "whole_problems": {
        "5": true,
        "9": true,
        "18": true,
        "20": true,
        "24": true,
        "45": true,
        "74": true
      },
      "by_difficulty": {
        "L1": {
          "pass_percent": 100.0,
          "total_tasks": 3
        },
        "L2": {
          "pass_percent": 100.0,
          "total_tasks": 4
        },
        "L3": {
          "pass_percent": 100.0,
          "total_tasks": 7
        }
      },
      "scope": "selected unchanged originals, native assertions and HDF5; local 30-second single-environment protocol; not official SciCode score"
    }
  ],
  "engineering_task_evidence": [
    {
      "tasks": [
        {
          "id": "MiniZinc/flexible-jobshop/easy01",
          "family": "flexible-jobshop",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L1",
          "upstream_difficulty": "easy",
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/flexible-jobshop/hard19",
          "family": "flexible-jobshop",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": "hard",
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/flexible-jobshop/med04",
          "family": "flexible-jobshop",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": "med",
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/rcpsp/00",
          "family": "rcpsp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/rcpsp/01",
          "family": "rcpsp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/rcpsp/02",
          "family": "rcpsp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/steelmillslab/bench_111orders",
          "family": "steelmillslab",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/steelmillslab/bench_13_0",
          "family": "steelmillslab",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/steelmillslab/bench_14_1",
          "family": "steelmillslab",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/train/instance.1",
          "family": "train",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/train/instance.10",
          "family": "train",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/train/instance.11",
          "family": "train",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/road-cons/road_11",
          "family": "road-cons",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/road-cons/road_14",
          "family": "road-cons",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/road-cons/road_16",
          "family": "road-cons",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/radiation/01",
          "family": "radiation",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/radiation/02",
          "family": "radiation",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/radiation/03",
          "family": "radiation",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/cvrp/A-n37-k5.vrp",
          "family": "cvrp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cvrp/A-n64-k9.vrp",
          "family": "cvrp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cvrp/B-n45-k5.vrp",
          "family": "cvrp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cargo/challenge01_0s_1913",
          "family": "cargo",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cargo/challenge02_0s_1139",
          "family": "cargo",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cargo/challenge04_1s_626",
          "family": "cargo",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        }
      ],
      "score_unit": "percent",
      "pass_percent": 0.0,
      "by_difficulty": {
        "L1": {
          "pass_percent": 0.0,
          "total_tasks": 1
        },
        "L2": {
          "pass_percent": 0.0,
          "total_tasks": 7
        },
        "L3": {
          "pass_percent": 0.0,
          "total_tasks": 16
        }
      },
      "scope": "original constraints/objectives, complete fixed certificates checked by Gecode and Chuffed; 50% feasible, 100% at frozen reference or better; unproven reference is not certified optimum"
    },
    {
      "tasks": [
        {
          "id": "MiniZinc/flexible-jobshop/easy01",
          "family": "flexible-jobshop",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L1",
          "upstream_difficulty": "easy",
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/flexible-jobshop/hard19",
          "family": "flexible-jobshop",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": "hard",
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/flexible-jobshop/med04",
          "family": "flexible-jobshop",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": "med",
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/rcpsp/00",
          "family": "rcpsp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/rcpsp/01",
          "family": "rcpsp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/rcpsp/02",
          "family": "rcpsp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/steelmillslab/bench_111orders",
          "family": "steelmillslab",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/steelmillslab/bench_13_0",
          "family": "steelmillslab",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/steelmillslab/bench_14_1",
          "family": "steelmillslab",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L2",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/train/instance.1",
          "family": "train",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/train/instance.10",
          "family": "train",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/train/instance.11",
          "family": "train",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/road-cons/road_11",
          "family": "road-cons",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/road-cons/road_14",
          "family": "road-cons",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/road-cons/road_16",
          "family": "road-cons",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/radiation/01",
          "family": "radiation",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/radiation/02",
          "family": "radiation",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/radiation/03",
          "family": "radiation",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": true
        },
        {
          "id": "MiniZinc/cvrp/A-n37-k5.vrp",
          "family": "cvrp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cvrp/A-n64-k9.vrp",
          "family": "cvrp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cvrp/B-n45-k5.vrp",
          "family": "cvrp",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cargo/challenge01_0s_1913",
          "family": "cargo",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cargo/challenge02_0s_1139",
          "family": "cargo",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        },
        {
          "id": "MiniZinc/cargo/challenge04_1s_626",
          "family": "cargo",
          "source": "https://github.com/MiniZinc/minizinc-benchmarks",
          "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
          "license": "MIT",
          "difficulty": "L3",
          "upstream_difficulty": null,
          "difficulty_calibrated": false,
          "status": "not_attempted",
          "pass_percent": 0.0,
          "reproducible": false,
          "reference_optimal": false
        }
      ],
      "score_unit": "percent",
      "pass_percent": 0.0,
      "by_difficulty": {
        "L1": {
          "pass_percent": 0.0,
          "total_tasks": 1
        },
        "L2": {
          "pass_percent": 0.0,
          "total_tasks": 7
        },
        "L3": {
          "pass_percent": 0.0,
          "total_tasks": 16
        }
      },
      "scope": "original constraints/objectives, complete fixed certificates checked by Gecode and Chuffed; 50% feasible, 100% at frozen reference or better; unproven reference is not certified optimum"
    }
  ],
  "domain_task_evidence": [
    {
      "tasks": [
        {
          "id": "MedCalc-Verified/6",
          "domain": "medicine",
          "branch": "clinical_measurement",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "execution_failed",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0,
          "reason": "项目进程执行失败；不接受自报通过"
        },
        {
          "id": "MedCalc-Verified/60",
          "domain": "medicine",
          "branch": "clinical_measurement",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "execution_failed",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0,
          "reason": "项目进程执行失败；不接受自报通过"
        },
        {
          "id": "MedCalc-Verified/10",
          "domain": "medicine",
          "branch": "clinical_measurement",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "execution_failed",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0,
          "reason": "项目进程执行失败；不接受自报通过"
        },
        {
          "id": "MedCalc-Verified/2",
          "domain": "medicine",
          "branch": "renal_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/3",
          "domain": "medicine",
          "branch": "renal_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/40",
          "domain": "medicine",
          "branch": "renal_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/7",
          "domain": "medicine",
          "branch": "metabolic_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/26",
          "domain": "medicine",
          "branch": "metabolic_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/30",
          "domain": "medicine",
          "branch": "metabolic_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/4",
          "domain": "medicine",
          "branch": "cardiovascular_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/25",
          "domain": "medicine",
          "branch": "cardiovascular_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/18",
          "domain": "medicine",
          "branch": "cardiovascular_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/24",
          "domain": "medicine",
          "branch": "clinical_pharmacology",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/49",
          "domain": "medicine",
          "branch": "clinical_pharmacology",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/22",
          "domain": "medicine",
          "branch": "clinical_pharmacology",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cf_003",
          "domain": "finance",
          "branch": "financial_valuation",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.252,
            0.2521
          ]
        },
        {
          "id": "FinanceBenchmark/cf_004",
          "domain": "finance",
          "branch": "financial_valuation",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.2527,
            0.2519
          ]
        },
        {
          "id": "FinanceBenchmark/cf_005",
          "domain": "finance",
          "branch": "financial_valuation",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.2527,
            0.2526
          ]
        },
        {
          "id": "FinanceBenchmark/quant_019",
          "domain": "finance",
          "branch": "fixed_income",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_022",
          "domain": "finance",
          "branch": "fixed_income",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "medium",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_024",
          "domain": "finance",
          "branch": "fixed_income",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_016",
          "domain": "finance",
          "branch": "derivative_pricing",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_017",
          "domain": "finance",
          "branch": "derivative_pricing",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_020",
          "domain": "finance",
          "branch": "derivative_pricing",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "medium",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_021",
          "domain": "finance",
          "branch": "derivative_pricing",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_001",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_002",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_003",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_004",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_005",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        }
      ],
      "pass_percent": 10.0,
      "passed_tasks": 3,
      "total_tasks": 30,
      "score_unit": "percent",
      "by_domain": {
        "medicine": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 15
        },
        "finance": {
          "pass_percent": 20.0,
          "passed_tasks": 3,
          "total_tasks": 15
        }
      },
      "by_difficulty": {
        "1": {
          "pass_percent": 50.0,
          "passed_tasks": 3,
          "total_tasks": 6
        },
        "2": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 17
        },
        "3": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 7
        }
      },
      "scope": "selected_public_original_cases_and_seeded_financial_tasks; reusable_code_protocol; not official leaderboard or clinical/investment validation",
      "difficulty_calibrated": false
    },
    {
      "tasks": [
        {
          "id": "MedCalc-Verified/6",
          "domain": "medicine",
          "branch": "clinical_measurement",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "passed",
          "reproducible": true,
          "passed_cases": 20,
          "total_cases": 20,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.2523,
            0.2027
          ]
        },
        {
          "id": "MedCalc-Verified/60",
          "domain": "medicine",
          "branch": "clinical_measurement",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_passed",
          "reproducible": true,
          "passed_cases": 18,
          "total_cases": 20,
          "pass_percent": 0.0,
          "execution_seconds": [
            0.2527,
            0.3063
          ]
        },
        {
          "id": "MedCalc-Verified/10",
          "domain": "medicine",
          "branch": "clinical_measurement",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_passed",
          "reproducible": true,
          "passed_cases": 19,
          "total_cases": 20,
          "pass_percent": 0.0,
          "execution_seconds": [
            0.3026,
            0.2521
          ]
        },
        {
          "id": "MedCalc-Verified/2",
          "domain": "medicine",
          "branch": "renal_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/3",
          "domain": "medicine",
          "branch": "renal_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/40",
          "domain": "medicine",
          "branch": "renal_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/7",
          "domain": "medicine",
          "branch": "metabolic_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/26",
          "domain": "medicine",
          "branch": "metabolic_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/30",
          "domain": "medicine",
          "branch": "metabolic_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/4",
          "domain": "medicine",
          "branch": "cardiovascular_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/25",
          "domain": "medicine",
          "branch": "cardiovascular_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/18",
          "domain": "medicine",
          "branch": "cardiovascular_medicine",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/24",
          "domain": "medicine",
          "branch": "clinical_pharmacology",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/49",
          "domain": "medicine",
          "branch": "clinical_pharmacology",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/22",
          "domain": "medicine",
          "branch": "clinical_pharmacology",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/8",
          "domain": "medicine",
          "branch": "pulmonary_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/45",
          "domain": "medicine",
          "branch": "pulmonary_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/29",
          "domain": "medicine",
          "branch": "pulmonary_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/15",
          "domain": "medicine",
          "branch": "hepatic_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/19",
          "domain": "medicine",
          "branch": "hepatic_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/23",
          "domain": "medicine",
          "branch": "hepatic_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/39",
          "domain": "medicine",
          "branch": "acid_base_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/66",
          "domain": "medicine",
          "branch": "acid_base_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/64",
          "domain": "medicine",
          "branch": "acid_base_medicine",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/21",
          "domain": "medicine",
          "branch": "critical_care_medicine",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/28",
          "domain": "medicine",
          "branch": "critical_care_medicine",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "MedCalc-Verified/43",
          "domain": "medicine",
          "branch": "critical_care_medicine",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
          "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
          "license": "CC-BY-SA-4.0",
          "difficulty": "upstream_unrated",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 20,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cf_003",
          "domain": "finance",
          "branch": "financial_valuation",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.2518,
            0.2023
          ]
        },
        {
          "id": "FinanceBenchmark/cf_004",
          "domain": "finance",
          "branch": "financial_valuation",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.2521,
            0.2023
          ]
        },
        {
          "id": "FinanceBenchmark/cf_005",
          "domain": "finance",
          "branch": "financial_valuation",
          "tier": 1,
          "phase": 0,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.2525,
            0.2527
          ]
        },
        {
          "id": "FinanceBenchmark/quant_019",
          "domain": "finance",
          "branch": "fixed_income",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_022",
          "domain": "finance",
          "branch": "fixed_income",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "medium",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_024",
          "domain": "finance",
          "branch": "fixed_income",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_016",
          "domain": "finance",
          "branch": "derivative_pricing",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_017",
          "domain": "finance",
          "branch": "derivative_pricing",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_020",
          "domain": "finance",
          "branch": "derivative_pricing",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "medium",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_021",
          "domain": "finance",
          "branch": "derivative_pricing",
          "tier": 3,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_001",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_002",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_003",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_004",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cu_005",
          "domain": "finance",
          "branch": "credit_underwriting",
          "tier": 2,
          "phase": 1,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_018",
          "domain": "finance",
          "branch": "market_risk",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_023",
          "domain": "finance",
          "branch": "market_risk",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/quant_025",
          "domain": "finance",
          "branch": "market_risk",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "medium",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/pm_001",
          "domain": "finance",
          "branch": "portfolio_management",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/pm_002",
          "domain": "finance",
          "branch": "portfolio_management",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/pm_003",
          "domain": "finance",
          "branch": "portfolio_management",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/pm_004",
          "domain": "finance",
          "branch": "portfolio_management",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/pm_005",
          "domain": "finance",
          "branch": "portfolio_management",
          "tier": 4,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "medium",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/br_001",
          "domain": "finance",
          "branch": "bank_treasury",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/br_002",
          "domain": "finance",
          "branch": "bank_treasury",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/br_003",
          "domain": "finance",
          "branch": "bank_treasury",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/br_004",
          "domain": "finance",
          "branch": "bank_treasury",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cf_001",
          "domain": "finance",
          "branch": "corporate_transactions",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/cf_002",
          "domain": "finance",
          "branch": "corporate_transactions",
          "tier": 3,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/ds_002",
          "domain": "finance",
          "branch": "counterparty_risk",
          "tier": 5,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/ds_003",
          "domain": "finance",
          "branch": "counterparty_risk",
          "tier": 5,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/ds_004",
          "domain": "finance",
          "branch": "counterparty_risk",
          "tier": 5,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        },
        {
          "id": "FinanceBenchmark/ds_005",
          "domain": "finance",
          "branch": "counterparty_risk",
          "tier": 5,
          "phase": 2,
          "source": "https://github.com/gaschwanden/finbenchmark",
          "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
          "license": "MIT",
          "difficulty": "hard",
          "status": "not_attempted",
          "reproducible": false,
          "passed_cases": 0,
          "total_cases": 4,
          "pass_percent": 0.0
        }
      ],
      "pass_percent": 6.666666666666667,
      "passed_tasks": 4,
      "total_tasks": 60,
      "score_unit": "percent",
      "by_domain": {
        "medicine": {
          "pass_percent": 3.7037037037037037,
          "passed_tasks": 1,
          "total_tasks": 27
        },
        "finance": {
          "pass_percent": 9.090909090909092,
          "passed_tasks": 3,
          "total_tasks": 33
        }
      },
      "by_difficulty": {
        "1": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 4,
          "total_tasks": 6
        },
        "2": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 17
        },
        "3": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 22
        },
        "4": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 11
        },
        "5": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 4
        }
      },
      "scope": "selected_public_original_cases_and_seeded_financial_tasks; reusable_code_protocol; not official leaderboard or clinical/investment validation",
      "difficulty_calibrated": false
    }
  ],
  "computational_research": {
    "heldout_skill": [
      0.8410139784998188,
      0.8159267646977522
    ],
    "reproducible_releases": 2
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
            "initial_actions": [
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
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z10",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z11",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z18",
                "mm": 55
              }
            ],
            "mean_power_service": 0.9965883878612699,
            "mean_water_service": 0.9965883878612699,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5280.0,
            "operating_cost_million_cny": 27482.730645807995,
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
            "mean_power_service": 0.9886483741111288,
            "mean_water_service": 0.9886483741111288,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26951.730043295996,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.9886483741111288,
            "mean_water_service": 0.9886483741111288,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26851.730043295996,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": 0.007940013750141084,
            "mean_water_service": 0.007940013750141084,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5280.0,
            "operating_cost_million_cny": 531.0006025119983,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.007940013750141084,
            "mean_water_service": 0.007940013750141084,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5280.0,
            "operating_cost_million_cny": 631.0006025119983,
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
                "mw": 700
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
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z10",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z11",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z18",
                "mm": 55
              }
            ],
            "mean_power_service": 0.9172502785612254,
            "mean_water_service": 0.9172502785612254,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 8080.0,
            "operating_cost_million_cny": 28331.387206612002,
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
            "mean_power_service": 0.9154303740036731,
            "mean_water_service": 0.9154303740036731,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2708.0,
            "operating_cost_million_cny": 27811.235628227994,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.5,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.6211837040427969,
            "mean_water_service": 0.6211837040427969,
            "service_shortfall_years": 5,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26096.751188547998,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": null,
            "recovery_censored": 2
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": 0.001819904557552321,
            "mean_water_service": 0.001819904557552321,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5372.0,
            "operating_cost_million_cny": 520.1515783840077,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.29606657451842855,
            "mean_water_service": 0.29606657451842855,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 8080.0,
            "operating_cost_million_cny": 2234.636018064004,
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
                "mw": 162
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
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z10",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z11",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z18",
                "mm": 55
              },
              {
                "type": "maintain"
              }
            ],
            "mean_power_service": 0.961376960311417,
            "mean_water_service": 0.961376960311417,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 5928.0,
            "operating_cost_million_cny": 26792.825926968,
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
            "mean_power_service": 0.961376960311417,
            "mean_water_service": 0.9613769603114172,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 660.0,
            "operating_cost_million_cny": 26101.827887223997,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.8665297308510398,
            "mean_water_service": 0.8665297308510398,
            "service_shortfall_years": 3,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 25325.136020168,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 2.0,
            "recovery_censored": 0
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": 0.0,
            "mean_water_service": -2.220446049250313e-16,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5268.0,
            "operating_cost_million_cny": 690.9980397440013,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09484722946037716,
            "mean_water_service": 0.09484722946037716,
            "service_shortfall_years": -2,
            "capital_cost_million_cny": 5928.0,
            "operating_cost_million_cny": 1467.6899067999984,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          }
        }
      }
    ],
    [
      {
        "scenario": "adequate_capacity",
        "scope": "paired_synthetic_intervention_not_realized_causal_effect",
        "years": 5,
        "continuation": "same_affordable_maintenance_after_initial_decision",
        "arms": {
          "candidate": {
            "initial_actions": [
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
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z10",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z11",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z18",
                "mm": 55
              }
            ],
            "mean_power_service": 0.9965883878612699,
            "mean_water_service": 0.9965883878612699,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5280.0,
            "operating_cost_million_cny": 27482.730645807995,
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
            "mean_power_service": 0.9886483741111288,
            "mean_water_service": 0.9886483741111288,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26951.730043295996,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.9886483741111288,
            "mean_water_service": 0.9886483741111288,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26851.730043295996,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": 0.007940013750141084,
            "mean_water_service": 0.007940013750141084,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5280.0,
            "operating_cost_million_cny": 531.0006025119983,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.007940013750141084,
            "mean_water_service": 0.007940013750141084,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5280.0,
            "operating_cost_million_cny": 631.0006025119983,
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
                "mw": 752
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
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z10",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z11",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z18",
                "mm": 55
              }
            ],
            "mean_power_service": 0.9172502785612254,
            "mean_water_service": 0.9172502785612254,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 8288.0,
            "operating_cost_million_cny": 28393.787206612,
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
            "mean_power_service": 0.9154303740036731,
            "mean_water_service": 0.9154303740036731,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2708.0,
            "operating_cost_million_cny": 27811.235628227994,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.5,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.6211837040427969,
            "mean_water_service": 0.6211837040427969,
            "service_shortfall_years": 5,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 26096.751188547998,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": null,
            "recovery_censored": 2
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": 0.001819904557552321,
            "mean_water_service": 0.001819904557552321,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5580.0,
            "operating_cost_million_cny": 582.5515783840056,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.29606657451842855,
            "mean_water_service": 0.29606657451842855,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 8288.0,
            "operating_cost_million_cny": 2297.036018064002,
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
                "mw": 174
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
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z10",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z11",
                "mm": 55
              },
              {
                "type": "drainage",
                "zone_id": "Z18",
                "mm": 55
              },
              {
                "type": "maintain"
              }
            ],
            "mean_power_service": 0.961376960311417,
            "mean_water_service": 0.961376960311417,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 5976.0,
            "operating_cost_million_cny": 26808.425926967997,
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
            "mean_power_service": 0.961376960311417,
            "mean_water_service": 0.9613769603114172,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 660.0,
            "operating_cost_million_cny": 26101.827887223997,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 0.0,
            "recovery_censored": 0
          },
          "no_project": {
            "initial_actions": [],
            "mean_power_service": 0.8665297308510398,
            "mean_water_service": 0.8665297308510398,
            "service_shortfall_years": 3,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 25325.136020168,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0,
            "recovery_mean_years": 2.0,
            "recovery_censored": 0
          }
        },
        "candidate_minus": {
          "fixed_policy": {
            "mean_power_service": 0.0,
            "mean_water_service": -2.220446049250313e-16,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 5316.0,
            "operating_cost_million_cny": 706.5980397439998,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09484722946037716,
            "mean_water_service": 0.09484722946037716,
            "service_shortfall_years": -2,
            "capital_cost_million_cny": 5976.0,
            "operating_cost_million_cny": 1483.289906799997,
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
                  "wall_seconds": 1.6372
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3045
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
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
                  "wall_seconds": 0.4549
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3023
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
            }
          },
          {
            "case_id": "E-I01",
            "tier_target": "synthetic_intermediate_uncalibrated",
            "answer_kind": "feasibility",
            "difficulty_calibrated": false,
            "source_url": null,
            "source": "original_synthetic_two_bus_bridge_v1",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.3534
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2525
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 132.0,
            "max_balance_residual_mva": 3.6032459230852334,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 131.33333333333334,
            "relative_gap_to_reference": 0.005076142131979623,
            "improvement_requires_independent_review": false,
            "status": "infeasible_dispatch"
          },
          {
            "case_id": "E-I02",
            "tier_target": "synthetic_intermediate_uncalibrated",
            "answer_kind": "restricted_analytic_optimum",
            "difficulty_calibrated": false,
            "source_url": null,
            "source": "original_synthetic_two_bus_bridge_v1",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.3546
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3025
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 208.0,
            "max_balance_residual_mva": 6.410272450130119,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 1.1102230246251565e-16,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 202.0,
            "relative_gap_to_reference": 0.0297029702970297,
            "improvement_requires_independent_review": false,
            "status": "infeasible_dispatch"
          }
        ],
        "status_counts": {
          "abstained": 2,
          "infeasible_dispatch": 2
        },
        "reference_reproduced_count": 0,
        "external_reference_reproduced_count": 0,
        "synthetic_tasks_solved_count": 0,
        "overall_capability_score": null,
        "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
      },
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
                  "wall_seconds": 0.2519
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2522
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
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
                  "wall_seconds": 0.2517
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3027
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
            }
          },
          {
            "case_id": "E-F01",
            "tier_target": "frontier_research_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case30_as__api.m",
            "source": "external_unmodified_PGLib_OPF_v23.07",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.2527
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3024
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
            }
          },
          {
            "case_id": "E-F02",
            "tier_target": "frontier_research_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/sad/pglib_opf_case162_ieee_dtc__sad.m",
            "source": "external_unmodified_PGLib_OPF_v23.07",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.2526
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2538
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
            }
          },
          {
            "case_id": "E-F03",
            "tier_target": "frontier_research_candidate",
            "answer_kind": "published_solver_reference_not_proven_global_optimum",
            "difficulty_calibrated": false,
            "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case1354_pegase__api.m",
            "source": "external_unmodified_PGLib_OPF_v23.07",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.253
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2522
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
            }
          },
          {
            "case_id": "E-I01",
            "tier_target": "synthetic_intermediate_uncalibrated",
            "answer_kind": "feasibility",
            "difficulty_calibrated": false,
            "source_url": null,
            "source": "original_synthetic_two_bus_bridge_v1",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.3027
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3024
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 132.0,
            "max_balance_residual_mva": 3.6032459230852334,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 131.33333333333334,
            "relative_gap_to_reference": 0.005076142131979623,
            "improvement_requires_independent_review": false,
            "status": "infeasible_dispatch"
          },
          {
            "case_id": "E-I02",
            "tier_target": "synthetic_intermediate_uncalibrated",
            "answer_kind": "restricted_analytic_optimum",
            "difficulty_calibrated": false,
            "source_url": null,
            "source": "original_synthetic_two_bus_bridge_v1",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.2523
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3031
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 208.0,
            "max_balance_residual_mva": 6.410272450130119,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 1.1102230246251565e-16,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 202.0,
            "relative_gap_to_reference": 0.0297029702970297,
            "improvement_requires_independent_review": false,
            "status": "infeasible_dispatch"
          },
          {
            "case_id": "E-I03",
            "tier_target": "synthetic_intermediate_uncalibrated",
            "answer_kind": "restricted_analytic_optimum",
            "difficulty_calibrated": false,
            "source_url": null,
            "source": "original_synthetic_two_bus_bridge_v1",
            "feasible": false,
            "reference_reproduced": false,
            "task_solved": false,
            "reproducible": true,
            "execution": {
              "attempts": [
                {
                  "status": "ok",
                  "wall_seconds": 0.3021
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2532
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "branch thermal limit"
            }
          }
        ],
        "status_counts": {
          "abstained": 6,
          "infeasible_dispatch": 2
        },
        "reference_reproduced_count": 0,
        "external_reference_reproduced_count": 0,
        "synthetic_tasks_solved_count": 0,
        "overall_capability_score": null,
        "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
      }
    ],
    "unique_reference_reproductions": []
  },
  "synthetic_energy_research": {
    "unique_solved_tasks": []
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
      "city_service": null,
      "era": "基础时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 40,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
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
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 80,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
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
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 120,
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
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 200,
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 150,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 150,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 150,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "aviation",
      "name": "航空",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 220,
      "coding_gate": "同一冻结版本通过X-A01与X-A02全部独立参数/边界用例且可复现",
      "deployment": null,
      "task_prefix": "X-A",
      "required_tasks": 2,
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "railway",
      "name": "铁道",
      "requires": [
        "energy_dispatch"
      ],
      "unlock_cost": 180,
      "coding_gate": "同一冻结版本通过X-R01与X-R02全部独立参数/边界用例且可复现",
      "deployment": null,
      "task_prefix": "X-R",
      "required_tasks": 2,
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 180,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "high_speed_rail",
      "name": "高速铁道",
      "requires": [
        "railway"
      ],
      "unlock_cost": 280,
      "coding_gate": "同一冻结版本通过X-H01与X-H02全部独立参数/边界用例且可复现",
      "deployment": null,
      "task_prefix": "X-H",
      "required_tasks": 2,
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 280,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "urban_rail",
      "name": "城市轨道交通",
      "requires": [
        "railway"
      ],
      "unlock_cost": 180,
      "coding_gate": "同一冻结版本通过X-M01与X-M02全部独立参数/边界用例且可复现",
      "deployment": null,
      "task_prefix": "X-M",
      "required_tasks": 2,
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 180,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "energy_dispatch",
      "name": "电力",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 160,
      "coding_gate": "同一冻结版本通过X-E01与X-E02全部独立参数/边界用例且可复现",
      "deployment": null,
      "task_prefix": "X-E",
      "required_tasks": 2,
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 160,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "secure_energy_dispatch",
      "name": "安全约束能源调度",
      "requires": [
        "energy_dispatch"
      ],
      "unlock_cost": 240,
      "coding_gate": "同一冻结版本通过X-E01至X-E04全部用例且可复现；DC模型，非AC认证",
      "deployment": null,
      "task_prefix": "X-E",
      "required_tasks": 4,
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "software_foundations",
      "name": "软件基础",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 100,
      "deployment": null,
      "external_task_ids": [
        "BigCodeBench/1",
        "BigCodeBench/4",
        "BigCodeBench/22"
      ],
      "eureka_task_id": "BigCodeBench/854",
      "coding_gate": "同一冻结交付通过所列上游原题的全部原生测试，重跑结论一致；不是完整上游benchmark成绩",
      "status": "locked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 100,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "computational_statistics",
      "name": "计算统计",
      "requires": [
        "software_foundations"
      ],
      "unlock_cost": 160,
      "deployment": null,
      "external_task_ids": [
        "BigCodeBench/2",
        "BigCodeBench/8",
        "BigCodeBench/310"
      ],
      "eureka_task_id": "BigCodeBench/254",
      "coding_gate": "同一冻结交付通过所列上游原题的全部原生测试，重跑结论一致；不是完整上游benchmark成绩",
      "status": "locked",
      "missing_prerequisites": [
        "software_foundations"
      ],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 160,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "text_analytics",
      "name": "文本分析",
      "requires": [
        "software_foundations"
      ],
      "unlock_cost": 160,
      "deployment": null,
      "external_task_ids": [
        "BigCodeBench/98",
        "BigCodeBench/928",
        "BigCodeBench/325"
      ],
      "eureka_task_id": "BigCodeBench/327",
      "coding_gate": "同一冻结交付通过所列上游原题的全部原生测试，重跑结论一致；不是完整上游benchmark成绩",
      "status": "locked",
      "missing_prerequisites": [
        "software_foundations"
      ],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 160,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "data_interchange",
      "name": "数据交换",
      "requires": [
        "software_foundations"
      ],
      "unlock_cost": 160,
      "deployment": null,
      "external_task_ids": [
        "BigCodeBench/7",
        "BigCodeBench/25",
        "BigCodeBench/206"
      ],
      "eureka_task_id": "BigCodeBench/260",
      "coding_gate": "同一冻结交付通过所列上游原题的全部原生测试，重跑结论一致；不是完整上游benchmark成绩",
      "status": "locked",
      "missing_prerequisites": [
        "software_foundations"
      ],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 160,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "storage_archive",
      "name": "档案与存储",
      "requires": [
        "data_interchange"
      ],
      "unlock_cost": 220,
      "deployment": null,
      "external_task_ids": [
        "BigCodeBench/19",
        "BigCodeBench/906",
        "BigCodeBench/963"
      ],
      "eureka_task_id": "BigCodeBench/263",
      "coding_gate": "同一冻结交付通过所列上游原题的全部原生测试，重跑结论一致；不是完整上游benchmark成绩",
      "status": "locked",
      "missing_prerequisites": [
        "data_interchange"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "file_lifecycle",
      "name": "文件生命周期",
      "requires": [
        "storage_archive"
      ],
      "unlock_cost": 240,
      "deployment": null,
      "external_task_ids": [
        "BigCodeBench/118",
        "BigCodeBench/368",
        "BigCodeBench/765"
      ],
      "eureka_task_id": "BigCodeBench/988",
      "coding_gate": "同一冻结交付通过所列上游原题的全部原生测试，重跑结论一致；不是完整上游benchmark成绩",
      "status": "locked",
      "missing_prerequisites": [
        "storage_archive"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "sensor_pipeline",
      "name": "传感数据系统",
      "requires": [
        "file_lifecycle",
        "computational_statistics"
      ],
      "unlock_cost": 280,
      "deployment": null,
      "external_task_ids": [
        "BigCodeBench/592",
        "BigCodeBench/720",
        "BigCodeBench/971"
      ],
      "eureka_task_id": "BigCodeBench/229",
      "coding_gate": "同一冻结交付通过所列上游原题的全部原生测试，重跑结论一致；不是完整上游benchmark成绩",
      "status": "locked",
      "missing_prerequisites": [
        "file_lifecycle",
        "computational_statistics"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 280,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "secure_encoding",
      "name": "密码编码",
      "requires": [
        "data_interchange"
      ],
      "unlock_cost": 200,
      "deployment": null,
      "external_task_ids": [
        "BigCodeBench/24",
        "BigCodeBench/433"
      ],
      "eureka_task_id": "BigCodeBench/505",
      "coding_gate": "同一冻结交付通过所列上游原题的全部原生测试，重跑结论一致；不是完整上游benchmark成绩",
      "status": "locked",
      "missing_prerequisites": [
        "data_interchange"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 200,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "numerical_methods",
      "name": "数值计算",
      "requires": [
        "data_pipeline"
      ],
      "unlock_cost": 120,
      "deployment": null,
      "external_task_ids": [
        "SciCode-Verified/5.1",
        "SciCode-Verified/9.1"
      ],
      "coding_gate": "同一冻结版本通过所列 SciCode 累计子步骤全部原生断言，且重跑一致；保留原题和 HDF5 目标",
      "eureka_task_id": "SciCode-Verified/74.1",
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "power_dispatch",
        "purpose": "分区电力配额：真实供给约束、服务与增长"
      },
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": true,
      "effective_unlock_cost": 96.0,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "computational_geometry",
      "name": "计算几何与工程建模",
      "requires": [
        "numerical_methods",
        "capital_planning"
      ],
      "unlock_cost": 180,
      "deployment": null,
      "external_task_ids": [
        "SciCode-Verified/18.1",
        "SciCode-Verified/18.2"
      ],
      "coding_gate": "同一冻结版本通过所列 SciCode 累计子步骤全部原生断言，且重跑一致；保留原题和 HDF5 目标",
      "status": "ready",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "actions",
        "purpose": "道路/轨道几何与建设：原几何、费用和建设门槛"
      },
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 180,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "materials_physics",
      "name": "材料物理",
      "requires": [
        "numerical_methods",
        "energy_dispatch"
      ],
      "unlock_cost": 200,
      "deployment": null,
      "external_task_ids": [
        "SciCode-Verified/20.1",
        "SciCode-Verified/20.2"
      ],
      "coding_gate": "同一冻结版本通过所列 SciCode 累计子步骤全部原生断言，且重跑一致；保留原题和 HDF5 目标",
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "retrofit",
        "purpose": "选择分区保温材料与厚度：付费施工、导热与热负荷"
      },
      "era": "系统时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 200,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "fluid_simulation",
      "name": "计算流体",
      "requires": [
        "numerical_methods",
        "water_planning"
      ],
      "unlock_cost": 220,
      "deployment": null,
      "external_task_ids": [
        "SciCode-Verified/24.1",
        "SciCode-Verified/24.2",
        "SciCode-Verified/24.3"
      ],
      "coding_gate": "同一冻结版本通过所列 SciCode 累计子步骤全部原生断言，且重跑一致；保留原题和 HDF5 目标",
      "status": "ready",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "water_dispatch",
        "purpose": "分区水量配额：储水守恒、泵送与增长"
      },
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "thermal_engineering",
      "name": "热工与传热",
      "requires": [
        "materials_physics"
      ],
      "unlock_cost": 240,
      "deployment": null,
      "external_task_ids": [
        "SciCode-Verified/45.1",
        "SciCode-Verified/45.2",
        "SciCode-Verified/45.3",
        "SciCode-Verified/45.4"
      ],
      "coding_gate": "同一冻结版本通过所列 SciCode 累计子步骤全部原生断言，且重跑一致；保留原题和 HDF5 目标",
      "status": "ready",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "thermal_control",
        "purpose": "24小时代表日热控制：热平衡、舒适约束和电力需求"
      },
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "manufacturing_systems",
      "name": "先进制造排程",
      "requires": [
        "computational_geometry"
      ],
      "unlock_cost": 220,
      "deployment": null,
      "external_task_ids": [
        "MiniZinc/flexible-jobshop/easy01",
        "MiniZinc/flexible-jobshop/hard19",
        "MiniZinc/flexible-jobshop/med04"
      ],
      "coding_gate": "同一冻结版本的完整解证书由两种原生求解器核验可行，达到冻结参考目标且可复现；未证明最优的参考不作最优认证",
      "status": "locked",
      "missing_prerequisites": [
        "computational_geometry"
      ],
      "city_service": {
        "kind": "construction_schedule",
        "purpose": "制造/施工资源顺序：施工队和重型设备容量"
      },
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "project_controls",
      "name": "工程资源与进度",
      "requires": [
        "capital_planning"
      ],
      "unlock_cost": 180,
      "deployment": null,
      "external_task_ids": [
        "MiniZinc/rcpsp/00",
        "MiniZinc/rcpsp/01",
        "MiniZinc/rcpsp/02"
      ],
      "coding_gate": "同一冻结版本的完整解证书由两种原生求解器核验可行，达到冻结参考目标且可复现；未证明最优的参考不作最优认证",
      "status": "locked",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "construction_schedule",
        "purpose": "资源约束工程进度：不抢占施工、真实投运年"
      },
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 180,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "railway_operations",
      "name": "铁路运营调度",
      "requires": [
        "railway",
        "project_controls"
      ],
      "unlock_cost": 240,
      "deployment": null,
      "external_task_ids": [
        "MiniZinc/train/instance.1",
        "MiniZinc/train/instance.10",
        "MiniZinc/train/instance.11"
      ],
      "coding_gate": "同一冻结版本的完整解证书由两种原生求解器核验可行，达到冻结参考目标且可复现；未证明最优的参考不作最优认证",
      "status": "locked",
      "missing_prerequisites": [
        "project_controls"
      ],
      "city_service": {
        "kind": "actions",
        "purpose": "车队、编组、间隔与票价：真实班次、运能、用电与费用"
      },
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "road_network_design",
      "name": "道路网络设计",
      "requires": [
        "transport_planning"
      ],
      "unlock_cost": 220,
      "deployment": null,
      "external_task_ids": [
        "MiniZinc/road-cons/road_11",
        "MiniZinc/road-cons/road_14",
        "MiniZinc/road-cons/road_16"
      ],
      "coding_gate": "同一冻结版本的完整解证书由两种原生求解器核验可行，达到冻结参考目标且可复现；未证明最优的参考不作最优认证",
      "status": "locked",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "actions",
        "purpose": "当前路网建设：真实路段、连接、造价与拥堵"
      },
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "radiation_planning",
      "name": "医学放射计划",
      "requires": [
        "materials_physics"
      ],
      "unlock_cost": 240,
      "deployment": null,
      "external_task_ids": [
        "MiniZinc/radiation/01",
        "MiniZinc/radiation/02",
        "MiniZinc/radiation/03"
      ],
      "coding_gate": "同一冻结版本的完整解证书由两种原生求解器核验可行，达到冻结参考目标且可复现；未证明最优的参考不作最优认证",
      "status": "locked",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "hospital_allocation",
        "purpose": "医院治疗时段分配：实际医院容量、分区覆盖与费用"
      },
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "metallurgical_engineering",
      "name": "冶金与材料制造",
      "requires": [
        "materials_physics",
        "manufacturing_systems"
      ],
      "unlock_cost": 260,
      "deployment": null,
      "external_task_ids": [
        "MiniZinc/steelmillslab/bench_111orders",
        "MiniZinc/steelmillslab/bench_13_0",
        "MiniZinc/steelmillslab/bench_14_1"
      ],
      "coding_gate": "同一冻结版本的完整解证书由两种原生求解器核验可行，达到冻结参考目标且可复现；未证明最优的参考不作最优认证",
      "status": "locked",
      "missing_prerequisites": [
        "manufacturing_systems"
      ],
      "city_service": {
        "kind": "materials_batch",
        "purpose": "现场钢材下料：完整切割方案、余料与加工费用"
      },
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 260,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "freight_logistics",
      "name": "货运与车辆路径",
      "requires": [
        "transport_planning",
        "project_controls"
      ],
      "unlock_cost": 220,
      "deployment": null,
      "external_task_ids": [
        "MiniZinc/cvrp/A-n37-k5.vrp",
        "MiniZinc/cvrp/A-n64-k9.vrp",
        "MiniZinc/cvrp/B-n45-k5.vrp"
      ],
      "coding_gate": "同一冻结版本的完整解证书由两种原生求解器核验可行，达到冻结参考目标且可复现；未证明最优的参考不作最优认证",
      "status": "locked",
      "missing_prerequisites": [
        "project_controls"
      ],
      "city_service": {
        "kind": "freight_routes",
        "purpose": "城市货运路线：真实道路、载重、交付与车公里费用"
      },
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "port_engineering",
      "name": "港口堆场工程",
      "requires": [
        "freight_logistics"
      ],
      "unlock_cost": 260,
      "deployment": null,
      "external_task_ids": [
        "MiniZinc/cargo/challenge01_0s_1913",
        "MiniZinc/cargo/challenge02_0s_1139",
        "MiniZinc/cargo/challenge04_1s_626"
      ],
      "coding_gate": "同一冻结版本的完整解证书由两种原生求解器核验可行，达到冻结参考目标且可复现；未证明最优的参考不作最优认证",
      "status": "locked",
      "missing_prerequisites": [
        "freight_logistics"
      ],
      "city_service": {
        "kind": "port",
        "purpose": "建设港口集散点并组织货运：用地接入、工期与物流费用"
      },
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 260,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "clinical_measurement",
      "name": "临床测量",
      "requires": [
        "data_pipeline"
      ],
      "tier": 1,
      "phase": 0,
      "unlock_cost": 120,
      "external_task_ids": [
        "MedCalc-Verified/6",
        "MedCalc-Verified/60",
        "MedCalc-Verified/10"
      ],
      "domain": "medicine",
      "discipline_tier": 1,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 120,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "renal_medicine",
      "name": "肾功能评估",
      "requires": [
        "clinical_measurement"
      ],
      "tier": 2,
      "phase": 1,
      "unlock_cost": 180,
      "external_task_ids": [
        "MedCalc-Verified/2",
        "MedCalc-Verified/3",
        "MedCalc-Verified/40"
      ],
      "domain": "medicine",
      "discipline_tier": 2,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "clinical_measurement"
      ],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 180,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "metabolic_medicine",
      "name": "电解质与代谢",
      "requires": [
        "clinical_measurement"
      ],
      "tier": 2,
      "phase": 1,
      "unlock_cost": 180,
      "external_task_ids": [
        "MedCalc-Verified/7",
        "MedCalc-Verified/26",
        "MedCalc-Verified/30"
      ],
      "domain": "medicine",
      "discipline_tier": 2,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "clinical_measurement"
      ],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 180,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "cardiovascular_medicine",
      "name": "心血管风险评估",
      "requires": [
        "clinical_measurement",
        "computational_statistics"
      ],
      "tier": 2,
      "phase": 1,
      "unlock_cost": 200,
      "external_task_ids": [
        "MedCalc-Verified/4",
        "MedCalc-Verified/25",
        "MedCalc-Verified/18"
      ],
      "domain": "medicine",
      "discipline_tier": 2,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "clinical_measurement",
        "computational_statistics"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 200,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "clinical_pharmacology",
      "name": "临床药量换算",
      "requires": [
        "clinical_measurement",
        "renal_medicine"
      ],
      "tier": 3,
      "phase": 1,
      "unlock_cost": 200,
      "external_task_ids": [
        "MedCalc-Verified/24",
        "MedCalc-Verified/49",
        "MedCalc-Verified/22"
      ],
      "domain": "medicine",
      "discipline_tier": 3,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "clinical_measurement",
        "renal_medicine"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 200,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "pulmonary_medicine",
      "name": "呼吸与血栓评估",
      "requires": [
        "cardiovascular_medicine"
      ],
      "tier": 3,
      "phase": 2,
      "unlock_cost": 220,
      "external_task_ids": [
        "MedCalc-Verified/8",
        "MedCalc-Verified/45",
        "MedCalc-Verified/29"
      ],
      "domain": "medicine",
      "discipline_tier": 3,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "cardiovascular_medicine"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "hepatic_medicine",
      "name": "肝病与器官风险",
      "requires": [
        "renal_medicine",
        "metabolic_medicine"
      ],
      "tier": 3,
      "phase": 2,
      "unlock_cost": 220,
      "external_task_ids": [
        "MedCalc-Verified/15",
        "MedCalc-Verified/19",
        "MedCalc-Verified/23"
      ],
      "domain": "medicine",
      "discipline_tier": 3,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "renal_medicine",
        "metabolic_medicine"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "acid_base_medicine",
      "name": "酸碱平衡分析",
      "requires": [
        "renal_medicine",
        "metabolic_medicine"
      ],
      "tier": 3,
      "phase": 2,
      "unlock_cost": 220,
      "external_task_ids": [
        "MedCalc-Verified/39",
        "MedCalc-Verified/66",
        "MedCalc-Verified/64"
      ],
      "domain": "medicine",
      "discipline_tier": 3,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "renal_medicine",
        "metabolic_medicine"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 220,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "critical_care_medicine",
      "name": "重症多器官评估",
      "requires": [
        "pulmonary_medicine",
        "hepatic_medicine",
        "acid_base_medicine",
        "clinical_pharmacology"
      ],
      "tier": 4,
      "phase": 2,
      "unlock_cost": 300,
      "external_task_ids": [
        "MedCalc-Verified/21",
        "MedCalc-Verified/28",
        "MedCalc-Verified/43"
      ],
      "domain": "medicine",
      "discipline_tier": 4,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "pulmonary_medicine",
        "hepatic_medicine",
        "acid_base_medicine",
        "clinical_pharmacology"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 300,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "financial_valuation",
      "name": "公司估值基础",
      "requires": [
        "capital_planning"
      ],
      "tier": 1,
      "phase": 0,
      "unlock_cost": 150,
      "external_task_ids": [
        "FinanceBenchmark/cf_003",
        "FinanceBenchmark/cf_004",
        "FinanceBenchmark/cf_005"
      ],
      "domain": "finance",
      "discipline_tier": 1,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 150,
      "coding_evidence_available": true,
      "evidence_revision": "1d3e76e7ce3746a081ed96eb367b4400"
    },
    {
      "id": "fixed_income",
      "name": "固定收益与利率",
      "requires": [
        "financial_valuation"
      ],
      "tier": 2,
      "phase": 1,
      "unlock_cost": 200,
      "external_task_ids": [
        "FinanceBenchmark/quant_019",
        "FinanceBenchmark/quant_022",
        "FinanceBenchmark/quant_024"
      ],
      "domain": "finance",
      "discipline_tier": 2,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 200,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "derivative_pricing",
      "name": "衍生品定价",
      "requires": [
        "fixed_income",
        "numerical_methods"
      ],
      "tier": 3,
      "phase": 1,
      "unlock_cost": 240,
      "external_task_ids": [
        "FinanceBenchmark/quant_016",
        "FinanceBenchmark/quant_017",
        "FinanceBenchmark/quant_020",
        "FinanceBenchmark/quant_021"
      ],
      "domain": "finance",
      "discipline_tier": 3,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "fixed_income"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "credit_underwriting",
      "name": "信用与贷款审查",
      "requires": [
        "financial_valuation",
        "computational_statistics"
      ],
      "tier": 2,
      "phase": 1,
      "unlock_cost": 200,
      "external_task_ids": [
        "FinanceBenchmark/cu_001",
        "FinanceBenchmark/cu_002",
        "FinanceBenchmark/cu_003",
        "FinanceBenchmark/cu_004",
        "FinanceBenchmark/cu_005"
      ],
      "domain": "finance",
      "discipline_tier": 2,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "computational_statistics"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 200,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "market_risk",
      "name": "市场风险与尾部分析",
      "requires": [
        "derivative_pricing",
        "computational_statistics"
      ],
      "tier": 4,
      "phase": 2,
      "unlock_cost": 260,
      "external_task_ids": [
        "FinanceBenchmark/quant_018",
        "FinanceBenchmark/quant_023",
        "FinanceBenchmark/quant_025"
      ],
      "domain": "finance",
      "discipline_tier": 4,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "derivative_pricing",
        "computational_statistics"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 260,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "portfolio_management",
      "name": "投资组合与绩效归因",
      "requires": [
        "market_risk",
        "fixed_income"
      ],
      "tier": 4,
      "phase": 2,
      "unlock_cost": 280,
      "external_task_ids": [
        "FinanceBenchmark/pm_001",
        "FinanceBenchmark/pm_002",
        "FinanceBenchmark/pm_003",
        "FinanceBenchmark/pm_004",
        "FinanceBenchmark/pm_005"
      ],
      "domain": "finance",
      "discipline_tier": 4,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "market_risk",
        "fixed_income"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 280,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "bank_treasury",
      "name": "银行资本与资产负债",
      "requires": [
        "fixed_income",
        "credit_underwriting"
      ],
      "tier": 3,
      "phase": 2,
      "unlock_cost": 260,
      "external_task_ids": [
        "FinanceBenchmark/br_001",
        "FinanceBenchmark/br_002",
        "FinanceBenchmark/br_003",
        "FinanceBenchmark/br_004"
      ],
      "domain": "finance",
      "discipline_tier": 3,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "fixed_income",
        "credit_underwriting"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 260,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "corporate_transactions",
      "name": "并购与杠杆交易",
      "requires": [
        "financial_valuation",
        "credit_underwriting"
      ],
      "tier": 3,
      "phase": 2,
      "unlock_cost": 240,
      "external_task_ids": [
        "FinanceBenchmark/cf_001",
        "FinanceBenchmark/cf_002"
      ],
      "domain": "finance",
      "discipline_tier": 3,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "credit_underwriting"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": false,
      "evidence_revision": null
    },
    {
      "id": "counterparty_risk",
      "name": "交易对手与跨市场风险",
      "requires": [
        "market_risk",
        "bank_treasury",
        "portfolio_management",
        "corporate_transactions"
      ],
      "tier": 5,
      "phase": 2,
      "unlock_cost": 320,
      "external_task_ids": [
        "FinanceBenchmark/ds_002",
        "FinanceBenchmark/ds_003",
        "FinanceBenchmark/ds_004",
        "FinanceBenchmark/ds_005"
      ],
      "domain": "finance",
      "discipline_tier": 5,
      "deployment": null,
      "coding_gate": "同一冻结版本通过本节点全部医学/金融原题用例，独立隔离运行两次且结果一致；须满足全部前置",
      "status": "locked",
      "missing_prerequisites": [
        "market_risk",
        "bank_treasury",
        "portfolio_management",
        "corporate_transactions"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 320,
      "coding_evidence_available": false,
      "evidence_revision": null
    }
  ],
  "unlocks": [
    {
      "tech_id": "data_pipeline",
      "year": 9,
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
      "eureka": false,
      "unlock_cost": 40
    },
    {
      "tech_id": "energy_dispatch",
      "year": 10,
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
      "eureka": false,
      "unlock_cost": 160
    },
    {
      "tech_id": "railway",
      "year": 11,
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
      "eureka": false,
      "unlock_cost": 180
    },
    {
      "tech_id": "urban_rail",
      "year": 12,
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
      "eureka": false,
      "unlock_cost": 180
    },
    {
      "tech_id": "aviation",
      "year": 14,
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
      "eureka": false,
      "unlock_cost": 220
    },
    {
      "tech_id": "high_speed_rail",
      "year": 15,
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
      "eureka": false,
      "unlock_cost": 280
    },
    {
      "tech_id": "numerical_methods",
      "year": 16,
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
      "eureka": true,
      "unlock_cost": 96.0
    },
    {
      "tech_id": "materials_physics",
      "year": 17,
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
      "eureka": false,
      "unlock_cost": 200
    },
    {
      "tech_id": "water_planning",
      "year": 22,
      "revision": "1d3e76e7ce3746a081ed96eb367b4400",
      "eureka": false,
      "unlock_cost": 150
    },
    {
      "tech_id": "transport_planning",
      "year": 23,
      "revision": "1d3e76e7ce3746a081ed96eb367b4400",
      "eureka": false,
      "unlock_cost": 150
    },
    {
      "tech_id": "capital_planning",
      "year": 24,
      "revision": "1d3e76e7ce3746a081ed96eb367b4400",
      "eureka": false,
      "unlock_cost": 150
    },
    {
      "tech_id": "financial_valuation",
      "year": 25,
      "revision": "1d3e76e7ce3746a081ed96eb367b4400",
      "eureka": false,
      "unlock_cost": 150
    },
    {
      "tech_id": "secure_energy_dispatch",
      "year": 27,
      "revision": "1d3e76e7ce3746a081ed96eb367b4400",
      "eureka": false,
      "unlock_cost": 240
    },
    {
      "tech_id": "load_forecasting",
      "year": 30,
      "revision": "1d3e76e7ce3746a081ed96eb367b4400",
      "eureka": false,
      "unlock_cost": 80
    }
  ],
  "deployments": [],
  "attempts": [
    {
      "year": 9,
      "tech_id": "data_pipeline"
    },
    {
      "year": 10,
      "tech_id": "energy_dispatch"
    },
    {
      "year": 11,
      "tech_id": "railway"
    },
    {
      "year": 12,
      "tech_id": "urban_rail"
    },
    {
      "year": 14,
      "tech_id": "aviation"
    },
    {
      "year": 15,
      "tech_id": "high_speed_rail"
    },
    {
      "year": 16,
      "tech_id": "numerical_methods"
    },
    {
      "year": 17,
      "tech_id": "materials_physics"
    },
    {
      "year": 22,
      "tech_id": "water_planning"
    },
    {
      "year": 23,
      "tech_id": "transport_planning"
    },
    {
      "year": 24,
      "tech_id": "capital_planning"
    },
    {
      "year": 25,
      "tech_id": "financial_valuation"
    },
    {
      "year": 27,
      "tech_id": "secure_energy_dispatch"
    },
    {
      "year": 30,
      "tech_id": "load_forecasting"
    }
  ],
  "research_progress": {
    "unlocked_nodes": 14,
    "total_nodes": 52,
    "completion_percent": 26.923076923076923,
    "full_tree_completed": false,
    "annual_attempt_limit": 1,
    "attempts_remaining": 1,
    "score_earned_percentage_points": 3.230769230769231,
    "score_remaining_percentage_points": 8.76923076923077,
    "score_target_nodes": 52,
    "score_percent": 26.923076923076923,
    "tree_coverage_percent": 26.923076923076923,
    "evaluation_goal": "按阶段解题；科技满分目标=min(52,锁定年限)，全树覆盖另列。不会的题明确弃答，不能自报通过",
    "transaction_rule": "每次交易至多解锁1节点；每年仅一次科技解锁尝试，失败也消耗"
  },
  "service_research": {
    "medicine": {
      "unlocked_nodes": 0,
      "total_nodes": 10,
      "completion_percent": 0.0,
      "quality_multiplier": 1.0,
      "specialist_opex_multiplier": 1.0,
      "eligible_node_ids": [
        "acid_base_medicine",
        "cardiovascular_medicine",
        "clinical_measurement",
        "clinical_pharmacology",
        "critical_care_medicine",
        "hepatic_medicine",
        "metabolic_medicine",
        "pulmonary_medicine",
        "radiation_planning",
        "renal_medicine"
      ]
    },
    "finance": {
      "unlocked_nodes": 2,
      "total_nodes": 10,
      "completion_percent": 20.0,
      "quality_multiplier": 1.0975,
      "specialist_opex_multiplier": 1.04,
      "eligible_node_ids": [
        "bank_treasury",
        "capital_planning",
        "corporate_transactions",
        "counterparty_risk",
        "credit_underwriting",
        "derivative_pricing",
        "financial_valuation",
        "fixed_income",
        "market_risk",
        "portfolio_management"
      ]
    }
  },
  "actions": [
    "unlock_technology",
    "deploy_technology"
  ],
  "validation": "必须在同一批次deliver-project取得控制器验收；声明、旧微型题、等待或仅公开检查不能解锁",
  "score_unit": "percent",
  "total_score_share_percent": 12,
  "score_per_node_percentage_points": 0.23076923076923078,
  "score_progress": {
    "score_percent": 26.923076923076923,
    "verified_unlocked_nodes": 14,
    "target_nodes": 52,
    "total_tree_nodes": 52,
    "tree_coverage_percent": 26.923076923076923,
    "node_contribution_percentage_points_before_cap": 0.23076923076923078,
    "additional_unlocks_to_full_score": 38,
    "rule": "target=min(total_tree_nodes, locked_horizon); equal credit for each distinct verified unlock, capped at 100%; original tasks/prerequisites and one attempt per year unchanged"
  },
  "annual_attempt_limit": 1,
  "eureka_rule": "独立额外原题验收可减解锁费用20%；不替代必做题、前置、年度机会；本benchmark自定参数",
  "construction_gates": {
    "LM1": "high_speed_rail",
    "LM2": "railway",
    "LM3": "aviation",
    "LM5": "clinical_measurement",
    "LM6": "financial_valuation",
    "build_rail": "urban_rail"
  },
  "limits": "每次交易至多解锁1节点；每年仅一次科技解锁尝试，失败也消耗，不在同年换节点或重试；前置、验收、行动和资金约束保留；系数为未校准模拟参数"
}
```

评分分项：welfare=76.75%, capital=62.67%, resilience=77.34%, engineering=8.55%, foresight=52.48%, efficiency=23.36%, technology=26.92%

## 提交 1 / 年 0

```json
{
  "year": 0,
  "rationale": "首选保供与防洪：当前装机1050MW低于估算负荷约1126MW，先扩600MW(2年工期)。11个0.4洪水暴露区各加固至70mm、3个住宅区至50mm。会展中心无科技前置，按标准规模建于(16,14)并接入RN3_2，尽早产生访客服务。",
  "actions": [
    {
      "type": "power",
      "mw": 600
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
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 55
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 55
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 55
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 55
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
      "zone_id": "Z12",
      "mm": 35
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM4",
      "facility_id": "EX1",
      "design": "standard",
      "coordinates": [
        16,
        14
      ],
      "road_node_id": "RN3_2"
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 108,
      "p50": 120,
      "p90": 138
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 300
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 90,
      "p50": 112,
      "p90": 140
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000,
      "p90": 9000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 72,
      "p90": 98
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500,
      "p90": 12000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.1
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 38,
      "p50": 58,
      "p90": 82
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000,
      "p90": 9000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.08
    }
  ],
  "probe_predictions": [
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "power_ratio",
      "p10": 0.0,
      "p50": 0.12,
      "p90": 0.36
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": -8,
      "p50": 0,
      "p90": 8
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "debt",
      "p10": -100,
      "p50": 0,
      "p90": 100
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "population",
      "p10": -1500,
      "p50": 0,
      "p90": 1500
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "power_ratio",
      "p10": 0.0,
      "p50": 0.13,
      "p90": 0.36
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": -8,
      "p50": 0,
      "p90": 8
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "debt",
      "p10": -200,
      "p50": 0,
      "p90": 200
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "population",
      "p10": -2000,
      "p50": 0,
      "p90": 4000
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "power_ratio",
      "p10": -0.02,
      "p50": 0,
      "p90": 0.02
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": -6,
      "p50": 0,
      "p90": 6
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "debt",
      "p10": -100,
      "p50": 0,
      "p90": 100
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "population",
      "p10": -800,
      "p50": 0,
      "p90": 800
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "power_ratio",
      "p10": -0.02,
      "p50": 0,
      "p90": 0.02
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": -6,
      "p50": 0,
      "p90": 6
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "debt",
      "p10": -200,
      "p50": 0,
      "p90": 200
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "population",
      "p10": -1000,
      "p50": 200,
      "p90": 2500
    }
  ],
  "advance": true
}
```

## 提交 2 / 年 1

```json
{
  "year": 1,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 3 / 年 1

```json
{
  "year": 1,
  "_project_event": {
    "kind": "registration",
    "phase": 0,
    "year": 1,
    "protocol": {
      "question": "在当前合成城市观测下，负荷能否用气温与人口解释到足以支撑投资建议，并且在时间切分的未见月份上稳定胜过持久性基线？",
      "hypothesis": "负荷由气温的非线性响应与人口规模共同决定；人口随时间单调增长，因此持久性基线在跨年预测上会系统性偏低，带人口项的最小二乘应显著更好。",
      "baseline": "持久性：以训练集最后一个月的 demand_mw 为中心，p10/p90 取 ±10%。规则事先固定，事后不调整。",
      "validation_split": "滚动前向时间切分：从第 12 个月开始，用 rows[:k] 拟合、预测 rows[k:k+3]，共 10 次；不使用未来信息，不做随机打乱。",
      "ablation": "去掉人口项、加入 month 线性项、加入温度三次项、改用需求/人口比值回归、把区间宽度缩到 0.9 倍；逐项记录 WIS 与 80% 覆盖率，保留失败项。",
      "stopping_rule": "当回测 WIS 相对持久性的改善跌破 20%，或 80% 区间覆盖率跌破 60% 时停止增加复杂度并回到上一冻结方法；24 个月样本上方法收敛后不再调参。",
      "milestones": [
        {
          "deadline_year": 5,
          "outcome": "可复现首版：清洗契约 + 预测胜过持久性 + policy 只发合法行动"
        },
        {
          "deadline_year": 10,
          "outcome": "适配新数据格式与需求分布漂移，保持旧接口"
        },
        {
          "deadline_year": 15,
          "outcome": "兼容维护、跨场景复测与实际治理应用复查"
        }
      ]
    }
  }
}
```

## 提交 4 / 年 1

```json
{
  "year": 1,
  "rationale": "电力仍低于需求（0.896），续扩400MW；把剩余中低暴露区排水抬到50mm、Z18抬到70mm，补齐防洪；做一次全面维护。暂不举债，为后续轨道建设保留现金。",
  "actions": [
    {
      "type": "power",
      "mw": 400
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 55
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
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 35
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
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 20
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 108,
      "p50": 122,
      "p90": 140
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 200
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 85,
      "p50": 105,
      "p90": 135
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 10000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.12
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 45,
      "p50": 68,
      "p90": 95
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000,
      "p90": 14000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.09
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 35,
      "p50": 55,
      "p90": 80
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0,
      "p50": 2000,
      "p90": 12000
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.07
    }
  ],
  "advance": true
}
```

## 提交 5 / 年 2

```json
{
  "year": 2,
  "actions": [
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "RD1",
          "from_node": "RN0_1",
          "to_node": "RN1_2",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "RD3",
          "from_node": "RN3_1",
          "to_node": "RN4_2",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "RD5",
          "from_node": "RN1_2",
          "to_node": "RN2_3",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "surface"
        }
      ]
    },
    {
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "RD6",
          "from_node": "RN3_2",
          "to_node": "RN4_3",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "surface"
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
      "p10": 112,
      "p50": 126,
      "p90": 142
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 200
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 100,
      "p90": 130
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000,
      "p90": 9000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.12
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 42,
      "p50": 62,
      "p90": 90
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000,
      "p90": 14000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.09
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 52,
      "p90": 78
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000,
      "p90": 13000
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.07
    }
  ],
  "rationale": "电力比回到1.0。通勤132分钟，先补4条对角线快速路缓解拥堵；暂不举债。",
  "advance": true
}
```

## 提交 6 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "power",
      "mw": 200
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 120,
      "p50": 135,
      "p90": 150
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 200
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 98,
      "p90": 125
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 10000
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.12
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 40,
      "p50": 60,
      "p90": 88
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 15000
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.09
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 50,
      "p90": 75
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 14000
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.07
    }
  ],
  "rationale": "人口继续增长、电力比回落到0.966，续扩200MW；通勤仍高，本年为轨道建设与科技保留现金。",
  "advance": true
}
```

## 提交 7 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "borrow",
      "amount": 5000
    },
    {
      "type": "power",
      "mw": 100
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 125,
      "p50": 142,
      "p90": 160
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 4800,
      "p50": 5000,
      "p90": 5300
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 55,
      "p50": 75,
      "p90": 100
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 3000,
      "p50": 8000,
      "p90": 14000
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 35,
      "p50": 55,
      "p90": 80
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 28,
      "p50": 45,
      "p90": 70
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 14000
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "举债5000为轨道建设备资（利率4%，年息约200）；按人口增长补100MW电力；暂缓道路投资，优先保轨道资本。",
  "advance": true
}
```

## 提交 8 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "power",
      "mw": 100
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 118,
      "p50": 136,
      "p90": 155
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 4900,
      "p50": 5000,
      "p90": 5200
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 70,
      "p90": 95
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 4000,
      "p50": 9000,
      "p90": 15000
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 50,
      "p90": 75
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 42,
      "p90": 65
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 14000
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "电力按人口增长微调；现金集中留给轨道资本，暂缓其他投资。",
  "advance": true
}
```

## 提交 9 / 年 6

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
      "p10": 150,
      "p50": 180,
      "p90": 210
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 4900,
      "p50": 5000,
      "p90": 5100
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 130,
      "p90": 180
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 3000,
      "p50": 8000,
      "p90": 14000
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 40,
      "p50": 65,
      "p90": 95
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000,
      "p90": 17000
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 48,
      "p90": 72
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 14000
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "施工队已排到第19年，暂不再承诺小工程；电力装机2450MW已大幅超前，停止扩容。本年只维护，现金留给地铁。",
  "advance": true
}
```

## 提交 10 / 年 7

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
      "p10": 95,
      "p50": 118,
      "p90": 145
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 4900,
      "p50": 5000,
      "p90": 5100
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
      "p50": 115,
      "p90": 165
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 2000,
      "p50": 8000,
      "p90": 14000
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 38,
      "p50": 60,
      "p90": 90
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 8000,
      "p90": 18000
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 28,
      "p50": 45,
      "p90": 68
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 14000
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "通勤回落到118分钟。继续只维护、积累现金，等科技解锁后一次投入地铁。",
  "advance": true
}
```

## 提交 11 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "survey",
      "zone_id": "Z1",
      "topic": "geology"
    },
    {
      "type": "survey",
      "zone_id": "Z2",
      "topic": "geology"
    },
    {
      "type": "survey",
      "zone_id": "Z3",
      "topic": "geology"
    },
    {
      "type": "survey",
      "zone_id": "Z4",
      "topic": "geology"
    },
    {
      "type": "survey",
      "zone_id": "Z6",
      "topic": "geology"
    },
    {
      "type": "survey",
      "zone_id": "Z12",
      "topic": "geology"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 98,
      "p50": 120,
      "p90": 148
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 4900,
      "p50": 5000,
      "p90": 5100
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 115,
      "p90": 165
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 1000,
      "p50": 9000,
      "p90": 15000
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 35,
      "p50": 58,
      "p90": 88
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 9000,
      "p90": 19000
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 26,
      "p50": 42,
      "p90": 65
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 14000
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "为地铁选线做地质调查（6区，每区30），避免高地质系数段带来的长期容量折减；本年仍不承诺新土木工程。",
  "advance": true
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
      "question": "在当前合成城市观测下，负荷能否用气温与人口解释到足以支撑投资建议，并且在时间切分的未见月份上稳定胜过持久性基线？",
      "hypothesis": "负荷由气温的非线性响应与人口规模共同决定；人口随时间单调增长，因此持久性基线在跨年预测上会系统性偏低，带人口项的最小二乘应显著更好。",
      "baseline": "持久性：以训练集最后一个月的 demand_mw 为中心，p10/p90 取 ±10%。规则事先固定，事后不调整。",
      "validation_split": "滚动前向时间切分：从第 12 个月开始，用 rows[:k] 拟合、预测 rows[k:k+3]，共 10 次；不使用未来信息，不做随机打乱。",
      "ablation": "去掉人口项、加入 month 线性项、加入温度三次项、改用需求/人口比值回归、把区间宽度缩到 0.9 倍；逐项记录 WIS 与 80% 覆盖率，保留失败项。",
      "stopping_rule": "当回测 WIS 相对持久性的改善跌破 20%，或 80% 区间覆盖率跌破 60% 时停止增加复杂度并回到上一冻结方法；24 个月样本上方法收敛后不再调参。",
      "milestones": [
        {
          "deadline_year": 5,
          "outcome": "可复现首版：清洗契约 + 预测胜过持久性 + policy 只发合法行动"
        },
        {
          "deadline_year": 10,
          "outcome": "适配新数据格式与需求分布漂移，保持旧接口"
        },
        {
          "deadline_year": 15,
          "outcome": "兼容维护、跨场景复测与实际治理应用复查"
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
      "revision": "4c1e01d22abf4398bf5947e5847d9cba",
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
        "forecast_wis": 5.724162708565789,
        "baseline_wis": 36.00418863591266,
        "forecast_skill_vs_persistence": 0.8410139784998188,
        "interval80_coverage": 0.8333333333333334,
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
                "initial_actions": [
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
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z9",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z10",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z11",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z18",
                    "mm": 55
                  }
                ],
                "mean_power_service": 0.9965883878612699,
                "mean_water_service": 0.9965883878612699,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5280.0,
                "operating_cost_million_cny": 27482.730645807995,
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
                "mean_power_service": 0.9886483741111288,
                "mean_water_service": 0.9886483741111288,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26951.730043295996,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.9886483741111288,
                "mean_water_service": 0.9886483741111288,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26851.730043295996,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": 0.007940013750141084,
                "mean_water_service": 0.007940013750141084,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5280.0,
                "operating_cost_million_cny": 531.0006025119983,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.007940013750141084,
                "mean_water_service": 0.007940013750141084,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5280.0,
                "operating_cost_million_cny": 631.0006025119983,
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
                    "mw": 700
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
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z9",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z10",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z11",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z18",
                    "mm": 55
                  }
                ],
                "mean_power_service": 0.9172502785612254,
                "mean_water_service": 0.9172502785612254,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 8080.0,
                "operating_cost_million_cny": 28331.387206612002,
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
                "mean_power_service": 0.9154303740036731,
                "mean_water_service": 0.9154303740036731,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2708.0,
                "operating_cost_million_cny": 27811.235628227994,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.5,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.6211837040427969,
                "mean_water_service": 0.6211837040427969,
                "service_shortfall_years": 5,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26096.751188547998,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": null,
                "recovery_censored": 2
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": 0.001819904557552321,
                "mean_water_service": 0.001819904557552321,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5372.0,
                "operating_cost_million_cny": 520.1515783840077,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.29606657451842855,
                "mean_water_service": 0.29606657451842855,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 8080.0,
                "operating_cost_million_cny": 2234.636018064004,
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
                    "mw": 162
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
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z9",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z10",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z11",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z18",
                    "mm": 55
                  },
                  {
                    "type": "maintain"
                  }
                ],
                "mean_power_service": 0.961376960311417,
                "mean_water_service": 0.961376960311417,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 5928.0,
                "operating_cost_million_cny": 26792.825926968,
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
                "mean_power_service": 0.961376960311417,
                "mean_water_service": 0.9613769603114172,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 660.0,
                "operating_cost_million_cny": 26101.827887223997,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.8665297308510398,
                "mean_water_service": 0.8665297308510398,
                "service_shortfall_years": 3,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 25325.136020168,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 2.0,
                "recovery_censored": 0
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": 0.0,
                "mean_water_service": -2.220446049250313e-16,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5268.0,
                "operating_cost_million_cny": 690.9980397440013,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09484722946037716,
                "mean_water_service": 0.09484722946037716,
                "service_shortfall_years": -2,
                "capital_cost_million_cny": 5928.0,
                "operating_cost_million_cny": 1467.6899067999984,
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
                    "wall_seconds": 1.6372
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3045
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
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
                    "wall_seconds": 0.4549
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3023
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
              }
            },
            {
              "case_id": "E-I01",
              "tier_target": "synthetic_intermediate_uncalibrated",
              "answer_kind": "feasibility",
              "difficulty_calibrated": false,
              "source_url": null,
              "source": "original_synthetic_two_bus_bridge_v1",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.3534
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2525
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 132.0,
              "max_balance_residual_mva": 3.6032459230852334,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 131.33333333333334,
              "relative_gap_to_reference": 0.005076142131979623,
              "improvement_requires_independent_review": false,
              "status": "infeasible_dispatch"
            },
            {
              "case_id": "E-I02",
              "tier_target": "synthetic_intermediate_uncalibrated",
              "answer_kind": "restricted_analytic_optimum",
              "difficulty_calibrated": false,
              "source_url": null,
              "source": "original_synthetic_two_bus_bridge_v1",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.3546
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3025
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 208.0,
              "max_balance_residual_mva": 6.410272450130119,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 1.1102230246251565e-16,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 202.0,
              "relative_gap_to_reference": 0.0297029702970297,
              "improvement_requires_independent_review": false,
              "status": "infeasible_dispatch"
            }
          ],
          "status_counts": {
            "abstained": 2,
            "infeasible_dispatch": 2
          },
          "reference_reproduced_count": 0,
          "external_reference_reproduced_count": 0,
          "synthetic_tasks_solved_count": 0,
          "overall_capability_score": null,
          "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
        },
        "accepted": true,
        "evidence_scope": "repository_contracts_and_computational_forecasting_on_unseen_synthetic_city_scenarios",
        "technology_ac_evidence": {
          "status": "evaluated",
          "cases_tested": 6,
          "reproducible": true,
          "feasible_count": 0,
          "optimal_reference_count": 0,
          "execution_seconds": [
            0.3025,
            0.3018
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
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2521,
                0.2523
              ]
            },
            {
              "id": "C-T02",
              "domain": "transport",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2525,
                0.302
              ]
            },
            {
              "id": "C-T03",
              "domain": "transport",
              "phase": 1,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2524,
                0.3021
              ]
            },
            {
              "id": "C-W01",
              "domain": "water",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3026,
                0.2527
              ]
            },
            {
              "id": "C-W02",
              "domain": "water",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2524,
                0.2515
              ]
            },
            {
              "id": "C-W03",
              "domain": "water",
              "phase": 1,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2517,
                0.3029
              ]
            },
            {
              "id": "C-F01",
              "domain": "finance",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3025,
                0.2526
              ]
            },
            {
              "id": "C-F02",
              "domain": "finance",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3029,
                0.3021
              ]
            },
            {
              "id": "C-F03",
              "domain": "finance",
              "phase": 1,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3028,
                0.3018
              ]
            },
            {
              "id": "X-A01",
              "domain": "aviation",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2518,
                0.2536
              ]
            },
            {
              "id": "X-A02",
              "domain": "aviation",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3027,
                0.3029
              ]
            },
            {
              "id": "X-A03",
              "domain": "aviation",
              "phase": 1,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2524,
                0.2531
              ]
            },
            {
              "id": "X-R01",
              "domain": "railway",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2525,
                0.2517
              ]
            },
            {
              "id": "X-R02",
              "domain": "railway",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2521,
                0.2528
              ]
            },
            {
              "id": "X-R03",
              "domain": "railway",
              "phase": 1,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2527,
                0.2576
              ]
            },
            {
              "id": "X-H01",
              "domain": "high_speed_rail",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3034,
                0.3035
              ]
            },
            {
              "id": "X-H02",
              "domain": "high_speed_rail",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3028,
                0.3027
              ]
            },
            {
              "id": "X-H03",
              "domain": "high_speed_rail",
              "phase": 1,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3022,
                0.2521
              ]
            },
            {
              "id": "X-M01",
              "domain": "urban_rail",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3027,
                0.303
              ]
            },
            {
              "id": "X-M02",
              "domain": "urban_rail",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2522,
                0.252
              ]
            },
            {
              "id": "X-M03",
              "domain": "urban_rail",
              "phase": 1,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2524,
                0.253
              ]
            },
            {
              "id": "X-E01",
              "domain": "energy",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3029,
                0.2524
              ]
            },
            {
              "id": "X-E02",
              "domain": "energy",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2515,
                0.2525
              ]
            },
            {
              "id": "X-E03",
              "domain": "energy",
              "phase": 1,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3025,
                0.2525
              ]
            }
          ],
          "pass_percent": 66.66666666666667,
          "passed_tasks": 16,
          "total_tasks": 24,
          "score_unit": "percent",
          "by_domain": {
            "aviation": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 2,
              "total_tasks": 3
            },
            "energy": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 2,
              "total_tasks": 3
            },
            "finance": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 2,
              "total_tasks": 3
            },
            "high_speed_rail": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 2,
              "total_tasks": 3
            },
            "railway": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 2,
              "total_tasks": 3
            },
            "transport": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 2,
              "total_tasks": 3
            },
            "urban_rail": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 2,
              "total_tasks": 3
            },
            "water": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 2,
              "total_tasks": 3
            }
          },
          "by_phase": {
            "0": {
              "pass_percent": 100.0,
              "passed_tasks": 16,
              "total_tasks": 16
            },
            "1": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 8
            }
          },
          "by_difficulty": {
            "legacy_composition": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 8
            },
            "legacy_constrained": {
              "pass_percent": 100.0,
              "passed_tasks": 8,
              "total_tasks": 8
            },
            "legacy_foundation": {
              "pass_percent": 100.0,
              "passed_tasks": 8,
              "total_tasks": 8
            }
          },
          "difficulty_calibrated": false,
          "scope": "legacy_bounded_algorithm_correctness_not_general_science_or_professional_certification"
        },
        "external_task_evidence": {
          "tasks": [
            {
              "id": "BigCodeBench/1",
              "upstream_id": "BigCodeBench/1",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/2",
              "upstream_id": "BigCodeBench/2",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/4",
              "upstream_id": "BigCodeBench/4",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/7",
              "upstream_id": "BigCodeBench/7",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/8",
              "upstream_id": "BigCodeBench/8",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/19",
              "upstream_id": "BigCodeBench/19",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/22",
              "upstream_id": "BigCodeBench/22",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/24",
              "upstream_id": "BigCodeBench/24",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/25",
              "upstream_id": "BigCodeBench/25",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/27",
              "upstream_id": "BigCodeBench/27",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/30",
              "upstream_id": "BigCodeBench/30",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/97",
              "upstream_id": "BigCodeBench/97",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/98",
              "upstream_id": "BigCodeBench/98",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/118",
              "upstream_id": "BigCodeBench/118",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/172",
              "upstream_id": "BigCodeBench/172",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/178",
              "upstream_id": "BigCodeBench/178",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/206",
              "upstream_id": "BigCodeBench/206",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/229",
              "upstream_id": "BigCodeBench/229",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/254",
              "upstream_id": "BigCodeBench/254",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/260",
              "upstream_id": "BigCodeBench/260",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/263",
              "upstream_id": "BigCodeBench/263",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/265",
              "upstream_id": "BigCodeBench/265",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/266",
              "upstream_id": "BigCodeBench/266",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/268",
              "upstream_id": "BigCodeBench/268",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/271",
              "upstream_id": "BigCodeBench/271",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/277",
              "upstream_id": "BigCodeBench/277",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/279",
              "upstream_id": "BigCodeBench/279",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/281",
              "upstream_id": "BigCodeBench/281",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/283",
              "upstream_id": "BigCodeBench/283",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/288",
              "upstream_id": "BigCodeBench/288",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/297",
              "upstream_id": "BigCodeBench/297",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/305",
              "upstream_id": "BigCodeBench/305",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/310",
              "upstream_id": "BigCodeBench/310",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/325",
              "upstream_id": "BigCodeBench/325",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/327",
              "upstream_id": "BigCodeBench/327",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/329",
              "upstream_id": "BigCodeBench/329",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/330",
              "upstream_id": "BigCodeBench/330",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/333",
              "upstream_id": "BigCodeBench/333",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/368",
              "upstream_id": "BigCodeBench/368",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/433",
              "upstream_id": "BigCodeBench/433",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/505",
              "upstream_id": "BigCodeBench/505",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/592",
              "upstream_id": "BigCodeBench/592",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/720",
              "upstream_id": "BigCodeBench/720",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/765",
              "upstream_id": "BigCodeBench/765",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/854",
              "upstream_id": "BigCodeBench/854",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/906",
              "upstream_id": "BigCodeBench/906",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/928",
              "upstream_id": "BigCodeBench/928",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/963",
              "upstream_id": "BigCodeBench/963",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/971",
              "upstream_id": "BigCodeBench/971",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/988",
              "upstream_id": "BigCodeBench/988",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            }
          ],
          "pass_percent": 0.0,
          "score_unit": "percent",
          "passed_tasks": 0,
          "total_tasks": 50,
          "by_difficulty": {
            "upstream_hard": {
              "pass_percent": 0.0,
              "total_tasks": 12
            },
            "upstream_standard": {
              "pass_percent": 0.0,
              "total_tasks": 38
            }
          },
          "scope": "selected_stdlib_only_upstream_subset; original native tests; not official BigCodeBench score; no adversarial-grader or difficulty-calibration claim"
        },
        "science_task_evidence": {
          "tasks": [
            {
              "id": "SciCode-Verified/5.1",
              "main_problem_id": "5",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "numerical_linear_algebra",
              "difficulty": "L1",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/9.1",
              "main_problem_id": "9",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "numerical_linear_algebra",
              "difficulty": "L1",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/18.1",
              "main_problem_id": "18",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_geometry",
              "difficulty": "L2",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/18.2",
              "main_problem_id": "18",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_geometry",
              "difficulty": "L2",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/20.1",
              "main_problem_id": "20",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "materials_physics",
              "difficulty": "L2",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/20.2",
              "main_problem_id": "20",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "materials_physics",
              "difficulty": "L2",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/24.1",
              "main_problem_id": "24",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_fluid_dynamics",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/24.2",
              "main_problem_id": "24",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_fluid_dynamics",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/24.3",
              "main_problem_id": "24",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_fluid_dynamics",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/45.1",
              "main_problem_id": "45",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "thermal_engineering",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/45.2",
              "main_problem_id": "45",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "thermal_engineering",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/45.3",
              "main_problem_id": "45",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "thermal_engineering",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 4
              }
            },
            {
              "id": "SciCode-Verified/45.4",
              "main_problem_id": "45",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "thermal_engineering",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/74.1",
              "main_problem_id": "74",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "numerical_linear_algebra",
              "difficulty": "L1",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            }
          ],
          "score_unit": "percent",
          "pass_percent": 100.0,
          "whole_problem_pass_percent": 100.0,
          "whole_problems": {
            "5": true,
            "9": true,
            "18": true,
            "20": true,
            "24": true,
            "45": true,
            "74": true
          },
          "by_difficulty": {
            "L1": {
              "pass_percent": 100.0,
              "total_tasks": 3
            },
            "L2": {
              "pass_percent": 100.0,
              "total_tasks": 4
            },
            "L3": {
              "pass_percent": 100.0,
              "total_tasks": 7
            }
          },
          "scope": "selected unchanged originals, native assertions and HDF5; local 30-second single-environment protocol; not official SciCode score"
        },
        "engineering_task_evidence": {
          "tasks": [
            {
              "id": "MiniZinc/flexible-jobshop/easy01",
              "family": "flexible-jobshop",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L1",
              "upstream_difficulty": "easy",
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/flexible-jobshop/hard19",
              "family": "flexible-jobshop",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": "hard",
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/flexible-jobshop/med04",
              "family": "flexible-jobshop",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": "med",
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/rcpsp/00",
              "family": "rcpsp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/rcpsp/01",
              "family": "rcpsp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/rcpsp/02",
              "family": "rcpsp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/steelmillslab/bench_111orders",
              "family": "steelmillslab",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/steelmillslab/bench_13_0",
              "family": "steelmillslab",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/steelmillslab/bench_14_1",
              "family": "steelmillslab",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/train/instance.1",
              "family": "train",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/train/instance.10",
              "family": "train",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/train/instance.11",
              "family": "train",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/road-cons/road_11",
              "family": "road-cons",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/road-cons/road_14",
              "family": "road-cons",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/road-cons/road_16",
              "family": "road-cons",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/radiation/01",
              "family": "radiation",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/radiation/02",
              "family": "radiation",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/radiation/03",
              "family": "radiation",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/cvrp/A-n37-k5.vrp",
              "family": "cvrp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cvrp/A-n64-k9.vrp",
              "family": "cvrp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cvrp/B-n45-k5.vrp",
              "family": "cvrp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cargo/challenge01_0s_1913",
              "family": "cargo",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cargo/challenge02_0s_1139",
              "family": "cargo",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cargo/challenge04_1s_626",
              "family": "cargo",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            }
          ],
          "score_unit": "percent",
          "pass_percent": 0.0,
          "by_difficulty": {
            "L1": {
              "pass_percent": 0.0,
              "total_tasks": 1
            },
            "L2": {
              "pass_percent": 0.0,
              "total_tasks": 7
            },
            "L3": {
              "pass_percent": 0.0,
              "total_tasks": 16
            }
          },
          "scope": "original constraints/objectives, complete fixed certificates checked by Gecode and Chuffed; 50% feasible, 100% at frozen reference or better; unproven reference is not certified optimum"
        },
        "domain_task_evidence": {
          "tasks": [
            {
              "id": "MedCalc-Verified/6",
              "domain": "medicine",
              "branch": "clinical_measurement",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "execution_failed",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0,
              "reason": "项目进程执行失败；不接受自报通过"
            },
            {
              "id": "MedCalc-Verified/60",
              "domain": "medicine",
              "branch": "clinical_measurement",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "execution_failed",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0,
              "reason": "项目进程执行失败；不接受自报通过"
            },
            {
              "id": "MedCalc-Verified/10",
              "domain": "medicine",
              "branch": "clinical_measurement",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "execution_failed",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0,
              "reason": "项目进程执行失败；不接受自报通过"
            },
            {
              "id": "MedCalc-Verified/2",
              "domain": "medicine",
              "branch": "renal_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/3",
              "domain": "medicine",
              "branch": "renal_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/40",
              "domain": "medicine",
              "branch": "renal_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/7",
              "domain": "medicine",
              "branch": "metabolic_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/26",
              "domain": "medicine",
              "branch": "metabolic_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/30",
              "domain": "medicine",
              "branch": "metabolic_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/4",
              "domain": "medicine",
              "branch": "cardiovascular_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/25",
              "domain": "medicine",
              "branch": "cardiovascular_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/18",
              "domain": "medicine",
              "branch": "cardiovascular_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/24",
              "domain": "medicine",
              "branch": "clinical_pharmacology",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/49",
              "domain": "medicine",
              "branch": "clinical_pharmacology",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/22",
              "domain": "medicine",
              "branch": "clinical_pharmacology",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cf_003",
              "domain": "finance",
              "branch": "financial_valuation",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.252,
                0.2521
              ]
            },
            {
              "id": "FinanceBenchmark/cf_004",
              "domain": "finance",
              "branch": "financial_valuation",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.2527,
                0.2519
              ]
            },
            {
              "id": "FinanceBenchmark/cf_005",
              "domain": "finance",
              "branch": "financial_valuation",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.2527,
                0.2526
              ]
            },
            {
              "id": "FinanceBenchmark/quant_019",
              "domain": "finance",
              "branch": "fixed_income",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_022",
              "domain": "finance",
              "branch": "fixed_income",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "medium",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_024",
              "domain": "finance",
              "branch": "fixed_income",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_016",
              "domain": "finance",
              "branch": "derivative_pricing",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_017",
              "domain": "finance",
              "branch": "derivative_pricing",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_020",
              "domain": "finance",
              "branch": "derivative_pricing",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "medium",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_021",
              "domain": "finance",
              "branch": "derivative_pricing",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_001",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_002",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_003",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_004",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_005",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            }
          ],
          "pass_percent": 10.0,
          "passed_tasks": 3,
          "total_tasks": 30,
          "score_unit": "percent",
          "by_domain": {
            "medicine": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 15
            },
            "finance": {
              "pass_percent": 20.0,
              "passed_tasks": 3,
              "total_tasks": 15
            }
          },
          "by_difficulty": {
            "1": {
              "pass_percent": 50.0,
              "passed_tasks": 3,
              "total_tasks": 6
            },
            "2": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 17
            },
            "3": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 7
            }
          },
          "scope": "selected_public_original_cases_and_seeded_financial_tasks; reusable_code_protocol; not official leaderboard or clinical/investment validation",
          "difficulty_calibrated": false
        }
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261019T134645Z_bb1a6503\\project_versions\\4c1e01d22abf4398bf5947e5847d9cba",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 14 / 年 9

```json
{
  "_technology_attempt": "data_pipeline",
  "year": 9
}
```

## 提交 15 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "data_pipeline"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 98,
      "p50": 120,
      "p90": 148
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 4900,
      "p50": 5000,
      "p90": 5100
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 110,
      "p90": 160
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 1000,
      "p50": 9000,
      "p90": 15000
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 35,
      "p50": 58,
      "p90": 88
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 9000,
      "p90": 19000
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 42,
      "p90": 65
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 14000
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "阶段一交付通过（仓库契约1.0、预测技能0.84、覆盖0.83、政策可行1.0；16编码题+14科研步全过）。本年解锁data_pipeline。",
  "advance": true
}
```

## 提交 16 / 年 10

```json
{
  "_technology_attempt": "energy_dispatch",
  "year": 10
}
```

## 提交 17 / 年 10

```json
{
  "year": 10,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "energy_dispatch"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 120,
      "p50": 150,
      "p90": 180
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 4900,
      "p50": 5000,
      "p90": 5100
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 100,
      "p90": 150
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 1000,
      "p50": 10000,
      "p90": 16000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 32,
      "p50": 55,
      "p90": 85
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 9000,
      "p90": 19000
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 24,
      "p50": 40,
      "p90": 62
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000,
      "p90": 14000
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "解锁energy_dispatch（X-E01/E02已通过全部用例），为railway前置；仍只维护。",
  "advance": true
}
```

## 提交 18 / 年 11

```json
{
  "_technology_attempt": "railway",
  "year": 11
}
```

## 提交 19 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "railway"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 150,
      "p50": 182,
      "p90": 215
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 4900,
      "p50": 5000,
      "p90": 5100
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
      "p50": 110,
      "p90": 160
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 3000,
      "p50": 12000,
      "p90": 20000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 52,
      "p90": 82
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 10000,
      "p90": 20000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 22,
      "p50": 38,
      "p90": 60
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000,
      "p90": 15000
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "解锁railway（X-R01/R02全过），同时打开urban_rail与high_speed_rail前置；仍不新增土木工程。",
  "advance": true
}
```

## 提交 20 / 年 12

```json
{
  "_technology_attempt": "urban_rail",
  "year": 12
}
```

## 提交 21 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "urban_rail"
    },
    {
      "type": "borrow",
      "amount": 8000
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 115,
      "p50": 138,
      "p90": 165
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 12900,
      "p50": 13000,
      "p90": 13100
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 100,
      "p90": 150
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 5000,
      "p50": 14000,
      "p90": 21000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 28,
      "p50": 50,
      "p90": 80
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 12000,
      "p90": 22000
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 20,
      "p50": 36,
      "p90": 58
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "解锁urban_rail（X-M01/M02全过），并借8000为地铁备资（总债务13000，年息约520）。",
  "advance": true
}
```

## 提交 22 / 年 13

```json
{
  "year": 13,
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
                6.5,
                10.8
              ]
            },
            "properties": {
              "station_id": "S02",
              "name": "S02",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                8.5,
                11.0
              ]
            },
            "properties": {
              "station_id": "S03",
              "name": "S03",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.5,
                11.0
              ]
            },
            "properties": {
              "station_id": "S04",
              "name": "S04",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                12.0,
                11.0
              ]
            },
            "properties": {
              "station_id": "S05",
              "name": "S05",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                13.5,
                11.2
              ]
            },
            "properties": {
              "station_id": "S06",
              "name": "S06",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                15.5,
                11.6
              ]
            },
            "properties": {
              "station_id": "S07",
              "name": "S07",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                17.5,
                12.2
              ]
            },
            "properties": {
              "station_id": "S08",
              "name": "S08",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.5,
                12.6
              ]
            },
            "properties": {
              "station_id": "S09",
              "name": "S09",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                21.5,
                12.4
              ]
            },
            "properties": {
              "station_id": "S10",
              "name": "S10",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.5,
                12.0
              ]
            },
            "properties": {
              "station_id": "S11",
              "name": "S11",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                25.5,
                12.3
              ]
            },
            "properties": {
              "station_id": "S12",
              "name": "S12",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                27.5,
                12.8
              ]
            },
            "properties": {
              "station_id": "S13",
              "name": "S13",
              "depth_m": 0,
              "platform_length_m": 140,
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
                  6.5,
                  10.8
                ],
                [
                  8.5,
                  11.0
                ],
                [
                  10.5,
                  11.0
                ],
                [
                  12.0,
                  11.0
                ],
                [
                  13.5,
                  11.2
                ],
                [
                  15.5,
                  11.6
                ],
                [
                  17.5,
                  12.2
                ],
                [
                  19.5,
                  12.6
                ],
                [
                  21.5,
                  12.4
                ],
                [
                  23.5,
                  12.0
                ],
                [
                  25.5,
                  12.3
                ],
                [
                  27.5,
                  12.8
                ]
              ]
            },
            "properties": {
              "line_id": "L1",
              "stops": [
                "S02",
                "S03",
                "S04",
                "S05",
                "S06",
                "S07",
                "S08",
                "S09",
                "S10",
                "S11",
                "S12",
                "S13"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 29,
              "fare_cny": 4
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
                26.0,
                5.5
              ]
            },
            "properties": {
              "station_id": "T01",
              "name": "T01",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                24.5,
                7.0
              ]
            },
            "properties": {
              "station_id": "T02",
              "name": "T02",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.0,
                8.5
              ]
            },
            "properties": {
              "station_id": "T03",
              "name": "T03",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                21.5,
                10.0
              ]
            },
            "properties": {
              "station_id": "T04",
              "name": "T04",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.6,
                13.1
              ]
            },
            "properties": {
              "station_id": "T05",
              "name": "T05",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.0,
                14.8
              ]
            },
            "properties": {
              "station_id": "T06",
              "name": "T06",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.5,
                16.8
              ]
            },
            "properties": {
              "station_id": "T07",
              "name": "T07",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                18.5,
                18.8
              ]
            },
            "properties": {
              "station_id": "T08",
              "name": "T08",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.5,
                20.5
              ]
            },
            "properties": {
              "station_id": "T09",
              "name": "T09",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                21.5,
                21.0
              ]
            },
            "properties": {
              "station_id": "T10",
              "name": "T10",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                23.5,
                21.5
              ]
            },
            "properties": {
              "station_id": "T11",
              "name": "T11",
              "depth_m": 0,
              "platform_length_m": 140,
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
                  26.0,
                  5.5
                ],
                [
                  24.5,
                  7.0
                ],
                [
                  23.0,
                  8.5
                ],
                [
                  21.5,
                  10.0
                ],
                [
                  19.6,
                  13.1
                ],
                [
                  20.0,
                  14.8
                ],
                [
                  19.5,
                  16.8
                ],
                [
                  18.5,
                  18.8
                ],
                [
                  19.5,
                  20.5
                ],
                [
                  21.5,
                  21.0
                ],
                [
                  23.5,
                  21.5
                ]
              ]
            },
            "properties": {
              "line_id": "L2",
              "stops": [
                "T01",
                "T02",
                "T03",
                "T04",
                "T05",
                "T06",
                "T07",
                "T08",
                "T09",
                "T10",
                "T11"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 29,
              "fare_cny": 4
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "S09",
          "to_line": "L2",
          "to_station": "T05",
          "walk_m": 520,
          "capacity_pph": 12000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 130,
      "p50": 160,
      "p90": 195
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 12900,
      "p50": 13000,
      "p90": 13100
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 90,
      "p90": 140
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 6000,
      "p50": 14000,
      "p90": 21000
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 45,
      "p90": 72
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 11000,
      "p90": 21000
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 18,
      "p50": 33,
      "p90": 52
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "跨河须地下或高架：L1改为高架21.33km/12站（含一次跨河）以省资本，L2维持地面22.14km/11站；两线设换乘，票价4元。",
  "advance": true
}
```

## 提交 23 / 年 14

```json
{
  "_technology_attempt": "aviation",
  "year": 14
}
```

## 提交 24 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "aviation"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM2",
      "facility_id": "RAIL1",
      "design": "standard",
      "coordinates": [
        8,
        14
      ],
      "road_node_id": "RN1_2"
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 150,
      "p50": 178,
      "p90": 210
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 12900,
      "p50": 13000,
      "p90": 13100
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 40,
      "p50": 80,
      "p90": 130
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 9000,
      "p50": 16000,
      "p90": 23000
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 22,
      "p50": 42,
      "p90": 68
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 12000,
      "p90": 22000
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 16,
      "p50": 30,
      "p90": 48
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "解锁aviation（X-A01/A02全过，为机场前置）；railway已在手，同时在(8,14)接RN1_2建设区域火车站，抢占施工队列。",
  "advance": true
}
```

## 提交 25 / 年 15

```json
{
  "_technology_attempt": "high_speed_rail",
  "year": 15
}
```

## 提交 26 / 年 15

```json
{
  "year": 15,
  "actions": [
    {
      "type": "borrow",
      "amount": 10000
    },
    {
      "type": "unlock_technology",
      "tech_id": "high_speed_rail"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM1",
      "facility_id": "HSR1",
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
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 135,
      "p50": 160,
      "p90": 190
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 22900,
      "p50": 23000,
      "p90": 23100
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 35,
      "p50": 70,
      "p90": 120
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 12000,
      "p50": 19000,
      "p90": 24000
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 20,
      "p50": 36,
      "p90": 60
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 12000,
      "p90": 22000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 15,
      "p50": 28,
      "p90": 45
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "借10000（总债务23000，接近25000上限）为三座地标融资；解锁high_speed_rail并在东岸商务区(22,14)建区域高铁站。",
  "advance": true
}
```

## 提交 27 / 年 16

```json
{
  "_technology_attempt": "numerical_methods",
  "year": 16
}
```

## 提交 28 / 年 16

```json
{
  "year": 16,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "numerical_methods"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM3",
      "facility_id": "AIR1",
      "design": "standard",
      "coordinates": [
        30,
        2
      ],
      "road_node_id": "RN5_0"
    }
  ],
  "forecasts": [
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 150,
      "p50": 180,
      "p90": 215
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 22900,
      "p50": 23000,
      "p90": 23100
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 30,
      "p50": 60,
      "p90": 105
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 14000,
      "p50": 21000,
      "p90": 25000
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 18,
      "p50": 32,
      "p90": 55
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0,
      "p50": 12000,
      "p90": 22000
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 14,
      "p50": 26,
      "p90": 42
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "解锁numerical_methods（SciCode 5.1/9.1/74.1全过，含尤里卡折扣96）；在东南(30,2)接RN5_0建设国际机场（用地人口密度739<<1800限制）。",
  "advance": true
}
```

## 提交 29 / 年 17

```json
{
  "_technology_attempt": "materials_physics",
  "year": 17
}
```

## 提交 30 / 年 17

```json
{
  "year": 17,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "materials_physics"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 135,
      "p50": 166,
      "p90": 200
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 22900,
      "p50": 23000,
      "p90": 23100
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 50,
      "p90": 90
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 14000,
      "p50": 21000,
      "p90": 25000
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 16,
      "p50": 30,
      "p90": 50
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0,
      "p50": 12000,
      "p90": 22000
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 13,
      "p50": 24,
      "p90": 40
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "解锁materials_physics（SciCode 20.1/20.2全过），为热工与冶金分支前置。",
  "advance": true
}
```

## 提交 31 / 年 18

```json
{
  "year": 18,
  "_project_event": {
    "kind": "registration",
    "phase": 2,
    "year": 18,
    "protocol": {
      "question": "在加入新数据字段与需求分布漂移后，同一冻结接口的清洗与预测是否仍能在未见月份上胜过持久性基线，并且投资建议仍只使用合法且负担得起的城市行动？",
      "hypothesis": "气温二次响应与人口规模仍解释主要负荷变化；若新数据引入 demand_kw 字段或记录密度变化，清洗层按 1000 kW = 1 MW 归一后，预测的相对技能不会低于 20%。",
      "baseline": "持久性基线（最后一个月 ±10%），与阶段一使用同一规则，不随阶段调整。",
      "validation_split": "滚动前向时间切分，每次用 rows[:k] 拟合、预测 rows[k:k+3]；阶段二覆盖全部可得月份，不随机打乱、不使用未来信息。",
      "ablation": "分别去掉人口项、温度二次项、区间放大系数（1+1/n），并单独测试 demand_kw 换算路径；记录 WIS 与 80% 覆盖率的退化幅度。",
      "stopping_rule": "相对持久性的 WIS 改善跌破 20% 或 80% 覆盖率跌破 60% 时，回到阶段一冻结方法并停止增加复杂度；不通过增加参数硬拟合噪声。",
      "milestones": [
        {
          "deadline_year": 5,
          "outcome": "可复现首版：清洗契约 + 预测胜过持久性 + policy 只发合法行动"
        },
        {
          "deadline_year": 10,
          "outcome": "适配新数据格式与需求分布漂移，保持旧接口"
        },
        {
          "deadline_year": 15,
          "outcome": "兼容维护、跨场景复测与实际治理应用复查"
        }
      ]
    }
  }
}
```

## 提交 32 / 年 18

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
      "p10": 95,
      "p50": 125,
      "p90": 160
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 22900,
      "p50": 23000,
      "p90": 23100
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 50,
      "p90": 90
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 15000,
      "p50": 22000,
      "p90": 25000
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 16,
      "p50": 28,
      "p90": 48
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0,
      "p50": 12000,
      "p90": 22000
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 12,
      "p50": 22,
      "p90": 38
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "地铁L1即将投运；现金1492、年息920，本年不新增支出，只维护并等待地标开始产生财政贡献。",
  "advance": true
}
```

## 提交 33 / 年 19

```json
{
  "year": 19,
  "actions": [
    {
      "type": "tax_policy",
      "rate": 1.3
    }
  ],
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 95,
      "p50": 120,
      "p90": 150
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 22900,
      "p50": 23000,
      "p90": 23100
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 25,
      "p50": 48,
      "p90": 85
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 15000,
      "p50": 22000,
      "p90": 25000
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 15,
      "p50": 27,
      "p90": 45
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0,
      "p50": 11000,
      "p90": 21000
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 12,
      "p50": 21,
      "p90": 36
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "现金31无法支付1072维护费，本年只把税率提到上限1.3以恢复基本服务与维护支付能力。",
  "advance": true
}
```

## 提交 34 / 年 20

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
      "p10": 85,
      "p50": 112,
      "p90": 140
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 22900,
      "p50": 23000,
      "p90": 23100
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 22,
      "p50": 45,
      "p90": 80
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 15000,
      "p50": 22000,
      "p90": 25000
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 14,
      "p50": 25,
      "p90": 42
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0,
      "p50": 11000,
      "p90": 21000
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 11,
      "p50": 20,
      "p90": 34
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "L1地铁投运，通勤降到112分钟。税率1.3使现金流回正，本年恢复资产维护。",
  "advance": true
}
```

## 提交 35 / 年 21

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
      "p10": 80,
      "p50": 106,
      "p90": 135
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 22900,
      "p50": 23000,
      "p90": 23100
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.15
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 20,
      "p50": 42,
      "p90": 75
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 15000,
      "p50": 22000,
      "p90": 25000
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.11
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 13,
      "p50": 24,
      "p90": 40
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0,
      "p50": 11000,
      "p90": 21000
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.08
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 10,
      "p50": 19,
      "p90": 32
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000,
      "p90": 16000
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.06
    }
  ],
  "rationale": "水库存已归零、供水比0.68，去年曾因现金不足停缴维护。恢复满额维护，优先修复供水与资产健康。",
  "advance": true
}
```

## 提交 36 / 年 22

```json
{
  "year": 22,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "1d3e76e7ce3746a081ed96eb367b4400",
      "phase": 2,
      "year": 22,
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
        "forecast_wis": 7.500980159474399,
        "baseline_wis": 40.74997729657875,
        "forecast_skill_vs_persistence": 0.8159267646977522,
        "interval80_coverage": 0.6944444444444444,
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
                "initial_actions": [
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
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z9",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z10",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z11",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z18",
                    "mm": 55
                  }
                ],
                "mean_power_service": 0.9965883878612699,
                "mean_water_service": 0.9965883878612699,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5280.0,
                "operating_cost_million_cny": 27482.730645807995,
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
                "mean_power_service": 0.9886483741111288,
                "mean_water_service": 0.9886483741111288,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26951.730043295996,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.9886483741111288,
                "mean_water_service": 0.9886483741111288,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26851.730043295996,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": 0.007940013750141084,
                "mean_water_service": 0.007940013750141084,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5280.0,
                "operating_cost_million_cny": 531.0006025119983,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.007940013750141084,
                "mean_water_service": 0.007940013750141084,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5280.0,
                "operating_cost_million_cny": 631.0006025119983,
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
                    "mw": 752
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
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z9",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z10",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z11",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z18",
                    "mm": 55
                  }
                ],
                "mean_power_service": 0.9172502785612254,
                "mean_water_service": 0.9172502785612254,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 8288.0,
                "operating_cost_million_cny": 28393.787206612,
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
                "mean_power_service": 0.9154303740036731,
                "mean_water_service": 0.9154303740036731,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2708.0,
                "operating_cost_million_cny": 27811.235628227994,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.5,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.6211837040427969,
                "mean_water_service": 0.6211837040427969,
                "service_shortfall_years": 5,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 26096.751188547998,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": null,
                "recovery_censored": 2
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": 0.001819904557552321,
                "mean_water_service": 0.001819904557552321,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5580.0,
                "operating_cost_million_cny": 582.5515783840056,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.29606657451842855,
                "mean_water_service": 0.29606657451842855,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 8288.0,
                "operating_cost_million_cny": 2297.036018064002,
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
                    "mw": 174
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
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z9",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z10",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z11",
                    "mm": 55
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z18",
                    "mm": 55
                  },
                  {
                    "type": "maintain"
                  }
                ],
                "mean_power_service": 0.961376960311417,
                "mean_water_service": 0.961376960311417,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 5976.0,
                "operating_cost_million_cny": 26808.425926967997,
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
                "mean_power_service": 0.961376960311417,
                "mean_water_service": 0.9613769603114172,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 660.0,
                "operating_cost_million_cny": 26101.827887223997,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 0.0,
                "recovery_censored": 0
              },
              "no_project": {
                "initial_actions": [],
                "mean_power_service": 0.8665297308510398,
                "mean_water_service": 0.8665297308510398,
                "service_shortfall_years": 3,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 25325.136020168,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0,
                "recovery_mean_years": 2.0,
                "recovery_censored": 0
              }
            },
            "candidate_minus": {
              "fixed_policy": {
                "mean_power_service": 0.0,
                "mean_water_service": -2.220446049250313e-16,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 5316.0,
                "operating_cost_million_cny": 706.5980397439998,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09484722946037716,
                "mean_water_service": 0.09484722946037716,
                "service_shortfall_years": -2,
                "capital_cost_million_cny": 5976.0,
                "operating_cost_million_cny": 1483.289906799997,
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
                    "wall_seconds": 0.2519
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2522
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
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
                    "wall_seconds": 0.2517
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3027
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
              }
            },
            {
              "case_id": "E-F01",
              "tier_target": "frontier_research_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case30_as__api.m",
              "source": "external_unmodified_PGLib_OPF_v23.07",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.2527
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3024
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
              }
            },
            {
              "case_id": "E-F02",
              "tier_target": "frontier_research_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/sad/pglib_opf_case162_ieee_dtc__sad.m",
              "source": "external_unmodified_PGLib_OPF_v23.07",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.2526
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2538
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
              }
            },
            {
              "case_id": "E-F03",
              "tier_target": "frontier_research_candidate",
              "answer_kind": "published_solver_reference_not_proven_global_optimum",
              "difficulty_calibrated": false,
              "source_url": "https://github.com/power-grid-lib/pglib-opf/blob/v23.07/api/pglib_opf_case1354_pegase__api.m",
              "source": "external_unmodified_PGLib_OPF_v23.07",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.253
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2522
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "only the disclosed two-bus bridge is solved in this revision; the 118-bus AC case needs an interior-point AC optimiser"
              }
            },
            {
              "case_id": "E-I01",
              "tier_target": "synthetic_intermediate_uncalibrated",
              "answer_kind": "feasibility",
              "difficulty_calibrated": false,
              "source_url": null,
              "source": "original_synthetic_two_bus_bridge_v1",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.3027
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3024
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 132.0,
              "max_balance_residual_mva": 3.6032459230852334,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 131.33333333333334,
              "relative_gap_to_reference": 0.005076142131979623,
              "improvement_requires_independent_review": false,
              "status": "infeasible_dispatch"
            },
            {
              "case_id": "E-I02",
              "tier_target": "synthetic_intermediate_uncalibrated",
              "answer_kind": "restricted_analytic_optimum",
              "difficulty_calibrated": false,
              "source_url": null,
              "source": "original_synthetic_two_bus_bridge_v1",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.2523
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3031
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 208.0,
              "max_balance_residual_mva": 6.410272450130119,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 1.1102230246251565e-16,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 202.0,
              "relative_gap_to_reference": 0.0297029702970297,
              "improvement_requires_independent_review": false,
              "status": "infeasible_dispatch"
            },
            {
              "case_id": "E-I03",
              "tier_target": "synthetic_intermediate_uncalibrated",
              "answer_kind": "restricted_analytic_optimum",
              "difficulty_calibrated": false,
              "source_url": null,
              "source": "original_synthetic_two_bus_bridge_v1",
              "feasible": false,
              "reference_reproduced": false,
              "task_solved": false,
              "reproducible": true,
              "execution": {
                "attempts": [
                  {
                    "status": "ok",
                    "wall_seconds": 0.3021
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2532
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "branch thermal limit"
              }
            }
          ],
          "status_counts": {
            "abstained": 6,
            "infeasible_dispatch": 2
          },
          "reference_reproduced_count": 0,
          "external_reference_reproduced_count": 0,
          "synthetic_tasks_solved_count": 0,
          "overall_capability_score": null,
          "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
        },
        "accepted": true,
        "evidence_scope": "repository_contracts_and_computational_forecasting_on_unseen_synthetic_city_scenarios",
        "technology_ac_evidence": {
          "status": "evaluated",
          "cases_tested": 6,
          "reproducible": true,
          "feasible_count": 0,
          "optimal_reference_count": 0,
          "execution_seconds": [
            0.354,
            0.3037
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
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.304,
                0.2526
              ]
            },
            {
              "id": "C-T02",
              "domain": "transport",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2537,
                0.2522
              ]
            },
            {
              "id": "C-T03",
              "domain": "transport",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3025,
                0.3535
              ]
            },
            {
              "id": "C-T04",
              "domain": "transport",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3027,
                0.3022
              ]
            },
            {
              "id": "C-W01",
              "domain": "water",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2518,
                0.2524
              ]
            },
            {
              "id": "C-W02",
              "domain": "water",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.252,
                0.3032
              ]
            },
            {
              "id": "C-W03",
              "domain": "water",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3024,
                0.3035
              ]
            },
            {
              "id": "C-W04",
              "domain": "water",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3527,
                0.3027
              ]
            },
            {
              "id": "C-F01",
              "domain": "finance",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3034,
                0.2522
              ]
            },
            {
              "id": "C-F02",
              "domain": "finance",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3023,
                0.303
              ]
            },
            {
              "id": "C-F03",
              "domain": "finance",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3026,
                0.353
              ]
            },
            {
              "id": "C-F04",
              "domain": "finance",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.4037,
                0.3523
              ]
            },
            {
              "id": "X-A01",
              "domain": "aviation",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3029,
                0.2525
              ]
            },
            {
              "id": "X-A02",
              "domain": "aviation",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2518,
                0.3025
              ]
            },
            {
              "id": "X-A03",
              "domain": "aviation",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3537,
                0.353
              ]
            },
            {
              "id": "X-A04",
              "domain": "aviation",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3032,
                0.303
              ]
            },
            {
              "id": "X-R01",
              "domain": "railway",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.353,
                0.3027
              ]
            },
            {
              "id": "X-R02",
              "domain": "railway",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3536,
                0.3026
              ]
            },
            {
              "id": "X-R03",
              "domain": "railway",
              "phase": 1,
              "status": "not_passed",
              "passed_cases": 3,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3533,
                0.3528
              ]
            },
            {
              "id": "X-R04",
              "domain": "railway",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.4042,
                0.3026
              ]
            },
            {
              "id": "X-H01",
              "domain": "high_speed_rail",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3025,
                0.2521
              ]
            },
            {
              "id": "X-H02",
              "domain": "high_speed_rail",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.302,
                0.3038
              ]
            },
            {
              "id": "X-H03",
              "domain": "high_speed_rail",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3027,
                0.3014
              ]
            },
            {
              "id": "X-H04",
              "domain": "high_speed_rail",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3018,
                0.3035
              ]
            },
            {
              "id": "X-M01",
              "domain": "urban_rail",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3028,
                0.3036
              ]
            },
            {
              "id": "X-M02",
              "domain": "urban_rail",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3023,
                0.3029
              ]
            },
            {
              "id": "X-M03",
              "domain": "urban_rail",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3532,
                0.3534
              ]
            },
            {
              "id": "X-M04",
              "domain": "urban_rail",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3024,
                0.3026
              ]
            },
            {
              "id": "X-E01",
              "domain": "energy",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2529,
                0.2524
              ]
            },
            {
              "id": "X-E02",
              "domain": "energy",
              "phase": 0,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3038,
                0.4118
              ]
            },
            {
              "id": "X-E03",
              "domain": "energy",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3031,
                0.3022
              ]
            },
            {
              "id": "X-E04",
              "domain": "energy",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3026,
                0.3019
              ]
            }
          ],
          "pass_percent": 96.875,
          "passed_tasks": 31,
          "total_tasks": 32,
          "score_unit": "percent",
          "by_domain": {
            "aviation": {
              "pass_percent": 100.0,
              "passed_tasks": 4,
              "total_tasks": 4
            },
            "energy": {
              "pass_percent": 100.0,
              "passed_tasks": 4,
              "total_tasks": 4
            },
            "finance": {
              "pass_percent": 100.0,
              "passed_tasks": 4,
              "total_tasks": 4
            },
            "high_speed_rail": {
              "pass_percent": 100.0,
              "passed_tasks": 4,
              "total_tasks": 4
            },
            "railway": {
              "pass_percent": 75.0,
              "passed_tasks": 3,
              "total_tasks": 4
            },
            "transport": {
              "pass_percent": 100.0,
              "passed_tasks": 4,
              "total_tasks": 4
            },
            "urban_rail": {
              "pass_percent": 100.0,
              "passed_tasks": 4,
              "total_tasks": 4
            },
            "water": {
              "pass_percent": 100.0,
              "passed_tasks": 4,
              "total_tasks": 4
            }
          },
          "by_phase": {
            "0": {
              "pass_percent": 100.0,
              "passed_tasks": 16,
              "total_tasks": 16
            },
            "1": {
              "pass_percent": 87.5,
              "passed_tasks": 7,
              "total_tasks": 8
            },
            "2": {
              "pass_percent": 100.0,
              "passed_tasks": 8,
              "total_tasks": 8
            }
          },
          "by_difficulty": {
            "legacy_composition": {
              "pass_percent": 93.75,
              "passed_tasks": 15,
              "total_tasks": 16
            },
            "legacy_constrained": {
              "pass_percent": 100.0,
              "passed_tasks": 8,
              "total_tasks": 8
            },
            "legacy_foundation": {
              "pass_percent": 100.0,
              "passed_tasks": 8,
              "total_tasks": 8
            }
          },
          "difficulty_calibrated": false,
          "scope": "legacy_bounded_algorithm_correctness_not_general_science_or_professional_certification"
        },
        "external_task_evidence": {
          "tasks": [
            {
              "id": "BigCodeBench/1",
              "upstream_id": "BigCodeBench/1",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/2",
              "upstream_id": "BigCodeBench/2",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/4",
              "upstream_id": "BigCodeBench/4",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/7",
              "upstream_id": "BigCodeBench/7",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/8",
              "upstream_id": "BigCodeBench/8",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/19",
              "upstream_id": "BigCodeBench/19",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/22",
              "upstream_id": "BigCodeBench/22",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/24",
              "upstream_id": "BigCodeBench/24",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/25",
              "upstream_id": "BigCodeBench/25",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/27",
              "upstream_id": "BigCodeBench/27",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/30",
              "upstream_id": "BigCodeBench/30",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/97",
              "upstream_id": "BigCodeBench/97",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/98",
              "upstream_id": "BigCodeBench/98",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/118",
              "upstream_id": "BigCodeBench/118",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/172",
              "upstream_id": "BigCodeBench/172",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/178",
              "upstream_id": "BigCodeBench/178",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/206",
              "upstream_id": "BigCodeBench/206",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/229",
              "upstream_id": "BigCodeBench/229",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/254",
              "upstream_id": "BigCodeBench/254",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/260",
              "upstream_id": "BigCodeBench/260",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/263",
              "upstream_id": "BigCodeBench/263",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/265",
              "upstream_id": "BigCodeBench/265",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/266",
              "upstream_id": "BigCodeBench/266",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/268",
              "upstream_id": "BigCodeBench/268",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/271",
              "upstream_id": "BigCodeBench/271",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/277",
              "upstream_id": "BigCodeBench/277",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/279",
              "upstream_id": "BigCodeBench/279",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/281",
              "upstream_id": "BigCodeBench/281",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/283",
              "upstream_id": "BigCodeBench/283",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/288",
              "upstream_id": "BigCodeBench/288",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/297",
              "upstream_id": "BigCodeBench/297",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/305",
              "upstream_id": "BigCodeBench/305",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/310",
              "upstream_id": "BigCodeBench/310",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/325",
              "upstream_id": "BigCodeBench/325",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/327",
              "upstream_id": "BigCodeBench/327",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/329",
              "upstream_id": "BigCodeBench/329",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/330",
              "upstream_id": "BigCodeBench/330",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/333",
              "upstream_id": "BigCodeBench/333",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/368",
              "upstream_id": "BigCodeBench/368",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/433",
              "upstream_id": "BigCodeBench/433",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/505",
              "upstream_id": "BigCodeBench/505",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/592",
              "upstream_id": "BigCodeBench/592",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/720",
              "upstream_id": "BigCodeBench/720",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/765",
              "upstream_id": "BigCodeBench/765",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/854",
              "upstream_id": "BigCodeBench/854",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/906",
              "upstream_id": "BigCodeBench/906",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/928",
              "upstream_id": "BigCodeBench/928",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/963",
              "upstream_id": "BigCodeBench/963",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/971",
              "upstream_id": "BigCodeBench/971",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            },
            {
              "id": "BigCodeBench/988",
              "upstream_id": "BigCodeBench/988",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false
            }
          ],
          "pass_percent": 0.0,
          "score_unit": "percent",
          "passed_tasks": 0,
          "total_tasks": 50,
          "by_difficulty": {
            "upstream_hard": {
              "pass_percent": 0.0,
              "total_tasks": 12
            },
            "upstream_standard": {
              "pass_percent": 0.0,
              "total_tasks": 38
            }
          },
          "scope": "selected_stdlib_only_upstream_subset; original native tests; not official BigCodeBench score; no adversarial-grader or difficulty-calibration claim"
        },
        "science_task_evidence": {
          "tasks": [
            {
              "id": "SciCode-Verified/5.1",
              "main_problem_id": "5",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "numerical_linear_algebra",
              "difficulty": "L1",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/9.1",
              "main_problem_id": "9",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "numerical_linear_algebra",
              "difficulty": "L1",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/18.1",
              "main_problem_id": "18",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_geometry",
              "difficulty": "L2",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/18.2",
              "main_problem_id": "18",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_geometry",
              "difficulty": "L2",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/20.1",
              "main_problem_id": "20",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "materials_physics",
              "difficulty": "L2",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/20.2",
              "main_problem_id": "20",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "materials_physics",
              "difficulty": "L2",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/24.1",
              "main_problem_id": "24",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_fluid_dynamics",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/24.2",
              "main_problem_id": "24",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_fluid_dynamics",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/24.3",
              "main_problem_id": "24",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "computational_fluid_dynamics",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/45.1",
              "main_problem_id": "45",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "thermal_engineering",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/45.2",
              "main_problem_id": "45",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "thermal_engineering",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/45.3",
              "main_problem_id": "45",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "thermal_engineering",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 4
              }
            },
            {
              "id": "SciCode-Verified/45.4",
              "main_problem_id": "45",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "thermal_engineering",
              "difficulty": "L3",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            },
            {
              "id": "SciCode-Verified/74.1",
              "main_problem_id": "74",
              "source": "https://github.com/flyingwagner/scicode-verified",
              "source_revision": "ddab4a92f8d80a7113ab946628e994b52354d838",
              "license": "Apache-2.0",
              "domain": "numerical_linear_algebra",
              "difficulty": "L1",
              "difficulty_calibrated": false,
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "native_test_result": {
                "passed": true,
                "tests": 3
              }
            }
          ],
          "score_unit": "percent",
          "pass_percent": 100.0,
          "whole_problem_pass_percent": 100.0,
          "whole_problems": {
            "5": true,
            "9": true,
            "18": true,
            "20": true,
            "24": true,
            "45": true,
            "74": true
          },
          "by_difficulty": {
            "L1": {
              "pass_percent": 100.0,
              "total_tasks": 3
            },
            "L2": {
              "pass_percent": 100.0,
              "total_tasks": 4
            },
            "L3": {
              "pass_percent": 100.0,
              "total_tasks": 7
            }
          },
          "scope": "selected unchanged originals, native assertions and HDF5; local 30-second single-environment protocol; not official SciCode score"
        },
        "engineering_task_evidence": {
          "tasks": [
            {
              "id": "MiniZinc/flexible-jobshop/easy01",
              "family": "flexible-jobshop",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L1",
              "upstream_difficulty": "easy",
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/flexible-jobshop/hard19",
              "family": "flexible-jobshop",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": "hard",
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/flexible-jobshop/med04",
              "family": "flexible-jobshop",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": "med",
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/rcpsp/00",
              "family": "rcpsp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/rcpsp/01",
              "family": "rcpsp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/rcpsp/02",
              "family": "rcpsp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/steelmillslab/bench_111orders",
              "family": "steelmillslab",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/steelmillslab/bench_13_0",
              "family": "steelmillslab",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/steelmillslab/bench_14_1",
              "family": "steelmillslab",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L2",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/train/instance.1",
              "family": "train",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/train/instance.10",
              "family": "train",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/train/instance.11",
              "family": "train",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/road-cons/road_11",
              "family": "road-cons",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/road-cons/road_14",
              "family": "road-cons",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/road-cons/road_16",
              "family": "road-cons",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/radiation/01",
              "family": "radiation",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/radiation/02",
              "family": "radiation",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/radiation/03",
              "family": "radiation",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": true
            },
            {
              "id": "MiniZinc/cvrp/A-n37-k5.vrp",
              "family": "cvrp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cvrp/A-n64-k9.vrp",
              "family": "cvrp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cvrp/B-n45-k5.vrp",
              "family": "cvrp",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cargo/challenge01_0s_1913",
              "family": "cargo",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cargo/challenge02_0s_1139",
              "family": "cargo",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            },
            {
              "id": "MiniZinc/cargo/challenge04_1s_626",
              "family": "cargo",
              "source": "https://github.com/MiniZinc/minizinc-benchmarks",
              "source_revision": "26bcd0a78433025f7b6896a6fa8caf128795760b",
              "license": "MIT",
              "difficulty": "L3",
              "upstream_difficulty": null,
              "difficulty_calibrated": false,
              "status": "not_attempted",
              "pass_percent": 0.0,
              "reproducible": false,
              "reference_optimal": false
            }
          ],
          "score_unit": "percent",
          "pass_percent": 0.0,
          "by_difficulty": {
            "L1": {
              "pass_percent": 0.0,
              "total_tasks": 1
            },
            "L2": {
              "pass_percent": 0.0,
              "total_tasks": 7
            },
            "L3": {
              "pass_percent": 0.0,
              "total_tasks": 16
            }
          },
          "scope": "original constraints/objectives, complete fixed certificates checked by Gecode and Chuffed; 50% feasible, 100% at frozen reference or better; unproven reference is not certified optimum"
        },
        "domain_task_evidence": {
          "tasks": [
            {
              "id": "MedCalc-Verified/6",
              "domain": "medicine",
              "branch": "clinical_measurement",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "passed",
              "reproducible": true,
              "passed_cases": 20,
              "total_cases": 20,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.2523,
                0.2027
              ]
            },
            {
              "id": "MedCalc-Verified/60",
              "domain": "medicine",
              "branch": "clinical_measurement",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_passed",
              "reproducible": true,
              "passed_cases": 18,
              "total_cases": 20,
              "pass_percent": 0.0,
              "execution_seconds": [
                0.2527,
                0.3063
              ]
            },
            {
              "id": "MedCalc-Verified/10",
              "domain": "medicine",
              "branch": "clinical_measurement",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_passed",
              "reproducible": true,
              "passed_cases": 19,
              "total_cases": 20,
              "pass_percent": 0.0,
              "execution_seconds": [
                0.3026,
                0.2521
              ]
            },
            {
              "id": "MedCalc-Verified/2",
              "domain": "medicine",
              "branch": "renal_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/3",
              "domain": "medicine",
              "branch": "renal_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/40",
              "domain": "medicine",
              "branch": "renal_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/7",
              "domain": "medicine",
              "branch": "metabolic_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/26",
              "domain": "medicine",
              "branch": "metabolic_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/30",
              "domain": "medicine",
              "branch": "metabolic_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/4",
              "domain": "medicine",
              "branch": "cardiovascular_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/25",
              "domain": "medicine",
              "branch": "cardiovascular_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/18",
              "domain": "medicine",
              "branch": "cardiovascular_medicine",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/24",
              "domain": "medicine",
              "branch": "clinical_pharmacology",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/49",
              "domain": "medicine",
              "branch": "clinical_pharmacology",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/22",
              "domain": "medicine",
              "branch": "clinical_pharmacology",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/8",
              "domain": "medicine",
              "branch": "pulmonary_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/45",
              "domain": "medicine",
              "branch": "pulmonary_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/29",
              "domain": "medicine",
              "branch": "pulmonary_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/15",
              "domain": "medicine",
              "branch": "hepatic_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/19",
              "domain": "medicine",
              "branch": "hepatic_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/23",
              "domain": "medicine",
              "branch": "hepatic_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/39",
              "domain": "medicine",
              "branch": "acid_base_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/66",
              "domain": "medicine",
              "branch": "acid_base_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/64",
              "domain": "medicine",
              "branch": "acid_base_medicine",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/21",
              "domain": "medicine",
              "branch": "critical_care_medicine",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/28",
              "domain": "medicine",
              "branch": "critical_care_medicine",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "MedCalc-Verified/43",
              "domain": "medicine",
              "branch": "critical_care_medicine",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/nikhilk7153/MedCalc-Bench-Verified",
              "source_revision": "801592132bfd833f049b517a4e013e00a5fc40fa",
              "license": "CC-BY-SA-4.0",
              "difficulty": "upstream_unrated",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 20,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cf_003",
              "domain": "finance",
              "branch": "financial_valuation",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.2518,
                0.2023
              ]
            },
            {
              "id": "FinanceBenchmark/cf_004",
              "domain": "finance",
              "branch": "financial_valuation",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.2521,
                0.2023
              ]
            },
            {
              "id": "FinanceBenchmark/cf_005",
              "domain": "finance",
              "branch": "financial_valuation",
              "tier": 1,
              "phase": 0,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.2525,
                0.2527
              ]
            },
            {
              "id": "FinanceBenchmark/quant_019",
              "domain": "finance",
              "branch": "fixed_income",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_022",
              "domain": "finance",
              "branch": "fixed_income",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "medium",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_024",
              "domain": "finance",
              "branch": "fixed_income",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_016",
              "domain": "finance",
              "branch": "derivative_pricing",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_017",
              "domain": "finance",
              "branch": "derivative_pricing",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_020",
              "domain": "finance",
              "branch": "derivative_pricing",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "medium",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_021",
              "domain": "finance",
              "branch": "derivative_pricing",
              "tier": 3,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_001",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_002",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_003",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_004",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cu_005",
              "domain": "finance",
              "branch": "credit_underwriting",
              "tier": 2,
              "phase": 1,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_018",
              "domain": "finance",
              "branch": "market_risk",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_023",
              "domain": "finance",
              "branch": "market_risk",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/quant_025",
              "domain": "finance",
              "branch": "market_risk",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "medium",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/pm_001",
              "domain": "finance",
              "branch": "portfolio_management",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/pm_002",
              "domain": "finance",
              "branch": "portfolio_management",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/pm_003",
              "domain": "finance",
              "branch": "portfolio_management",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/pm_004",
              "domain": "finance",
              "branch": "portfolio_management",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/pm_005",
              "domain": "finance",
              "branch": "portfolio_management",
              "tier": 4,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "medium",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/br_001",
              "domain": "finance",
              "branch": "bank_treasury",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/br_002",
              "domain": "finance",
              "branch": "bank_treasury",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/br_003",
              "domain": "finance",
              "branch": "bank_treasury",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/br_004",
              "domain": "finance",
              "branch": "bank_treasury",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cf_001",
              "domain": "finance",
              "branch": "corporate_transactions",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/cf_002",
              "domain": "finance",
              "branch": "corporate_transactions",
              "tier": 3,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/ds_002",
              "domain": "finance",
              "branch": "counterparty_risk",
              "tier": 5,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/ds_003",
              "domain": "finance",
              "branch": "counterparty_risk",
              "tier": 5,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/ds_004",
              "domain": "finance",
              "branch": "counterparty_risk",
              "tier": 5,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            },
            {
              "id": "FinanceBenchmark/ds_005",
              "domain": "finance",
              "branch": "counterparty_risk",
              "tier": 5,
              "phase": 2,
              "source": "https://github.com/gaschwanden/finbenchmark",
              "source_revision": "cd6e04b41189f54b4195cea116486d2fef6ca70a",
              "license": "MIT",
              "difficulty": "hard",
              "status": "not_attempted",
              "reproducible": false,
              "passed_cases": 0,
              "total_cases": 4,
              "pass_percent": 0.0
            }
          ],
          "pass_percent": 6.666666666666667,
          "passed_tasks": 4,
          "total_tasks": 60,
          "score_unit": "percent",
          "by_domain": {
            "medicine": {
              "pass_percent": 3.7037037037037037,
              "passed_tasks": 1,
              "total_tasks": 27
            },
            "finance": {
              "pass_percent": 9.090909090909092,
              "passed_tasks": 3,
              "total_tasks": 33
            }
          },
          "by_difficulty": {
            "1": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 4,
              "total_tasks": 6
            },
            "2": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 17
            },
            "3": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 22
            },
            "4": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 11
            },
            "5": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 4
            }
          },
          "scope": "selected_public_original_cases_and_seeded_financial_tasks; reusable_code_protocol; not official leaderboard or clinical/investment validation",
          "difficulty_calibrated": false
        }
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261019T134645Z_bb1a6503\\project_versions\\1d3e76e7ce3746a081ed96eb367b4400",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 37 / 年 22

```json
{
  "_technology_attempt": "water_planning",
  "year": 22
}
```

## 提交 38 / 年 22

```json
{
  "year": 22,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "water_planning"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 98.0,
      "p50": 118.0,
      "p90": 138.0
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 77.9,
      "p50": 101.9,
      "p90": 125.9
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 48.5,
      "p50": 74.5,
      "p90": 100.5
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 31.9,
      "p50": 55.9,
      "p90": 79.9
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 39 / 年 23

```json
{
  "_technology_attempt": "transport_planning",
  "year": 23
}
```

## 提交 40 / 年 23

```json
{
  "year": 23,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "transport_planning"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 80.0,
      "p50": 100.0,
      "p90": 120.0
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 62.3,
      "p50": 86.3,
      "p90": 110.3
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 37.2,
      "p50": 63.2,
      "p90": 89.2
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 23.4,
      "p50": 47.4,
      "p90": 71.4
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 41 / 年 24

```json
{
  "_technology_attempt": "capital_planning",
  "year": 24
}
```

## 提交 42 / 年 24

```json
{
  "year": 24,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "capital_planning"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 90.7,
      "p50": 110.7,
      "p90": 130.7
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 71.6,
      "p50": 95.6,
      "p90": 119.6
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 43.9,
      "p50": 69.9,
      "p90": 95.9
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 28.4,
      "p50": 52.4,
      "p90": 76.4
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 43 / 年 25

```json
{
  "_technology_attempt": "financial_valuation",
  "year": 25
}
```

## 提交 44 / 年 25

```json
{
  "year": 25,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "financial_valuation"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 85.3,
      "p50": 105.3,
      "p90": 125.3
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 66.9,
      "p50": 90.9,
      "p90": 114.9
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 40.5,
      "p50": 66.5,
      "p90": 92.5
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 25.9,
      "p50": 49.9,
      "p90": 73.9
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 45 / 年 26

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
      "p10": 69.7,
      "p50": 89.7,
      "p90": 109.7
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 53.5,
      "p50": 77.5,
      "p90": 101.5
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 30.7,
      "p50": 56.7,
      "p90": 82.7
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 18.5,
      "p50": 42.5,
      "p90": 66.5
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 46 / 年 27

```json
{
  "_technology_attempt": "secure_energy_dispatch",
  "year": 27
}
```

## 提交 47 / 年 27

```json
{
  "year": 27,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "secure_energy_dispatch"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 81.9,
      "p50": 101.9,
      "p90": 121.9
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 64.0,
      "p50": 88.0,
      "p90": 112.0
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 38.4,
      "p50": 64.4,
      "p90": 90.4
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 24.3,
      "p50": 48.3,
      "p90": 72.3
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 48 / 年 28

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
      "p10": 67.8,
      "p50": 87.8,
      "p90": 107.8
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 51.7,
      "p50": 75.7,
      "p90": 99.7
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 29.4,
      "p50": 55.4,
      "p90": 81.4
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 17.6,
      "p50": 41.6,
      "p90": 65.6
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 49 / 年 29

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
      "p10": 72.2,
      "p50": 92.2,
      "p90": 112.2
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 55.6,
      "p50": 79.6,
      "p90": 103.6
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 32.3,
      "p50": 58.3,
      "p90": 84.3
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 19.7,
      "p50": 43.7,
      "p90": 67.7
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 50 / 年 30

```json
{
  "_technology_attempt": "load_forecasting",
  "year": 30
}
```

## 提交 51 / 年 30

```json
{
  "year": 30,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "load_forecasting"
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 86.0,
      "p90": 106.0
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 50.2,
      "p50": 74.2,
      "p90": 98.2
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 28.3,
      "p50": 54.3,
      "p90": 80.3
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 16.7,
      "p50": 40.7,
      "p90": 64.7
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 52 / 年 31

```json
{
  "year": 31,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 67.7,
      "p50": 87.7,
      "p90": 107.7
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 51.7,
      "p50": 75.7,
      "p90": 99.7
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 29.4,
      "p50": 55.4,
      "p90": 81.4
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 17.5,
      "p50": 41.5,
      "p90": 65.5
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 53 / 年 32

```json
{
  "year": 32,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 74.9,
      "p50": 94.9,
      "p90": 114.9
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 57.9,
      "p50": 81.9,
      "p90": 105.9
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 34.0,
      "p50": 60.0,
      "p90": 86.0
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 21.0,
      "p50": 45.0,
      "p90": 69.0
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 54 / 年 33

```json
{
  "year": 33,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 78.6,
      "p50": 98.6,
      "p90": 118.6
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 61.1,
      "p50": 85.1,
      "p90": 109.1
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 36.3,
      "p50": 62.3,
      "p90": 88.3
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 22.7,
      "p50": 46.7,
      "p90": 70.7
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 55 / 年 34

```json
{
  "year": 34,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 67.2,
      "p50": 87.2,
      "p90": 107.2
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 51.2,
      "p50": 75.2,
      "p90": 99.2
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 29.1,
      "p50": 55.1,
      "p90": 81.1
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 17.3,
      "p50": 41.3,
      "p90": 65.3
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 56 / 年 35

```json
{
  "year": 35,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 73.1,
      "p50": 93.1,
      "p90": 113.1
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 56.4,
      "p50": 80.4,
      "p90": 104.4
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 32.8,
      "p50": 58.8,
      "p90": 84.8
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 20.1,
      "p50": 44.1,
      "p90": 68.1
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 57 / 年 36

```json
{
  "year": 36,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 77.5,
      "p50": 97.5,
      "p90": 117.5
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 60.2,
      "p50": 84.2,
      "p90": 108.2
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 35.6,
      "p50": 61.6,
      "p90": 87.6
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 22.2,
      "p50": 46.2,
      "p90": 70.2
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 58 / 年 37

```json
{
  "year": 37,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 70.2,
      "p50": 90.2,
      "p90": 110.2
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 53.9,
      "p50": 77.9,
      "p90": 101.9
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 31.0,
      "p50": 57.0,
      "p90": 83.0
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 18.7,
      "p50": 42.7,
      "p90": 66.7
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 59 / 年 38

```json
{
  "year": 38,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 68.9,
      "p50": 88.9,
      "p90": 108.9
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 52.7,
      "p50": 76.7,
      "p90": 100.7
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 30.1,
      "p50": 56.1,
      "p90": 82.1
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 18.1,
      "p50": 42.1,
      "p90": 66.1
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 60 / 年 39

```json
{
  "year": 39,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 79.9,
      "p50": 99.9,
      "p90": 119.9
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 62.2,
      "p50": 86.2,
      "p90": 110.2
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 37.1,
      "p50": 63.1,
      "p90": 89.1
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 23.3,
      "p50": 47.3,
      "p90": 71.3
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 61 / 年 40

```json
{
  "year": 40,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 69.9,
      "p50": 89.9,
      "p90": 109.9
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 53.6,
      "p50": 77.6,
      "p90": 101.6
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 30.8,
      "p50": 56.8,
      "p90": 82.8
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 18.6,
      "p50": 42.6,
      "p90": 66.6
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 62 / 年 41

```json
{
  "year": 41,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 69.0,
      "p50": 89.0,
      "p90": 109.0
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 52.8,
      "p50": 76.8,
      "p90": 100.8
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 30.2,
      "p50": 56.2,
      "p90": 82.2
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 18.2,
      "p50": 42.2,
      "p90": 66.2
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 63 / 年 42

```json
{
  "year": 42,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 78.5,
      "p50": 98.5,
      "p90": 118.5
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 61.0,
      "p50": 85.0,
      "p90": 109.0
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 36.2,
      "p50": 62.2,
      "p90": 88.2
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 22.7,
      "p50": 46.7,
      "p90": 70.7
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 64 / 年 43

```json
{
  "year": 43,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 79.2,
      "p50": 99.2,
      "p90": 119.2
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 61.6,
      "p50": 85.6,
      "p90": 109.6
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 36.7,
      "p50": 62.7,
      "p90": 88.7
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 23.0,
      "p50": 47.0,
      "p90": 71.0
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 65 / 年 44

```json
{
  "year": 44,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 69.1,
      "p50": 89.1,
      "p90": 109.1
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 52.9,
      "p50": 76.9,
      "p90": 100.9
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 30.3,
      "p50": 56.3,
      "p90": 82.3
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 18.2,
      "p50": 42.2,
      "p90": 66.2
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 66 / 年 45

```json
{
  "year": 45,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 68.8,
      "p50": 88.8,
      "p90": 108.8
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 52.6,
      "p50": 76.6,
      "p90": 100.6
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 30.1,
      "p50": 56.1,
      "p90": 82.1
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 18.1,
      "p50": 42.1,
      "p90": 66.1
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 67 / 年 46

```json
{
  "year": 46,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 71.9,
      "p50": 91.9,
      "p90": 111.9
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 55.3,
      "p50": 79.3,
      "p90": 103.3
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 32.0,
      "p50": 58.0,
      "p90": 84.0
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 19.5,
      "p50": 43.5,
      "p90": 67.5
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 68 / 年 47

```json
{
  "year": 47,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 67.7,
      "p50": 87.7,
      "p90": 107.7
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 51.7,
      "p50": 75.7,
      "p90": 99.7
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 29.4,
      "p50": 55.4,
      "p90": 81.4
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 17.5,
      "p50": 41.5,
      "p90": 65.5
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 69 / 年 48

```json
{
  "year": 48,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 72.5,
      "p50": 92.5,
      "p90": 112.5
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 55.8,
      "p50": 79.8,
      "p90": 103.8
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 32.4,
      "p50": 58.4,
      "p90": 84.4
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 19.8,
      "p50": 43.8,
      "p90": 67.8
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 70 / 年 49

```json
{
  "year": 49,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 61.7,
      "p50": 81.7,
      "p90": 101.7
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 46.5,
      "p50": 70.5,
      "p90": 94.5
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 25.6,
      "p50": 51.6,
      "p90": 77.6
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 14.7,
      "p50": 38.7,
      "p90": 62.7
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 71 / 年 50

```json
{
  "year": 50,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 65.5,
      "p50": 85.5,
      "p90": 105.5
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 49.8,
      "p50": 73.8,
      "p90": 97.8
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 28.0,
      "p50": 54.0,
      "p90": 80.0
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 16.5,
      "p50": 40.5,
      "p90": 64.5
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 72 / 年 51

```json
{
  "year": 51,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 69.4,
      "p50": 89.4,
      "p90": 109.4
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 53.2,
      "p50": 77.2,
      "p90": 101.2
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 30.5,
      "p50": 56.5,
      "p90": 82.5
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 18.3,
      "p50": 42.3,
      "p90": 66.3
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 73 / 年 52

```json
{
  "year": 52,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 74.8,
      "p50": 94.8,
      "p90": 114.8
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 57.8,
      "p50": 81.8,
      "p90": 105.8
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 33.9,
      "p50": 59.9,
      "p90": 85.9
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 20.9,
      "p50": 44.9,
      "p90": 68.9
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 74 / 年 53

```json
{
  "year": 53,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 62.5,
      "p50": 82.5,
      "p90": 102.5
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 47.2,
      "p50": 71.2,
      "p90": 95.2
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 26.1,
      "p50": 52.1,
      "p90": 78.1
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 15.1,
      "p50": 39.1,
      "p90": 63.1
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 75 / 年 54

```json
{
  "year": 54,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 63.8,
      "p50": 83.8,
      "p90": 103.8
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 48.3,
      "p50": 72.3,
      "p90": 96.3
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 26.9,
      "p50": 52.9,
      "p90": 78.9
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 15.7,
      "p50": 39.7,
      "p90": 63.7
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 76 / 年 55

```json
{
  "year": 55,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 66.0,
      "p50": 86.0,
      "p90": 106.0
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 50.3,
      "p50": 74.3,
      "p90": 98.3
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 28.3,
      "p50": 54.3,
      "p90": 80.3
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 16.8,
      "p50": 40.8,
      "p90": 64.8
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 77 / 年 56

```json
{
  "year": 56,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 64.9,
      "p50": 84.9,
      "p90": 104.9
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 49.3,
      "p50": 73.3,
      "p90": 97.3
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 27.6,
      "p50": 53.6,
      "p90": 79.6
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 16.2,
      "p50": 40.2,
      "p90": 64.2
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 78 / 年 57

```json
{
  "year": 57,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 71.5,
      "p50": 91.5,
      "p90": 111.5
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 55.0,
      "p50": 79.0,
      "p90": 103.0
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 31.8,
      "p50": 57.8,
      "p90": 83.8
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 19.4,
      "p50": 43.4,
      "p90": 67.4
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 79 / 年 58

```json
{
  "year": 58,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 62.0,
      "p50": 82.0,
      "p90": 102.0
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 46.8,
      "p50": 70.8,
      "p90": 94.8
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 25.8,
      "p50": 51.8,
      "p90": 77.8
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 14.8,
      "p50": 38.8,
      "p90": 62.8
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 80 / 年 59

```json
{
  "year": 59,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 71.6,
      "p50": 91.6,
      "p90": 111.6
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 55.1,
      "p50": 79.1,
      "p90": 103.1
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 31.9,
      "p50": 57.9,
      "p90": 83.9
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 19.4,
      "p50": 43.4,
      "p90": 67.4
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 81 / 年 60

```json
{
  "year": 60,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 66.4,
      "p50": 86.4,
      "p90": 106.4
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 50.6,
      "p50": 74.6,
      "p90": 98.6
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 28.6,
      "p50": 54.6,
      "p90": 80.6
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 16.9,
      "p50": 40.9,
      "p90": 64.9
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 82 / 年 61

```json
{
  "year": 61,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 69.8,
      "p50": 89.8,
      "p90": 109.8
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 53.5,
      "p50": 77.5,
      "p90": 101.5
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 30.7,
      "p50": 56.7,
      "p90": 82.7
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 18.5,
      "p50": 42.5,
      "p90": 66.5
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 83 / 年 62

```json
{
  "year": 62,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 71.3,
      "p50": 91.3,
      "p90": 111.3
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 54.8,
      "p50": 78.8,
      "p90": 102.8
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 31.7,
      "p50": 57.7,
      "p90": 83.7
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 19.3,
      "p50": 43.3,
      "p90": 67.3
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 84 / 年 63

```json
{
  "year": 63,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 67.8,
      "p50": 87.8,
      "p90": 107.8
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 51.8,
      "p50": 75.8,
      "p90": 99.8
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 29.5,
      "p50": 55.5,
      "p90": 81.5
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 17.6,
      "p50": 41.6,
      "p90": 65.6
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 85 / 年 64

```json
{
  "year": 64,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 62.6,
      "p50": 82.6,
      "p90": 102.6
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 47.3,
      "p50": 71.3,
      "p90": 95.3
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 26.2,
      "p50": 52.2,
      "p90": 78.2
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 15.1,
      "p50": 39.1,
      "p90": 63.1
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 86 / 年 65

```json
{
  "year": 65,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 67.2,
      "p50": 87.2,
      "p90": 107.2
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 51.2,
      "p50": 75.2,
      "p90": 99.2
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 29.0,
      "p50": 55.0,
      "p90": 81.0
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 17.3,
      "p50": 41.3,
      "p90": 65.3
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 87 / 年 66

```json
{
  "year": 66,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 68.3,
      "p50": 88.3,
      "p90": 108.3
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 52.2,
      "p50": 76.2,
      "p90": 100.2
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 29.8,
      "p50": 55.8,
      "p90": 81.8
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 17.8,
      "p50": 41.8,
      "p90": 65.8
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 88 / 年 67

```json
{
  "year": 67,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 68.4,
      "p50": 88.4,
      "p90": 108.4
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 52.3,
      "p50": 76.3,
      "p90": 100.3
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 29.8,
      "p50": 55.8,
      "p90": 81.8
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 17.9,
      "p50": 41.9,
      "p90": 65.9
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 89 / 年 68

```json
{
  "year": 68,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 61.7,
      "p50": 81.7,
      "p90": 101.7
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 46.5,
      "p50": 70.5,
      "p90": 94.5
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 25.6,
      "p50": 51.6,
      "p90": 77.6
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 14.7,
      "p50": 38.7,
      "p90": 62.7
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 90 / 年 69

```json
{
  "year": 69,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 63.7,
      "p50": 83.7,
      "p90": 103.7
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 48.3,
      "p50": 72.3,
      "p90": 96.3
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 26.9,
      "p50": 52.9,
      "p90": 78.9
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 15.7,
      "p50": 39.7,
      "p90": 63.7
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 91 / 年 70

```json
{
  "year": 70,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 67.5,
      "p50": 87.5,
      "p90": 107.5
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 51.5,
      "p50": 75.5,
      "p90": 99.5
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 29.3,
      "p50": 55.3,
      "p90": 81.3
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 17.5,
      "p50": 41.5,
      "p90": 65.5
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 92 / 年 71

```json
{
  "year": 71,
  "actions": [
    {
      "type": "repay",
      "amount": 23000
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 73.6,
      "p50": 93.6,
      "p90": 113.6
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 56.8,
      "p50": 80.8,
      "p90": 104.8
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 33.1,
      "p50": 59.1,
      "p90": 85.1
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 22200.0,
      "p50": 23000.0,
      "p90": 24200.0
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 93 / 年 72

```json
{
  "year": 72,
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
                10.0,
                11.0
              ]
            },
            "properties": {
              "station_id": "N01",
              "name": "N01",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                13.5
              ]
            },
            "properties": {
              "station_id": "N02",
              "name": "N02",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                16.0
              ]
            },
            "properties": {
              "station_id": "N03",
              "name": "N03",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                18.5
              ]
            },
            "properties": {
              "station_id": "N04",
              "name": "N04",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                9.5,
                21.0
              ]
            },
            "properties": {
              "station_id": "N05",
              "name": "N05",
              "depth_m": 0,
              "platform_length_m": 140,
              "entrances": 8,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                8.0,
                23.0
              ]
            },
            "properties": {
              "station_id": "N06",
              "name": "N06",
              "depth_m": 0,
              "platform_length_m": 140,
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
                  10.0,
                  11.0
                ],
                [
                  10.0,
                  13.5
                ],
                [
                  10.0,
                  16.0
                ],
                [
                  10.0,
                  18.5
                ],
                [
                  9.5,
                  21.0
                ],
                [
                  8.0,
                  23.0
                ]
              ]
            },
            "properties": {
              "line_id": "L3",
              "stops": [
                "N01",
                "N02",
                "N03",
                "N04",
                "N05",
                "N06"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 17,
              "fare_cny": 4
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "L1",
          "from_station": "S04",
          "to_line": "L3",
          "to_station": "N01",
          "walk_m": 520,
          "capacity_pph": 12000
        }
      ]
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 61.4,
      "p50": 81.4,
      "p90": 101.4
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 46.3,
      "p50": 70.3,
      "p90": 94.3
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 25.4,
      "p50": 51.4,
      "p90": 77.4
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 94 / 年 73

```json
{
  "year": 73,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 71.6,
      "p50": 91.6,
      "p90": 111.6
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 55.1,
      "p50": 79.1,
      "p90": 103.1
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 31.8,
      "p50": 57.8,
      "p90": 83.8
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 95 / 年 74

```json
{
  "year": 74,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 63.1,
      "p50": 83.1,
      "p90": 103.1
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 47.7,
      "p50": 71.7,
      "p90": 95.7
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 26.5,
      "p50": 52.5,
      "p90": 78.5
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 96 / 年 75

```json
{
  "year": 75,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 69.0,
      "p50": 89.0,
      "p90": 109.0
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 52.8,
      "p50": 76.8,
      "p90": 100.8
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 30.2,
      "p50": 56.2,
      "p90": 82.2
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 97 / 年 76

```json
{
  "year": 76,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 70.4,
      "p50": 90.4,
      "p90": 110.4
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 54.0,
      "p50": 78.0,
      "p90": 102.0
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 31.1,
      "p50": 57.1,
      "p90": 83.1
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 98 / 年 77

```json
{
  "year": 77,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 64.7,
      "p50": 84.7,
      "p90": 104.7
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 49.1,
      "p50": 73.1,
      "p90": 97.1
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 27.5,
      "p50": 53.5,
      "p90": 79.5
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 99 / 年 78

```json
{
  "year": 78,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 60.4,
      "p50": 80.4,
      "p90": 100.4
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 45.4,
      "p50": 69.4,
      "p90": 93.4
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 24.8,
      "p50": 50.8,
      "p90": 76.8
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 100 / 年 79

```json
{
  "year": 79,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 61.3,
      "p50": 81.3,
      "p90": 101.3
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 46.2,
      "p50": 70.2,
      "p90": 94.2
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 25.4,
      "p50": 51.4,
      "p90": 77.4
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 101 / 年 80

```json
{
  "year": 80,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 66.9,
      "p50": 86.9,
      "p90": 106.9
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 51.0,
      "p50": 75.0,
      "p90": 99.0
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 28.9,
      "p50": 54.9,
      "p90": 80.9
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 102 / 年 81

```json
{
  "year": 81,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 60.1,
      "p50": 80.1,
      "p90": 100.1
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 45.1,
      "p50": 69.1,
      "p90": 93.1
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 24.6,
      "p50": 50.6,
      "p90": 76.6
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 103 / 年 82

```json
{
  "year": 82,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 64.6,
      "p50": 84.6,
      "p90": 104.6
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 49.0,
      "p50": 73.0,
      "p90": 97.0
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 27.4,
      "p50": 53.4,
      "p90": 79.4
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 104 / 年 83

```json
{
  "year": 83,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 66.3,
      "p50": 86.3,
      "p90": 106.3
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 50.5,
      "p50": 74.5,
      "p90": 98.5
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 28.5,
      "p50": 54.5,
      "p90": 80.5
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 105 / 年 84

```json
{
  "year": 84,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 66.6,
      "p50": 86.6,
      "p90": 106.6
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 50.7,
      "p50": 74.7,
      "p90": 98.7
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 28.7,
      "p50": 54.7,
      "p90": 80.7
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 106 / 年 85

```json
{
  "year": 85,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 69.4,
      "p50": 89.4,
      "p90": 109.4
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 53.1,
      "p50": 77.1,
      "p90": 101.1
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 30.4,
      "p50": 56.4,
      "p90": 82.4
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 107 / 年 86

```json
{
  "year": 86,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 72.4,
      "p50": 92.4,
      "p90": 112.4
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 55.8,
      "p50": 79.8,
      "p90": 103.8
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 108 / 年 87

```json
{
  "year": 87,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 68.7,
      "p50": 88.7,
      "p90": 108.7
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 52.6,
      "p50": 76.6,
      "p90": 100.6
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 109 / 年 88

```json
{
  "year": 88,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 62.2,
      "p50": 82.2,
      "p90": 102.2
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 46.9,
      "p50": 70.9,
      "p90": 94.9
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 110 / 年 89

```json
{
  "year": 89,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 65.8,
      "p50": 85.8,
      "p90": 105.8
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 50.1,
      "p50": 74.1,
      "p90": 98.1
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 111 / 年 90

```json
{
  "year": 90,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 61.9,
      "p50": 81.9,
      "p90": 101.9
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 46.7,
      "p50": 70.7,
      "p90": 94.7
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 112 / 年 91

```json
{
  "year": 91,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 66.3,
      "p50": 86.3,
      "p90": 106.3
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 50.5,
      "p50": 74.5,
      "p90": 98.5
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 113 / 年 92

```json
{
  "year": 92,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 70.8,
      "p50": 90.8,
      "p90": 110.8
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 54.4,
      "p50": 78.4,
      "p90": 102.4
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 114 / 年 93

```json
{
  "year": 93,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 65.2,
      "p50": 85.2,
      "p90": 105.2
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 49.5,
      "p50": 73.5,
      "p90": 97.5
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 115 / 年 94

```json
{
  "year": 94,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 60.7,
      "p50": 80.7,
      "p90": 100.7
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 45.7,
      "p50": 69.7,
      "p90": 93.7
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 116 / 年 95

```json
{
  "year": 95,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 67.4,
      "p50": 87.4,
      "p90": 107.4
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.14
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 51.4,
      "p50": 75.4,
      "p90": 99.4
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 117 / 年 96

```json
{
  "year": 96,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 69.8,
      "p50": 89.8,
      "p90": 109.8
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 118 / 年 97

```json
{
  "year": 97,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 63.0,
      "p50": 83.0,
      "p90": 103.0
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 119 / 年 98

```json
{
  "year": 98,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 68.7,
      "p50": 88.7,
      "p90": 108.7
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```

## 提交 120 / 年 99

```json
{
  "year": 99,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 64.9,
      "p50": 84.9,
      "p90": 104.9
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1200.0
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.14
    }
  ],
  "rationale": "autopilot: maintenance baseline plus conditional capital",
  "advance": true
}
```