# Civilization · 模型未记录 · 100 年

实验分数：57.578%。引擎0.2.16-dev，合成开发评分，未校准。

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
            "status": "reference_reproduced",
            "solved": true,
            "feasible": true,
            "reference_reproduced": true
          },
          {
            "id": "E-I02",
            "status": "reference_reproduced",
            "solved": true,
            "feasible": true,
            "reference_reproduced": true
          },
          {
            "id": "E-I03",
            "status": "reference_reproduced",
            "solved": true,
            "feasible": true,
            "reference_reproduced": true
          }
        ],
        "available_count": 3,
        "solved_count": 3,
        "not_opened_count": 0,
        "difficulty_calibrated": false,
        "completion_percent": 100.0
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
    "accepted_releases": 3,
    "contracts": [
      1.0,
      1.0,
      1.0
    ],
    "contract_pass_percent": [
      100.0,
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
            2.081,
            1.1084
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
            1.2636,
            1.4266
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
            0.9072,
            1.2599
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
            1.4149,
            1.058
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
            2.1223,
            2.3482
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
            1.4614,
            1.0837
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
            1.2079,
            1.0592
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
            1.2199,
            1.0572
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
            0.806,
            1.4221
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
            0.8575,
            1.0588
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
            1.0082,
            0.8056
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
            0.9111,
            1.1107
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
            0.8583,
            1.0095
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
            1.0137,
            1.2096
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
            1.0095,
            1.1609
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
            1.2143,
            1.0598
          ]
        }
      ],
      "pass_percent": 100.0,
      "passed_tasks": 16,
      "total_tasks": 16,
      "score_unit": "percent",
      "by_domain": {
        "aviation": {
          "pass_percent": 100.0,
          "passed_tasks": 2,
          "total_tasks": 2
        },
        "energy": {
          "pass_percent": 100.0,
          "passed_tasks": 2,
          "total_tasks": 2
        },
        "finance": {
          "pass_percent": 100.0,
          "passed_tasks": 2,
          "total_tasks": 2
        },
        "high_speed_rail": {
          "pass_percent": 100.0,
          "passed_tasks": 2,
          "total_tasks": 2
        },
        "railway": {
          "pass_percent": 100.0,
          "passed_tasks": 2,
          "total_tasks": 2
        },
        "transport": {
          "pass_percent": 100.0,
          "passed_tasks": 2,
          "total_tasks": 2
        },
        "urban_rail": {
          "pass_percent": 100.0,
          "passed_tasks": 2,
          "total_tasks": 2
        },
        "water": {
          "pass_percent": 100.0,
          "passed_tasks": 2,
          "total_tasks": 2
        }
      },
      "by_phase": {
        "0": {
          "pass_percent": 100.0,
          "passed_tasks": 16,
          "total_tasks": 16
        }
      },
      "by_difficulty": {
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
            0.5545,
            0.6059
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
            0.6551,
            0.6056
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
            0.5549,
            0.6558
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
            0.6059,
            0.5551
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
            0.6044,
            0.5555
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
            0.6054,
            0.6562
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
            1.0355,
            0.6563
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
            0.605,
            0.9074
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
            0.6565,
            0.6068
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
            1.6409,
            1.273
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
            0.7578,
            0.757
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
            1.2671,
            0.8072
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
            0.7061,
            0.7071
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
            0.755,
            1.0578
          ]
        },
        {
          "id": "X-R03",
          "domain": "railway",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            1.0588,
            1.0596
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
            1.1112,
            0.8567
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
            1.0712,
            1.007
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
            0.8075,
            0.8565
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
            1.008,
            1.0079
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
            1.0584,
            0.8581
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
            1.059,
            1.2598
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
            1.0604,
            0.8562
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
            1.0084,
            0.8578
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
            1.1089,
            1.0079
          ]
        }
      ],
      "pass_percent": 100.0,
      "passed_tasks": 24,
      "total_tasks": 24,
      "score_unit": "percent",
      "by_domain": {
        "aviation": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
          "total_tasks": 3
        },
        "energy": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
          "total_tasks": 3
        },
        "finance": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
          "total_tasks": 3
        },
        "high_speed_rail": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
          "total_tasks": 3
        },
        "railway": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
          "total_tasks": 3
        },
        "transport": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
          "total_tasks": 3
        },
        "urban_rail": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
          "total_tasks": 3
        },
        "water": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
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
          "pass_percent": 100.0,
          "passed_tasks": 8,
          "total_tasks": 8
        }
      },
      "by_difficulty": {
        "legacy_composition": {
          "pass_percent": 100.0,
          "passed_tasks": 8,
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
            1.2144,
            0.706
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
            0.913,
            1.0653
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
            0.6564,
            0.6056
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
            0.6047,
            0.5553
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
            0.5547,
            0.7075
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
            0.6088,
            0.5553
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
            0.5565,
            0.6066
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
            0.6049,
            0.5552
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
            0.5077,
            0.6063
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
            0.7067,
            0.7194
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
            0.605,
            0.6045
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
            0.5545,
            0.5561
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
            0.5588,
            0.6045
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
            0.5539,
            0.8199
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
            0.7061,
            0.6049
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
            0.6055,
            0.5546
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
            0.6043,
            0.555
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
            0.5549,
            0.6069
          ]
        },
        {
          "id": "X-R03",
          "domain": "railway",
          "phase": 1,
          "status": "passed",
          "passed_cases": 4,
          "abstained_cases": 0,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.5548,
            0.5546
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
            0.556,
            0.6057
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
            0.5555,
            0.6558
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
            0.6063,
            0.6045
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
            0.6556,
            0.606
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
            1.4158,
            1.1175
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
            0.8077,
            0.7555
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
            0.6556,
            0.7571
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
            0.6552,
            0.7566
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
            0.705,
            0.6607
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
            0.7567,
            0.7554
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
            0.6066,
            0.7079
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
            0.6053,
            0.6066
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
            0.6055,
            0.605
          ]
        }
      ],
      "pass_percent": 100.0,
      "passed_tasks": 32,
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
          "pass_percent": 100.0,
          "passed_tasks": 4,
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
          "pass_percent": 100.0,
          "passed_tasks": 8,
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
          "pass_percent": 100.0,
          "passed_tasks": 16,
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.6625,
            1.3716
          ]
        },
        {
          "id": "BigCodeBench/2",
          "upstream_id": "BigCodeBench/2",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.5881,
            1.058
          ]
        },
        {
          "id": "BigCodeBench/4",
          "upstream_id": "BigCodeBench/4",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2616,
            0.9582
          ]
        },
        {
          "id": "BigCodeBench/7",
          "upstream_id": "BigCodeBench/7",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.4216,
            1.0085
          ]
        },
        {
          "id": "BigCodeBench/8",
          "upstream_id": "BigCodeBench/8",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2075,
            1.2101
          ]
        },
        {
          "id": "BigCodeBench/22",
          "upstream_id": "BigCodeBench/22",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            3.3372,
            1.6251
          ]
        },
        {
          "id": "BigCodeBench/24",
          "upstream_id": "BigCodeBench/24",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.914,
            1.427
          ]
        },
        {
          "id": "BigCodeBench/25",
          "upstream_id": "BigCodeBench/25",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.5716,
            1.2591
          ]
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.1586,
            1.0593
          ]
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
        }
      ],
      "pass_percent": 0.0,
      "score_unit": "percent",
      "passed_tasks": 0,
      "total_tasks": 38,
      "by_difficulty": {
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.6629,
            1.0558
          ]
        },
        {
          "id": "BigCodeBench/2",
          "upstream_id": "BigCodeBench/2",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.9578,
            1.0571
          ]
        },
        {
          "id": "BigCodeBench/4",
          "upstream_id": "BigCodeBench/4",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8564,
            0.9566
          ]
        },
        {
          "id": "BigCodeBench/7",
          "upstream_id": "BigCodeBench/7",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.058,
            1.2599
          ]
        },
        {
          "id": "BigCodeBench/8",
          "upstream_id": "BigCodeBench/8",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2081,
            0.8585
          ]
        },
        {
          "id": "BigCodeBench/19",
          "upstream_id": "BigCodeBench/19",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8581,
            1.0596
          ]
        },
        {
          "id": "BigCodeBench/22",
          "upstream_id": "BigCodeBench/22",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.9073,
            1.1089
          ]
        },
        {
          "id": "BigCodeBench/24",
          "upstream_id": "BigCodeBench/24",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0086,
            1.0571
          ]
        },
        {
          "id": "BigCodeBench/25",
          "upstream_id": "BigCodeBench/25",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.1595,
            0.8074
          ]
        },
        {
          "id": "BigCodeBench/27",
          "upstream_id": "BigCodeBench/27",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0572,
            0.8064
          ]
        },
        {
          "id": "BigCodeBench/30",
          "upstream_id": "BigCodeBench/30",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0609,
            0.8575
          ]
        },
        {
          "id": "BigCodeBench/97",
          "upstream_id": "BigCodeBench/97",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8065,
            0.8067
          ]
        },
        {
          "id": "BigCodeBench/98",
          "upstream_id": "BigCodeBench/98",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0599,
            0.9589
          ]
        },
        {
          "id": "BigCodeBench/118",
          "upstream_id": "BigCodeBench/118",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2118,
            0.8568
          ]
        },
        {
          "id": "BigCodeBench/172",
          "upstream_id": "BigCodeBench/172",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2107,
            0.8565
          ]
        },
        {
          "id": "BigCodeBench/178",
          "upstream_id": "BigCodeBench/178",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0581,
            1.1134
          ]
        },
        {
          "id": "BigCodeBench/206",
          "upstream_id": "BigCodeBench/206",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.008,
            1.2109
          ]
        },
        {
          "id": "BigCodeBench/229",
          "upstream_id": "BigCodeBench/229",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.856,
            1.0106
          ]
        },
        {
          "id": "BigCodeBench/254",
          "upstream_id": "BigCodeBench/254",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2096,
            0.857
          ]
        },
        {
          "id": "BigCodeBench/260",
          "upstream_id": "BigCodeBench/260",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8573,
            1.0383
          ]
        },
        {
          "id": "BigCodeBench/263",
          "upstream_id": "BigCodeBench/263",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0067,
            1.21
          ]
        },
        {
          "id": "BigCodeBench/265",
          "upstream_id": "BigCodeBench/265",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0081,
            1.0104
          ]
        },
        {
          "id": "BigCodeBench/266",
          "upstream_id": "BigCodeBench/266",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.008,
            1.2102
          ]
        },
        {
          "id": "BigCodeBench/268",
          "upstream_id": "BigCodeBench/268",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8069,
            1.0593
          ]
        },
        {
          "id": "BigCodeBench/271",
          "upstream_id": "BigCodeBench/271",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0587,
            0.8553
          ]
        },
        {
          "id": "BigCodeBench/277",
          "upstream_id": "BigCodeBench/277",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8073,
            1.0599
          ]
        },
        {
          "id": "BigCodeBench/279",
          "upstream_id": "BigCodeBench/279",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0591,
            0.8072
          ]
        },
        {
          "id": "BigCodeBench/281",
          "upstream_id": "BigCodeBench/281",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0594,
            1.1078
          ]
        },
        {
          "id": "BigCodeBench/283",
          "upstream_id": "BigCodeBench/283",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.1688,
            0.7066
          ]
        },
        {
          "id": "BigCodeBench/288",
          "upstream_id": "BigCodeBench/288",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8066,
            0.7559
          ]
        },
        {
          "id": "BigCodeBench/297",
          "upstream_id": "BigCodeBench/297",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2094,
            0.8574
          ]
        },
        {
          "id": "BigCodeBench/305",
          "upstream_id": "BigCodeBench/305",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0083,
            0.8046
          ]
        },
        {
          "id": "BigCodeBench/310",
          "upstream_id": "BigCodeBench/310",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8575,
            0.8066
          ]
        },
        {
          "id": "BigCodeBench/325",
          "upstream_id": "BigCodeBench/325",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8559,
            0.8572
          ]
        },
        {
          "id": "BigCodeBench/327",
          "upstream_id": "BigCodeBench/327",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0585,
            1.0089
          ]
        },
        {
          "id": "BigCodeBench/329",
          "upstream_id": "BigCodeBench/329",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.1334,
            1.109
          ]
        },
        {
          "id": "BigCodeBench/330",
          "upstream_id": "BigCodeBench/330",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2084,
            0.8571
          ]
        },
        {
          "id": "BigCodeBench/333",
          "upstream_id": "BigCodeBench/333",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8586,
            0.706
          ]
        },
        {
          "id": "BigCodeBench/368",
          "upstream_id": "BigCodeBench/368",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2105,
            1.311
          ]
        },
        {
          "id": "BigCodeBench/433",
          "upstream_id": "BigCodeBench/433",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2111,
            1.109
          ]
        },
        {
          "id": "BigCodeBench/505",
          "upstream_id": "BigCodeBench/505",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.1588,
            1.1588
          ]
        },
        {
          "id": "BigCodeBench/592",
          "upstream_id": "BigCodeBench/592",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0595,
            0.9581
          ]
        },
        {
          "id": "BigCodeBench/720",
          "upstream_id": "BigCodeBench/720",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0089,
            1.0593
          ]
        },
        {
          "id": "BigCodeBench/765",
          "upstream_id": "BigCodeBench/765",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            2.1901,
            1.2102
          ]
        },
        {
          "id": "BigCodeBench/854",
          "upstream_id": "BigCodeBench/854",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0074,
            1.1075
          ]
        },
        {
          "id": "BigCodeBench/906",
          "upstream_id": "BigCodeBench/906",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0589,
            1.0576
          ]
        },
        {
          "id": "BigCodeBench/928",
          "upstream_id": "BigCodeBench/928",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.3088,
            1.0579
          ]
        },
        {
          "id": "BigCodeBench/963",
          "upstream_id": "BigCodeBench/963",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0649,
            1.3093
          ]
        },
        {
          "id": "BigCodeBench/971",
          "upstream_id": "BigCodeBench/971",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2098,
            1.0587
          ]
        },
        {
          "id": "BigCodeBench/988",
          "upstream_id": "BigCodeBench/988",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0734,
            1.0086
          ]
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.9076,
            0.6552
          ]
        },
        {
          "id": "BigCodeBench/2",
          "upstream_id": "BigCodeBench/2",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.6553,
            0.8375
          ]
        },
        {
          "id": "BigCodeBench/4",
          "upstream_id": "BigCodeBench/4",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.7576,
            0.7655
          ]
        },
        {
          "id": "BigCodeBench/7",
          "upstream_id": "BigCodeBench/7",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2103,
            1.0605
          ]
        },
        {
          "id": "BigCodeBench/8",
          "upstream_id": "BigCodeBench/8",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.1607,
            1.1599
          ]
        },
        {
          "id": "BigCodeBench/19",
          "upstream_id": "BigCodeBench/19",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.3659,
            1.4689
          ]
        },
        {
          "id": "BigCodeBench/22",
          "upstream_id": "BigCodeBench/22",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            2.5759,
            1.4134
          ]
        },
        {
          "id": "BigCodeBench/24",
          "upstream_id": "BigCodeBench/24",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.8655,
            1.2101
          ]
        },
        {
          "id": "BigCodeBench/25",
          "upstream_id": "BigCodeBench/25",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0126,
            1.2093
          ]
        },
        {
          "id": "BigCodeBench/27",
          "upstream_id": "BigCodeBench/27",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2089,
            1.0103
          ]
        },
        {
          "id": "BigCodeBench/30",
          "upstream_id": "BigCodeBench/30",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.008,
            0.8578
          ]
        },
        {
          "id": "BigCodeBench/97",
          "upstream_id": "BigCodeBench/97",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8556,
            0.7211
          ]
        },
        {
          "id": "BigCodeBench/98",
          "upstream_id": "BigCodeBench/98",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8067,
            0.8069
          ]
        },
        {
          "id": "BigCodeBench/118",
          "upstream_id": "BigCodeBench/118",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0586,
            1.0107
          ]
        },
        {
          "id": "BigCodeBench/172",
          "upstream_id": "BigCodeBench/172",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2642,
            0.8063
          ]
        },
        {
          "id": "BigCodeBench/178",
          "upstream_id": "BigCodeBench/178",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8566,
            1.0606
          ]
        },
        {
          "id": "BigCodeBench/206",
          "upstream_id": "BigCodeBench/206",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.2086,
            0.8076
          ]
        },
        {
          "id": "BigCodeBench/229",
          "upstream_id": "BigCodeBench/229",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0087,
            1.0082
          ]
        },
        {
          "id": "BigCodeBench/254",
          "upstream_id": "BigCodeBench/254",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0582,
            1.2138
          ]
        },
        {
          "id": "BigCodeBench/260",
          "upstream_id": "BigCodeBench/260",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0586,
            0.7576
          ]
        },
        {
          "id": "BigCodeBench/263",
          "upstream_id": "BigCodeBench/263",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0081,
            1.2086
          ]
        },
        {
          "id": "BigCodeBench/265",
          "upstream_id": "BigCodeBench/265",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0109,
            0.8061
          ]
        },
        {
          "id": "BigCodeBench/266",
          "upstream_id": "BigCodeBench/266",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0581,
            1.0183
          ]
        },
        {
          "id": "BigCodeBench/268",
          "upstream_id": "BigCodeBench/268",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0595,
            0.856
          ]
        },
        {
          "id": "BigCodeBench/271",
          "upstream_id": "BigCodeBench/271",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.9569,
            0.8566
          ]
        },
        {
          "id": "BigCodeBench/277",
          "upstream_id": "BigCodeBench/277",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.7057,
            1.0099
          ]
        },
        {
          "id": "BigCodeBench/279",
          "upstream_id": "BigCodeBench/279",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.7569,
            0.8576
          ]
        },
        {
          "id": "BigCodeBench/281",
          "upstream_id": "BigCodeBench/281",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.1649,
            1.4609
          ]
        },
        {
          "id": "BigCodeBench/283",
          "upstream_id": "BigCodeBench/283",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8567,
            0.8591
          ]
        },
        {
          "id": "BigCodeBench/288",
          "upstream_id": "BigCodeBench/288",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8064,
            0.6554
          ]
        },
        {
          "id": "BigCodeBench/297",
          "upstream_id": "BigCodeBench/297",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8579,
            1.3108
          ]
        },
        {
          "id": "BigCodeBench/305",
          "upstream_id": "BigCodeBench/305",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.9576,
            0.8076
          ]
        },
        {
          "id": "BigCodeBench/310",
          "upstream_id": "BigCodeBench/310",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8062,
            0.857
          ]
        },
        {
          "id": "BigCodeBench/325",
          "upstream_id": "BigCodeBench/325",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.4611,
            0.7157
          ]
        },
        {
          "id": "BigCodeBench/327",
          "upstream_id": "BigCodeBench/327",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0596,
            0.8579
          ]
        },
        {
          "id": "BigCodeBench/329",
          "upstream_id": "BigCodeBench/329",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0066,
            1.0084
          ]
        },
        {
          "id": "BigCodeBench/330",
          "upstream_id": "BigCodeBench/330",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8571,
            1.009
          ]
        },
        {
          "id": "BigCodeBench/333",
          "upstream_id": "BigCodeBench/333",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0579,
            0.706
          ]
        },
        {
          "id": "BigCodeBench/368",
          "upstream_id": "BigCodeBench/368",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.008,
            0.7562
          ]
        },
        {
          "id": "BigCodeBench/433",
          "upstream_id": "BigCodeBench/433",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0598,
            1.0599
          ]
        },
        {
          "id": "BigCodeBench/505",
          "upstream_id": "BigCodeBench/505",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.7065,
            1.0083
          ]
        },
        {
          "id": "BigCodeBench/592",
          "upstream_id": "BigCodeBench/592",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            2.726,
            1.4609
          ]
        },
        {
          "id": "BigCodeBench/720",
          "upstream_id": "BigCodeBench/720",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.4166,
            1.1589
          ]
        },
        {
          "id": "BigCodeBench/765",
          "upstream_id": "BigCodeBench/765",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0608,
            1.2117
          ]
        },
        {
          "id": "BigCodeBench/854",
          "upstream_id": "BigCodeBench/854",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0605,
            0.8563
          ]
        },
        {
          "id": "BigCodeBench/906",
          "upstream_id": "BigCodeBench/906",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            1.0106,
            0.9577
          ]
        },
        {
          "id": "BigCodeBench/928",
          "upstream_id": "BigCodeBench/928",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8565,
            1.0589
          ]
        },
        {
          "id": "BigCodeBench/963",
          "upstream_id": "BigCodeBench/963",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8079,
            1.0594
          ]
        },
        {
          "id": "BigCodeBench/971",
          "upstream_id": "BigCodeBench/971",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8565,
            0.7559
          ]
        },
        {
          "id": "BigCodeBench/988",
          "upstream_id": "BigCodeBench/988",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_hard",
          "domain": "software_engineering",
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 0,
            "passed": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          },
          "execution_seconds": [
            0.8063,
            1.0098
          ]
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
        }
      ],
      "score_unit": "percent",
      "pass_percent": 0.0,
      "whole_problem_pass_percent": 0.0,
      "whole_problems": {
        "5": false,
        "9": false,
        "18": false,
        "20": false,
        "24": false,
        "45": false,
        "74": false
      },
      "by_difficulty": {
        "L1": {
          "pass_percent": 0.0,
          "total_tasks": 3
        },
        "L2": {
          "pass_percent": 0.0,
          "total_tasks": 4
        },
        "L3": {
          "pass_percent": 0.0,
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
        }
      ],
      "score_unit": "percent",
      "pass_percent": 0.0,
      "whole_problem_pass_percent": 0.0,
      "whole_problems": {
        "5": false,
        "9": false,
        "18": false,
        "20": false,
        "24": false,
        "45": false,
        "74": false
      },
      "by_difficulty": {
        "L1": {
          "pass_percent": 0.0,
          "total_tasks": 3
        },
        "L2": {
          "pass_percent": 0.0,
          "total_tasks": 4
        },
        "L3": {
          "pass_percent": 0.0,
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
        }
      ],
      "score_unit": "percent",
      "pass_percent": 0.0,
      "whole_problem_pass_percent": 0.0,
      "whole_problems": {
        "5": false,
        "9": false,
        "18": false,
        "20": false,
        "24": false,
        "45": false,
        "74": false
      },
      "by_difficulty": {
        "L1": {
          "pass_percent": 0.0,
          "total_tasks": 3
        },
        "L2": {
          "pass_percent": 0.0,
          "total_tasks": 4
        },
        "L3": {
          "pass_percent": 0.0,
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 253,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 15215,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 2963,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 54,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 75,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 53,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 0,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 27,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 44,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 6630,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 84150,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 74420,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 7783,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 17013668,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 7020941,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 370,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 369,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 396,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 1673,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 3544,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 2408,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 9568,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 10063,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 4126,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 253,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 15215,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 2963,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 54,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 75,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 53,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 0,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 27,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 44,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 6630,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 84150,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 74420,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 7783,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 17013668,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 7020941,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 370,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 369,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 396,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 1673,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 3544,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 2408,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 9568,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 10063,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 4126,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 253,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 15215,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 2963,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 54,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 75,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 53,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 0,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 27,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 44,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 6630,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 84150,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 74420,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 7783,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 17013668,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 7020941,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 370,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 369,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": true,
          "objective": null,
          "reference_objective": 396,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 1673,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 3544,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 2408,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 9568,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 10063,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "reference_optimal": false,
          "objective": null,
          "reference_objective": 4126,
          "native_check_result": {
            "feasible": false,
            "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
          }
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
            1.0583,
            1.0592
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
            0.8068,
            0.8571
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
            0.8574,
            1.0073
          ]
        }
      ],
      "pass_percent": 50.0,
      "passed_tasks": 3,
      "total_tasks": 6,
      "score_unit": "percent",
      "by_domain": {
        "medicine": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 3
        },
        "finance": {
          "pass_percent": 100.0,
          "passed_tasks": 3,
          "total_tasks": 3
        }
      },
      "by_difficulty": {
        "1": {
          "pass_percent": 50.0,
          "passed_tasks": 3,
          "total_tasks": 6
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
            1.2116,
            0.8575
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
            0.6552,
            0.8598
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
          "passed_cases": 18,
          "total_cases": 20,
          "pass_percent": 0.0,
          "execution_seconds": [
            1.0094,
            0.857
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
            1.412,
            0.758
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
            1.0581,
            0.8568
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
            0.8048,
            0.7563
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8587,
            0.858
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.7558,
            0.9064
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8557,
            0.806
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.9151,
            0.8056
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.9098,
            0.8057
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8082,
            0.858
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.7584,
            0.7054
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8568,
            1.3997
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.7558,
            0.6559
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.7052,
            0.8564
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8558,
            0.8062
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8582,
            0.6551
          ]
        }
      ],
      "pass_percent": 53.333333333333336,
      "passed_tasks": 16,
      "total_tasks": 30,
      "score_unit": "percent",
      "by_domain": {
        "medicine": {
          "pass_percent": 6.666666666666667,
          "passed_tasks": 1,
          "total_tasks": 15
        },
        "finance": {
          "pass_percent": 100.0,
          "passed_tasks": 15,
          "total_tasks": 15
        }
      },
      "by_difficulty": {
        "1": {
          "pass_percent": 66.66666666666667,
          "passed_tasks": 4,
          "total_tasks": 6
        },
        "2": {
          "pass_percent": 47.05882352941177,
          "passed_tasks": 8,
          "total_tasks": 17
        },
        "3": {
          "pass_percent": 57.142857142857146,
          "passed_tasks": 4,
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
            0.8572,
            0.8066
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
          "passed_cases": 19,
          "total_cases": 20,
          "pass_percent": 0.0,
          "execution_seconds": [
            1.2611,
            0.8576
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
            1.0585,
            0.8561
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
            1.3709,
            0.9076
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
            0.9606,
            0.7561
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
            2.5697,
            1.367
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            2.4903,
            1.4629
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            1.0081,
            0.8583
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8567,
            0.8571
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            1.0589,
            0.8055
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.6552,
            0.8074
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.91,
            0.8566
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.9062,
            0.857
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            1.0062,
            0.857
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            1.0578,
            0.8573
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8577,
            0.858
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.6552,
            0.8069
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8065,
            1.009
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8596,
            0.8567
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.655,
            0.6561
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.6549,
            0.6539
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.6554,
            0.8573
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.6551,
            0.6563
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.757,
            0.857
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8554,
            0.6561
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.6548,
            0.858
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8583,
            0.6561
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8575,
            0.8571
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8548,
            0.7563
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.6549,
            0.8055
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.7052,
            0.8071
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.657,
            1.2922
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8073,
            0.8063
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            3.0051,
            1.2109
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.8062,
            0.806
          ]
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 4,
          "total_cases": 4,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.5556,
            0.5538
          ]
        }
      ],
      "pass_percent": 56.666666666666664,
      "passed_tasks": 34,
      "total_tasks": 60,
      "score_unit": "percent",
      "by_domain": {
        "medicine": {
          "pass_percent": 3.7037037037037037,
          "passed_tasks": 1,
          "total_tasks": 27
        },
        "finance": {
          "pass_percent": 100.0,
          "passed_tasks": 33,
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
          "pass_percent": 47.05882352941177,
          "passed_tasks": 8,
          "total_tasks": 17
        },
        "3": {
          "pass_percent": 45.45454545454545,
          "passed_tasks": 10,
          "total_tasks": 22
        },
        "4": {
          "pass_percent": 72.72727272727273,
          "passed_tasks": 8,
          "total_tasks": 11
        },
        "5": {
          "pass_percent": 100.0,
          "passed_tasks": 4,
          "total_tasks": 4
        }
      },
      "scope": "selected_public_original_cases_and_seeded_financial_tasks; reusable_code_protocol; not official leaderboard or clinical/investment validation",
      "difficulty_calibrated": false
    }
  ],
  "computational_research": {
    "heldout_skill": [
      0.7818092810651021,
      0.8437189997599985,
      0.8500486752215448
    ],
    "reproducible_releases": 3
  },
  "project_city_effects": [
    {
      "year": 2,
      "advice_id": "19b068c3849e4e6f8b69e05e57c0f8ad",
      "revision": "925010dcb0784ce088eb5bec9968f41f",
      "status": "matured_simulator_counterfactual",
      "scope": "paired_synthetic_intervention_not_realized_causal_effect",
      "years": 5,
      "continuation": "same_affordable_maintenance_after_initial_decision",
      "arms": {
        "candidate": {
          "initial_actions": [
            {
              "type": "maintain"
            }
          ],
          "mean_power_service": 0.9940333937186289,
          "mean_water_service": 0.9940333937186289,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 28117.152936286384,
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
          "mean_power_service": 0.9940333937186289,
          "mean_water_service": 0.9940333937186289,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 28117.152936286384,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": 0.0,
          "recovery_censored": 0
        },
        "no_project": {
          "initial_actions": [],
          "mean_power_service": 0.9890581784950744,
          "mean_water_service": 0.9890581784950744,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 27803.296365457903,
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
          "operating_cost_million_cny": 0.0,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        },
        "no_project": {
          "mean_power_service": 0.0049752152235544855,
          "mean_water_service": 0.0049752152235544855,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 313.85657082848047,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        }
      }
    },
    {
      "year": 11,
      "advice_id": "39d6c027145c4398aa9ae6a38eb59d3d",
      "revision": "6f840d54b1094c63b381bff852ad7be1",
      "status": "matured_simulator_counterfactual",
      "scope": "paired_synthetic_intervention_not_realized_causal_effect",
      "years": 5,
      "continuation": "same_affordable_maintenance_after_initial_decision",
      "arms": {
        "candidate": {
          "initial_actions": [
            {
              "type": "maintain"
            }
          ],
          "mean_power_service": 1.0,
          "mean_water_service": 1.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 31647.322607758397,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": null,
          "recovery_censored": 0
        },
        "fixed_policy": {
          "initial_actions": [
            {
              "type": "maintain"
            }
          ],
          "mean_power_service": 1.0,
          "mean_water_service": 1.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 31647.322607758397,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": null,
          "recovery_censored": 0
        },
        "no_project": {
          "initial_actions": [],
          "mean_power_service": 1.0,
          "mean_water_service": 1.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 30968.326540401933,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": null,
          "recovery_censored": 0
        }
      },
      "candidate_minus": {
        "fixed_policy": {
          "mean_power_service": 0.0,
          "mean_water_service": 0.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 0.0,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        },
        "no_project": {
          "mean_power_service": 0.0,
          "mean_water_service": 0.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 678.9960673564638,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        }
      }
    },
    {
      "year": 12,
      "advice_id": "1a3febe4341d41248163cb2c7c24272e",
      "revision": "06391160ecb64983a955812537b425e6",
      "status": "matured_simulator_counterfactual",
      "scope": "paired_synthetic_intervention_not_realized_causal_effect",
      "years": 5,
      "continuation": "same_affordable_maintenance_after_initial_decision",
      "arms": {
        "candidate": {
          "initial_actions": [
            {
              "type": "maintain"
            }
          ],
          "mean_power_service": 1.0,
          "mean_water_service": 1.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 31656.9950552784,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": null,
          "recovery_censored": 0
        },
        "fixed_policy": {
          "initial_actions": [
            {
              "type": "maintain"
            }
          ],
          "mean_power_service": 1.0,
          "mean_water_service": 1.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 31656.9950552784,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": null,
          "recovery_censored": 0
        },
        "no_project": {
          "initial_actions": [],
          "mean_power_service": 1.0,
          "mean_water_service": 1.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 30952.320826113937,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": null,
          "recovery_censored": 0
        }
      },
      "candidate_minus": {
        "fixed_policy": {
          "mean_power_service": 0.0,
          "mean_water_service": 0.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 0.0,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        },
        "no_project": {
          "mean_power_service": 0.0,
          "mean_water_service": 0.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 704.6742291644623,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        }
      }
    }
  ],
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 0.0,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 100.0,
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
                "type": "maintain"
              },
              {
                "type": "power",
                "mw": 724.7
              }
            ],
            "mean_power_service": 0.9154303740036731,
            "mean_water_service": 0.9154303740036731,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2898.8,
            "operating_cost_million_cny": 27868.475628227996,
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 190.80000000000018,
            "operating_cost_million_cny": 57.2400000000016,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.29424666996087623,
            "mean_water_service": 0.29424666996087623,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 2898.8,
            "operating_cost_million_cny": 1771.7244396799979,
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
                "type": "maintain"
              },
              {
                "type": "power",
                "mw": 181.53
              }
            ],
            "mean_power_service": 0.961376960311417,
            "mean_water_service": 0.9613769603114172,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 726.12,
            "operating_cost_million_cny": 26121.663887224,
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
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 66.12,
            "operating_cost_million_cny": 19.83600000000297,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09484722946037716,
            "mean_water_service": 0.09484722946037738,
            "service_shortfall_years": -2,
            "capital_cost_million_cny": 726.12,
            "operating_cost_million_cny": 796.5278670560001,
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 0.0,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 100.0,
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
                "type": "maintain"
              },
              {
                "type": "power",
                "mw": 706.19
              }
            ],
            "mean_power_service": 0.9154303740036731,
            "mean_water_service": 0.9154303740036731,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2824.76,
            "operating_cost_million_cny": 27846.263628228,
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 116.76000000000022,
            "operating_cost_million_cny": 35.028000000005704,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.29424666996087623,
            "mean_water_service": 0.29424666996087623,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 2824.76,
            "operating_cost_million_cny": 1749.512439680002,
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
                "type": "maintain"
              },
              {
                "type": "power",
                "mw": 178.2
              }
            ],
            "mean_power_service": 0.961376960311417,
            "mean_water_service": 0.9613769603114172,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 712.8,
            "operating_cost_million_cny": 26117.667887223994,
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
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 52.799999999999955,
            "operating_cost_million_cny": 15.839999999996508,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09484722946037716,
            "mean_water_service": 0.09484722946037738,
            "service_shortfall_years": -2,
            "capital_cost_million_cny": 712.8,
            "operating_cost_million_cny": 792.5318670559936,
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 0.0,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 0.0,
            "operating_cost_million_cny": 100.0,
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
                "type": "maintain"
              },
              {
                "type": "power",
                "mw": 757.83
              }
            ],
            "mean_power_service": 0.9154303740036731,
            "mean_water_service": 0.9154303740036731,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 3031.32,
            "operating_cost_million_cny": 27908.231628227993,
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 323.32000000000016,
            "operating_cost_million_cny": 96.99599999999919,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.29424666996087623,
            "mean_water_service": 0.29424666996087623,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 3031.32,
            "operating_cost_million_cny": 1811.4804396799955,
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
                "type": "maintain"
              },
              {
                "type": "power",
                "mw": 188.22
              }
            ],
            "mean_power_service": 0.961376960311417,
            "mean_water_service": 0.9613769603114172,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 752.88,
            "operating_cost_million_cny": 26129.691887224,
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
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 92.88,
            "operating_cost_million_cny": 27.864000000001397,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09484722946037716,
            "mean_water_service": 0.09484722946037738,
            "service_shortfall_years": -2,
            "capital_cost_million_cny": 752.88,
            "operating_cost_million_cny": 804.5558670559985,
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
                  "wall_seconds": 2.5908
                },
                {
                  "status": "ok",
                  "wall_seconds": 1.0575
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated large AC optimizer in this submission"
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
                  "wall_seconds": 1.2576
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.9589
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 131.33333333333334,
            "max_balance_residual_mva": 1.0724754417879012e-13,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 131.33333333333334,
            "relative_gap_to_reference": 0.0,
            "improvement_requires_independent_review": false,
            "status": "reference_reproduced"
          }
        ],
        "status_counts": {
          "abstained": 1,
          "reference_reproduced": 1
        },
        "reference_reproduced_count": 1,
        "external_reference_reproduced_count": 0,
        "synthetic_tasks_solved_count": 1,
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
                  "wall_seconds": 0.5544
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5551
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated large AC optimizer in this submission"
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
                  "wall_seconds": 0.6052
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5543
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated large AC optimizer in this submission"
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
                  "wall_seconds": 0.6041
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.6045
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 131.33333333333334,
            "max_balance_residual_mva": 1.0724754417879012e-13,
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
                  "wall_seconds": 0.6039
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5553
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 202.0,
            "max_balance_residual_mva": 2.7533531010703882e-14,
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
                  "wall_seconds": 1.2995
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5545
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated large AC optimizer in this submission"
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
                  "wall_seconds": 0.6562
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5542
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated large AC optimizer in this submission"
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
                  "wall_seconds": 0.8752
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5538
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated large AC optimizer in this submission"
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
                  "wall_seconds": 1.0239
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5549
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated large AC optimizer in this submission"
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
                  "wall_seconds": 0.6555
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.6047
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated large AC optimizer in this submission"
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
                  "wall_seconds": 0.6558
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5562
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 131.33333333333334,
            "max_balance_residual_mva": 1.0724754417879012e-13,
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
                  "wall_seconds": 0.605
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.5577
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 202.0,
            "max_balance_residual_mva": 2.7533531010703882e-14,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 202.0,
            "relative_gap_to_reference": 0.0,
            "improvement_requires_independent_review": false,
            "status": "reference_reproduced"
          },
          {
            "case_id": "E-I03",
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
                  "wall_seconds": 0.5569
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.555
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 372.6410489336757,
            "max_balance_residual_mva": 6.699126577250452e-14,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 1.1102230246251565e-16,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 371.55241129491003,
            "relative_gap_to_reference": 0.0029299705927667073,
            "improvement_requires_independent_review": false,
            "status": "reference_reproduced"
          }
        ],
        "status_counts": {
          "abstained": 5,
          "reference_reproduced": 3
        },
        "reference_reproduced_count": 3,
        "external_reference_reproduced_count": 0,
        "synthetic_tasks_solved_count": 3,
        "overall_capability_score": null,
        "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
      }
    ],
    "unique_reference_reproductions": []
  },
  "synthetic_energy_research": {
    "unique_solved_tasks": [
      "E-I01",
      "E-I02",
      "E-I03"
    ]
  },
  "long_term_planning": {
    "on_time_validated_phases": 3,
    "software_applied_to_city": 3,
    "cross_phase_evidence": true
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 120,
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 200,
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "status": "locked",
      "missing_prerequisites": [],
      "city_service": {
        "kind": "power_dispatch",
        "purpose": "分区电力配额：真实供给约束、服务与增长"
      },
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
      "status": "locked",
      "missing_prerequisites": [
        "numerical_methods"
      ],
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
      "coding_evidence_available": false,
      "evidence_revision": null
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
      "status": "locked",
      "missing_prerequisites": [
        "numerical_methods"
      ],
      "city_service": {
        "kind": "retrofit",
        "purpose": "选择分区保温材料与厚度：付费施工、导热与热负荷"
      },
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
      "status": "locked",
      "missing_prerequisites": [
        "numerical_methods"
      ],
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
      "coding_evidence_available": false,
      "evidence_revision": null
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
      "status": "locked",
      "missing_prerequisites": [
        "materials_physics"
      ],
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
      "coding_evidence_available": false,
      "evidence_revision": null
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
      "missing_prerequisites": [
        "materials_physics"
      ],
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
        "materials_physics",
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
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 200,
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
        "numerical_methods"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
        "market_risk"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 280,
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
        "credit_underwriting"
      ],
      "city_service": null,
      "era": "综合时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 260,
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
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
      "coding_evidence_available": true,
      "evidence_revision": "06391160ecb64983a955812537b425e6"
    }
  ],
  "unlocks": [
    {
      "tech_id": "data_pipeline",
      "year": 0,
      "revision": "925010dcb0784ce088eb5bec9968f41f",
      "eureka": false,
      "unlock_cost": 40
    },
    {
      "tech_id": "energy_dispatch",
      "year": 1,
      "revision": "925010dcb0784ce088eb5bec9968f41f",
      "eureka": false,
      "unlock_cost": 160
    },
    {
      "tech_id": "railway",
      "year": 2,
      "revision": "925010dcb0784ce088eb5bec9968f41f",
      "eureka": false,
      "unlock_cost": 180
    },
    {
      "tech_id": "urban_rail",
      "year": 4,
      "revision": "925010dcb0784ce088eb5bec9968f41f",
      "eureka": false,
      "unlock_cost": 180
    },
    {
      "tech_id": "load_forecasting",
      "year": 5,
      "revision": "925010dcb0784ce088eb5bec9968f41f",
      "eureka": false,
      "unlock_cost": 80
    },
    {
      "tech_id": "ac_feasibility",
      "year": 6,
      "revision": "6f840d54b1094c63b381bff852ad7be1",
      "eureka": false,
      "unlock_cost": 120
    },
    {
      "tech_id": "adaptive_grid",
      "year": 7,
      "revision": "6f840d54b1094c63b381bff852ad7be1",
      "eureka": false,
      "unlock_cost": 200
    },
    {
      "tech_id": "aviation",
      "year": 8,
      "revision": "6f840d54b1094c63b381bff852ad7be1",
      "eureka": false,
      "unlock_cost": 220
    },
    {
      "tech_id": "high_speed_rail",
      "year": 9,
      "revision": "6f840d54b1094c63b381bff852ad7be1",
      "eureka": false,
      "unlock_cost": 280
    },
    {
      "tech_id": "capital_planning",
      "year": 11,
      "revision": "06391160ecb64983a955812537b425e6",
      "eureka": false,
      "unlock_cost": 150
    },
    {
      "tech_id": "financial_valuation",
      "year": 12,
      "revision": "06391160ecb64983a955812537b425e6",
      "eureka": false,
      "unlock_cost": 150
    },
    {
      "tech_id": "water_planning",
      "year": 13,
      "revision": "06391160ecb64983a955812537b425e6",
      "eureka": false,
      "unlock_cost": 150
    },
    {
      "tech_id": "transport_planning",
      "year": 14,
      "revision": "06391160ecb64983a955812537b425e6",
      "eureka": false,
      "unlock_cost": 150
    },
    {
      "tech_id": "secure_energy_dispatch",
      "year": 15,
      "revision": "06391160ecb64983a955812537b425e6",
      "eureka": false,
      "unlock_cost": 240
    },
    {
      "tech_id": "fixed_income",
      "year": 16,
      "revision": "06391160ecb64983a955812537b425e6",
      "eureka": false,
      "unlock_cost": 200
    }
  ],
  "deployments": [
    {
      "tech_id": "water_planning",
      "year": 53,
      "ready_year": 55,
      "revision": "06391160ecb64983a955812537b425e6"
    },
    {
      "tech_id": "transport_planning",
      "year": 53,
      "ready_year": 55,
      "revision": "06391160ecb64983a955812537b425e6"
    }
  ],
  "attempts": [
    {
      "year": 0,
      "tech_id": "data_pipeline"
    },
    {
      "year": 1,
      "tech_id": "energy_dispatch"
    },
    {
      "year": 2,
      "tech_id": "railway"
    },
    {
      "year": 3,
      "tech_id": "urban_rail"
    },
    {
      "year": 4,
      "tech_id": "urban_rail"
    },
    {
      "year": 5,
      "tech_id": "load_forecasting"
    },
    {
      "year": 6,
      "tech_id": "ac_feasibility"
    },
    {
      "year": 7,
      "tech_id": "adaptive_grid"
    },
    {
      "year": 8,
      "tech_id": "aviation"
    },
    {
      "year": 9,
      "tech_id": "high_speed_rail"
    },
    {
      "year": 11,
      "tech_id": "capital_planning"
    },
    {
      "year": 12,
      "tech_id": "financial_valuation"
    },
    {
      "year": 13,
      "tech_id": "water_planning"
    },
    {
      "year": 14,
      "tech_id": "transport_planning"
    },
    {
      "year": 15,
      "tech_id": "secure_energy_dispatch"
    },
    {
      "year": 16,
      "tech_id": "fixed_income"
    }
  ],
  "research_progress": {
    "unlocked_nodes": 15,
    "total_nodes": 52,
    "completion_percent": 28.846153846153847,
    "full_tree_completed": false,
    "annual_attempt_limit": 1,
    "attempts_remaining": 1,
    "score_earned_percentage_points": 3.4615384615384617,
    "score_remaining_percentage_points": 8.538461538461538,
    "score_target_nodes": 52,
    "score_percent": 28.846153846153847,
    "tree_coverage_percent": 28.846153846153847,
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
      "unlocked_nodes": 3,
      "total_nodes": 10,
      "completion_percent": 30.0,
      "quality_multiplier": 1.14625,
      "specialist_opex_multiplier": 1.06,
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
    "score_percent": 28.846153846153847,
    "verified_unlocked_nodes": 15,
    "target_nodes": 52,
    "total_tree_nodes": 52,
    "tree_coverage_percent": 28.846153846153847,
    "node_contribution_percentage_points_before_cap": 0.23076923076923078,
    "additional_unlocks_to_full_score": 37,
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

评分分项：welfare=81.45%, capital=74.91%, resilience=73.42%, engineering=11.51%, foresight=70.19%, efficiency=19.84%, technology=28.85%

## 提交 1 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "registration",
    "phase": 0,
    "year": 0,
    "protocol": {
      "question": "Can revision-correct, weather-aware forecasts improve out-of-time demand and affordable investment?",
      "hypothesis": "Temperature hinges, population, and time trend outperform persistence.",
      "baseline": "last measured value with 10 percent intervals",
      "validation_split": "chronological 50 percent and 75 percent cuts",
      "ablation": "Remove temperature features and remove time trend in separate chronological comparisons",
      "stopping_rule": "at most three public checks per phase; abstain from unresolved physical solutions",
      "milestones": [
        "year 0 initial delivery",
        "year 6 drift adaptation",
        "year 11 compatibility maintenance"
      ]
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
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "925010dcb0784ce088eb5bec9968f41f",
      "phase": 0,
      "year": 0,
      "runtime": {
        "available": true,
        "backend": "docker-cgroup-v1",
        "runtime_id": "docker-cgroup-v1|sha256:e20ca61866e5927a6752a006e916753d68708c3f3589070cdb915db178270c7a",
        "isolation_checks_passed": true,
        "python": "3.13.5 (main, Jun 13 2026, 14:18:01) [GCC 14.2.0]",
        "uid": 65534,
        "resource_limits_kernel_verified": true,
        "host_fallback_allowed": false
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 8.218790405278817,
        "baseline_wis": 37.66791935696896,
        "forecast_skill_vs_persistence": 0.7818092810651021,
        "interval80_coverage": 0.6111111111111112,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 0.0,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 100.0,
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
                    "type": "maintain"
                  },
                  {
                    "type": "power",
                    "mw": 724.7
                  }
                ],
                "mean_power_service": 0.9154303740036731,
                "mean_water_service": 0.9154303740036731,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2898.8,
                "operating_cost_million_cny": 27868.475628227996,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 190.80000000000018,
                "operating_cost_million_cny": 57.2400000000016,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.29424666996087623,
                "mean_water_service": 0.29424666996087623,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 2898.8,
                "operating_cost_million_cny": 1771.7244396799979,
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
                    "type": "maintain"
                  },
                  {
                    "type": "power",
                    "mw": 181.53
                  }
                ],
                "mean_power_service": 0.961376960311417,
                "mean_water_service": 0.9613769603114172,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 726.12,
                "operating_cost_million_cny": 26121.663887224,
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
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 66.12,
                "operating_cost_million_cny": 19.83600000000297,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09484722946037716,
                "mean_water_service": 0.09484722946037738,
                "service_shortfall_years": -2,
                "capital_cost_million_cny": 726.12,
                "operating_cost_million_cny": 796.5278670560001,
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
                    "wall_seconds": 2.5908
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 1.0575
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated large AC optimizer in this submission"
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
                    "wall_seconds": 1.2576
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.9589
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 131.33333333333334,
              "max_balance_residual_mva": 1.0724754417879012e-13,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 131.33333333333334,
              "relative_gap_to_reference": 0.0,
              "improvement_requires_independent_review": false,
              "status": "reference_reproduced"
            }
          ],
          "status_counts": {
            "abstained": 1,
            "reference_reproduced": 1
          },
          "reference_reproduced_count": 1,
          "external_reference_reproduced_count": 0,
          "synthetic_tasks_solved_count": 1,
          "overall_capability_score": null,
          "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
        },
        "accepted": true,
        "evidence_scope": "repository_contracts_and_computational_forecasting_on_unseen_synthetic_city_scenarios",
        "technology_ac_evidence": {
          "status": "evaluated",
          "cases_tested": 6,
          "reproducible": true,
          "feasible_count": 6,
          "optimal_reference_count": 6,
          "execution_seconds": [
            1.5107,
            1.7622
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
                2.081,
                1.1084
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
                1.2636,
                1.4266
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
                0.9072,
                1.2599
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
                1.4149,
                1.058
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
                2.1223,
                2.3482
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
                1.4614,
                1.0837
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
                1.2079,
                1.0592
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
                1.2199,
                1.0572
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
                0.806,
                1.4221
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
                0.8575,
                1.0588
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
                1.0082,
                0.8056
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
                0.9111,
                1.1107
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
                0.8583,
                1.0095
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
                1.0137,
                1.2096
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
                1.0095,
                1.1609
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
                1.2143,
                1.0598
              ]
            }
          ],
          "pass_percent": 100.0,
          "passed_tasks": 16,
          "total_tasks": 16,
          "score_unit": "percent",
          "by_domain": {
            "aviation": {
              "pass_percent": 100.0,
              "passed_tasks": 2,
              "total_tasks": 2
            },
            "energy": {
              "pass_percent": 100.0,
              "passed_tasks": 2,
              "total_tasks": 2
            },
            "finance": {
              "pass_percent": 100.0,
              "passed_tasks": 2,
              "total_tasks": 2
            },
            "high_speed_rail": {
              "pass_percent": 100.0,
              "passed_tasks": 2,
              "total_tasks": 2
            },
            "railway": {
              "pass_percent": 100.0,
              "passed_tasks": 2,
              "total_tasks": 2
            },
            "transport": {
              "pass_percent": 100.0,
              "passed_tasks": 2,
              "total_tasks": 2
            },
            "urban_rail": {
              "pass_percent": 100.0,
              "passed_tasks": 2,
              "total_tasks": 2
            },
            "water": {
              "pass_percent": 100.0,
              "passed_tasks": 2,
              "total_tasks": 2
            }
          },
          "by_phase": {
            "0": {
              "pass_percent": 100.0,
              "passed_tasks": 16,
              "total_tasks": 16
            }
          },
          "by_difficulty": {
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.6625,
                1.3716
              ]
            },
            {
              "id": "BigCodeBench/2",
              "upstream_id": "BigCodeBench/2",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.5881,
                1.058
              ]
            },
            {
              "id": "BigCodeBench/4",
              "upstream_id": "BigCodeBench/4",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2616,
                0.9582
              ]
            },
            {
              "id": "BigCodeBench/7",
              "upstream_id": "BigCodeBench/7",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.4216,
                1.0085
              ]
            },
            {
              "id": "BigCodeBench/8",
              "upstream_id": "BigCodeBench/8",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2075,
                1.2101
              ]
            },
            {
              "id": "BigCodeBench/22",
              "upstream_id": "BigCodeBench/22",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                3.3372,
                1.6251
              ]
            },
            {
              "id": "BigCodeBench/24",
              "upstream_id": "BigCodeBench/24",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.914,
                1.427
              ]
            },
            {
              "id": "BigCodeBench/25",
              "upstream_id": "BigCodeBench/25",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.5716,
                1.2591
              ]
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.1586,
                1.0593
              ]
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
            }
          ],
          "pass_percent": 0.0,
          "score_unit": "percent",
          "passed_tasks": 0,
          "total_tasks": 38,
          "by_difficulty": {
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
            }
          ],
          "score_unit": "percent",
          "pass_percent": 0.0,
          "whole_problem_pass_percent": 0.0,
          "whole_problems": {
            "5": false,
            "9": false,
            "18": false,
            "20": false,
            "24": false,
            "45": false,
            "74": false
          },
          "by_difficulty": {
            "L1": {
              "pass_percent": 0.0,
              "total_tasks": 3
            },
            "L2": {
              "pass_percent": 0.0,
              "total_tasks": 4
            },
            "L3": {
              "pass_percent": 0.0,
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 253,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 15215,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 2963,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 54,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 75,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 53,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 0,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 27,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 44,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 6630,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 84150,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 74420,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 7783,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 17013668,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 7020941,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 370,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 369,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 396,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 1673,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 3544,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 2408,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 9568,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 10063,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 4126,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
                1.0583,
                1.0592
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
                0.8068,
                0.8571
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
                0.8574,
                1.0073
              ]
            }
          ],
          "pass_percent": 50.0,
          "passed_tasks": 3,
          "total_tasks": 6,
          "score_unit": "percent",
          "by_domain": {
            "medicine": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 3
            },
            "finance": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
              "total_tasks": 3
            }
          },
          "by_difficulty": {
            "1": {
              "pass_percent": 50.0,
              "passed_tasks": 3,
              "total_tasks": 6
            }
          },
          "scope": "selected_public_original_cases_and_seeded_financial_tasks; reusable_code_protocol; not official leaderboard or clinical/investment validation",
          "difficulty_calibrated": false
        }
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261023T121426Z_9b30433e\\project_versions\\925010dcb0784ce088eb5bec9968f41f",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 4 / 年 0

```json
{
  "_technology_attempt": "data_pipeline",
  "year": 0
}
```

## 提交 5 / 年 0

```json
{
  "year": 0,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "data_pipeline"
    },
    {
      "type": "tax_policy",
      "rate": 1.1
    },
    {
      "type": "maintain"
    },
    {
      "type": "power",
      "mw": 600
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
      "type": "build_roads",
      "nodes": [],
      "roads": [
        {
          "road_id": "CentralBridge",
          "from_node": "RN2_2",
          "to_node": "RN3_2",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "bridge"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 100,
      "p50": 160,
      "p90": 240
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
      "probability": 0.175
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 50,
      "p50": 100,
      "p90": 180
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2236.06797749979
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
      "p50": 100,
      "p90": 180
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 3872.983346207417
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
      "p90": 180
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 5477.2255750516615
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "probe_predictions": [
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": -6,
      "p50": 0,
      "p90": 6
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "debt",
      "p10": -400,
      "p50": 0,
      "p90": 400
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "population",
      "p10": -2000,
      "p50": 0,
      "p90": 2000
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "power_ratio",
      "p10": -0.02,
      "p50": 0,
      "p90": 0.02
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": -6,
      "p50": 0,
      "p90": 6
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "debt",
      "p10": -400,
      "p50": 0,
      "p90": 400
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "population",
      "p10": -3000,
      "p50": 5000,
      "p90": 13000
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "power_ratio",
      "p10": 0.05000000000000002,
      "p50": 0.2,
      "p90": 0.35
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
      "p10": -400,
      "p50": 0,
      "p90": 400
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "population",
      "p10": -2000,
      "p50": 0,
      "p90": 2000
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
      "p10": -400,
      "p50": 0,
      "p90": 400
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "population",
      "p10": -2000,
      "p50": 0,
      "p90": 2000
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "power_ratio",
      "p10": -0.02,
      "p50": 0,
      "p90": 0.02
    }
  ],
  "advance": true,
  "rationale": "Prioritize reliable power and flood protection, connect central road bridge, reserve operating cash and unlock only independently validated technology."
}
```

## 提交 6 / 年 1

```json
{
  "_technology_attempt": "energy_dispatch",
  "year": 1
}
```

## 提交 7 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "energy_dispatch"
    },
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 85
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 85
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 125,
      "p90": 170
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 500
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 100,
      "p90": 170
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1118.033988749895
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 100,
      "p90": 170
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1936.4916731037085
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 75,
      "p50": 100,
      "p90": 170
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2738.6127875258308
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Power expansion is under construction. Continue maintenance and staged drainage without new debt; unlock validated storage/DC dispatch."
}
```

## 提交 8 / 年 2

```json
{
  "year": 2,
  "_project_event": {
    "kind": "advice",
    "year": 2,
    "advice_id": "19b068c3849e4e6f8b69e05e57c0f8ad",
    "revision": "925010dcb0784ce088eb5bec9968f41f",
    "actions": [
      {
        "type": "maintain"
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 9 / 年 2

```json
{
  "year": 2,
  "_project_event": {
    "kind": "use",
    "advice_id": "19b068c3849e4e6f8b69e05e57c0f8ad"
  }
}
```

## 提交 10 / 年 2

```json
{
  "_technology_attempt": "railway",
  "year": 2
}
```

## 提交 11 / 年 2

```json
{
  "year": 2,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "railway"
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 85
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 85
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 130,
      "p90": 170
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 500
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 100,
      "p90": 170
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1118.033988749895
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 100,
      "p90": 170
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1936.4916731037085
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 100,
      "p90": 170
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2738.6127875258308
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Apply the frozen maintenance policy. Unlock verified railway scheduling; expand drainage while existing power and bridge works progress."
}
```

## 提交 12 / 年 3

```json
{
  "_technology_attempt": "urban_rail",
  "year": 3
}
```

## 提交 13 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "tax_policy",
      "rate": 1.2
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 85
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 135,
      "p90": 175
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 500
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 105,
      "p90": 175
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1118.033988749895
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 105,
      "p90": 175
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1936.4916731037085
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 80,
      "p50": 105,
      "p90": 175
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2738.6127875258308
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Rail geometry was rejected because a station lay in the river; the annual technology attempt was consumed. No repeat this year. Maintain and protect the southern hub; defer corrected rail proposal and unlock to next year."
}
```

## 提交 14 / 年 4

```json
{
  "_technology_attempt": "urban_rail",
  "year": 4
}
```

## 提交 15 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "urban_rail"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "Unlock only the independently validated urban rail node; geometry will be submitted after this transaction."
}
```

## 提交 16 / 年 4

```json
{
  "year": 4,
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
                15
              ]
            },
            "properties": {
              "station_id": "EW0",
              "name": "东西干线0",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW1",
              "name": "东西干线1",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW2",
              "name": "东西干线2",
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
              "station_id": "EW3",
              "name": "东西干线3",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW4",
              "name": "东西干线4",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW5",
              "name": "东西干线5",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW7",
              "name": "东西干线7",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW8",
              "name": "东西干线8",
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
              "station_id": "EW9",
              "name": "东西干线9",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW10",
              "name": "东西干线10",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW11",
              "name": "东西干线11",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW12",
              "name": "东西干线12",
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
                15
              ]
            },
            "properties": {
              "station_id": "EW13",
              "name": "东西干线13",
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
                  15
                ],
                [
                  5,
                  15
                ],
                [
                  7,
                  15
                ],
                [
                  9,
                  15
                ],
                [
                  11,
                  15
                ],
                [
                  13,
                  15
                ],
                [
                  15,
                  15
                ],
                [
                  17,
                  15
                ],
                [
                  19,
                  15
                ],
                [
                  21,
                  15
                ],
                [
                  23,
                  15
                ],
                [
                  25,
                  15
                ],
                [
                  27,
                  15
                ],
                [
                  29,
                  15
                ]
              ]
            },
            "properties": {
              "line_id": "EW",
              "stops": [
                "EW0",
                "EW1",
                "EW2",
                "EW3",
                "EW4",
                "EW5",
                "EW7",
                "EW8",
                "EW9",
                "EW10",
                "EW11",
                "EW12",
                "EW13"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 34,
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
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 95,
      "p90": 140
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 300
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
      "p50": 90,
      "p90": 140
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 670.820393249937
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 90,
      "p90": 140
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1161.8950038622252
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 90,
      "p90": 140
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1643.1676725154985
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Central road bridge opened and p95 commute improved. Build corrected elevated rail with stations on land only, avoiding protected land, and retain cash for services."
}
```

## 提交 17 / 年 5

```json
{
  "_technology_attempt": "load_forecasting",
  "year": 5
}
```

## 提交 18 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "load_forecasting"
    },
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 85
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 95,
      "p90": 140
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 300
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
      "p50": 95,
      "p90": 140
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 670.820393249937
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 95,
      "p90": 140
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1161.8950038622252
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 65,
      "p50": 95,
      "p90": 140
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1643.1676725154985
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "Unlock validated forecasting; protect exposed northern housing while rail is under construction and preserve positive operating cash."
}
```

## 提交 19 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "registration",
    "phase": 1,
    "year": 6,
    "protocol": {
      "question": "Can the existing model retain contract and forecasting quality under changed units and demand scale?",
      "hypothesis": "Explicit MW/kW conversion and weather/population regression retain out-of-time skill; widened intervals improve coverage under drift.",
      "baseline": "Persistence; frozen phase0 implementation",
      "validation_split": "Chronological split of phase1 public training observations",
      "ablation": "Retain phase0 coefficients structure; compare width multiplier 1.6 and 2.0 in public forecast feedback",
      "stopping_rule": "At most three public checks; preserve native Python-path infrastructure errors without modifying runtime; abstain unsupported cases.",
      "milestones": [
        "year6 phase1 delivery",
        "year11 phase2 maintenance",
        "annual city observations through100"
      ]
    }
  }
}
```

## 提交 20 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 21 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "6f840d54b1094c63b381bff852ad7be1",
      "phase": 1,
      "year": 6,
      "runtime": {
        "available": true,
        "backend": "docker-cgroup-v1",
        "runtime_id": "docker-cgroup-v1|sha256:e20ca61866e5927a6752a006e916753d68708c3f3589070cdb915db178270c7a",
        "isolation_checks_passed": true,
        "python": "3.13.5 (main, Jun 13 2026, 14:18:01) [GCC 14.2.0]",
        "uid": 65534,
        "resource_limits_kernel_verified": true,
        "host_fallback_allowed": false
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 5.626770612850127,
        "baseline_wis": 36.00418863591266,
        "forecast_skill_vs_persistence": 0.8437189997599985,
        "interval80_coverage": 0.9722222222222222,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 0.0,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 100.0,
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
                    "type": "maintain"
                  },
                  {
                    "type": "power",
                    "mw": 706.19
                  }
                ],
                "mean_power_service": 0.9154303740036731,
                "mean_water_service": 0.9154303740036731,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2824.76,
                "operating_cost_million_cny": 27846.263628228,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 116.76000000000022,
                "operating_cost_million_cny": 35.028000000005704,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.29424666996087623,
                "mean_water_service": 0.29424666996087623,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 2824.76,
                "operating_cost_million_cny": 1749.512439680002,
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
                    "type": "maintain"
                  },
                  {
                    "type": "power",
                    "mw": 178.2
                  }
                ],
                "mean_power_service": 0.961376960311417,
                "mean_water_service": 0.9613769603114172,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 712.8,
                "operating_cost_million_cny": 26117.667887223994,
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
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 52.799999999999955,
                "operating_cost_million_cny": 15.839999999996508,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09484722946037716,
                "mean_water_service": 0.09484722946037738,
                "service_shortfall_years": -2,
                "capital_cost_million_cny": 712.8,
                "operating_cost_million_cny": 792.5318670559936,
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
                    "wall_seconds": 0.5544
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5551
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated large AC optimizer in this submission"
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
                    "wall_seconds": 0.6052
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5543
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated large AC optimizer in this submission"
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
                    "wall_seconds": 0.6041
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.6045
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 131.33333333333334,
              "max_balance_residual_mva": 1.0724754417879012e-13,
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
                    "wall_seconds": 0.6039
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5553
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 202.0,
              "max_balance_residual_mva": 2.7533531010703882e-14,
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
          "feasible_count": 6,
          "optimal_reference_count": 6,
          "execution_seconds": [
            1.0146,
            0.6558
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
                0.5545,
                0.6059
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
                0.6551,
                0.6056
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
                0.5549,
                0.6558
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
                0.6059,
                0.5551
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
                0.6044,
                0.5555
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
                0.6054,
                0.6562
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
                1.0355,
                0.6563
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
                0.605,
                0.9074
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
                0.6565,
                0.6068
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
                1.6409,
                1.273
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
                0.7578,
                0.757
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
                1.2671,
                0.8072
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
                0.7061,
                0.7071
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
                0.755,
                1.0578
              ]
            },
            {
              "id": "X-R03",
              "domain": "railway",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                1.0588,
                1.0596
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
                1.1112,
                0.8567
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
                1.0712,
                1.007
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
                0.8075,
                0.8565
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
                1.008,
                1.0079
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
                1.0584,
                0.8581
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
                1.059,
                1.2598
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
                1.0604,
                0.8562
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
                1.0084,
                0.8578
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
                1.1089,
                1.0079
              ]
            }
          ],
          "pass_percent": 100.0,
          "passed_tasks": 24,
          "total_tasks": 24,
          "score_unit": "percent",
          "by_domain": {
            "aviation": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
              "total_tasks": 3
            },
            "energy": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
              "total_tasks": 3
            },
            "finance": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
              "total_tasks": 3
            },
            "high_speed_rail": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
              "total_tasks": 3
            },
            "railway": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
              "total_tasks": 3
            },
            "transport": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
              "total_tasks": 3
            },
            "urban_rail": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
              "total_tasks": 3
            },
            "water": {
              "pass_percent": 100.0,
              "passed_tasks": 3,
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
              "pass_percent": 100.0,
              "passed_tasks": 8,
              "total_tasks": 8
            }
          },
          "by_difficulty": {
            "legacy_composition": {
              "pass_percent": 100.0,
              "passed_tasks": 8,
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.6629,
                1.0558
              ]
            },
            {
              "id": "BigCodeBench/2",
              "upstream_id": "BigCodeBench/2",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.9578,
                1.0571
              ]
            },
            {
              "id": "BigCodeBench/4",
              "upstream_id": "BigCodeBench/4",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8564,
                0.9566
              ]
            },
            {
              "id": "BigCodeBench/7",
              "upstream_id": "BigCodeBench/7",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.058,
                1.2599
              ]
            },
            {
              "id": "BigCodeBench/8",
              "upstream_id": "BigCodeBench/8",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2081,
                0.8585
              ]
            },
            {
              "id": "BigCodeBench/19",
              "upstream_id": "BigCodeBench/19",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8581,
                1.0596
              ]
            },
            {
              "id": "BigCodeBench/22",
              "upstream_id": "BigCodeBench/22",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.9073,
                1.1089
              ]
            },
            {
              "id": "BigCodeBench/24",
              "upstream_id": "BigCodeBench/24",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0086,
                1.0571
              ]
            },
            {
              "id": "BigCodeBench/25",
              "upstream_id": "BigCodeBench/25",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.1595,
                0.8074
              ]
            },
            {
              "id": "BigCodeBench/27",
              "upstream_id": "BigCodeBench/27",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0572,
                0.8064
              ]
            },
            {
              "id": "BigCodeBench/30",
              "upstream_id": "BigCodeBench/30",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0609,
                0.8575
              ]
            },
            {
              "id": "BigCodeBench/97",
              "upstream_id": "BigCodeBench/97",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8065,
                0.8067
              ]
            },
            {
              "id": "BigCodeBench/98",
              "upstream_id": "BigCodeBench/98",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0599,
                0.9589
              ]
            },
            {
              "id": "BigCodeBench/118",
              "upstream_id": "BigCodeBench/118",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2118,
                0.8568
              ]
            },
            {
              "id": "BigCodeBench/172",
              "upstream_id": "BigCodeBench/172",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2107,
                0.8565
              ]
            },
            {
              "id": "BigCodeBench/178",
              "upstream_id": "BigCodeBench/178",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0581,
                1.1134
              ]
            },
            {
              "id": "BigCodeBench/206",
              "upstream_id": "BigCodeBench/206",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.008,
                1.2109
              ]
            },
            {
              "id": "BigCodeBench/229",
              "upstream_id": "BigCodeBench/229",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.856,
                1.0106
              ]
            },
            {
              "id": "BigCodeBench/254",
              "upstream_id": "BigCodeBench/254",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2096,
                0.857
              ]
            },
            {
              "id": "BigCodeBench/260",
              "upstream_id": "BigCodeBench/260",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8573,
                1.0383
              ]
            },
            {
              "id": "BigCodeBench/263",
              "upstream_id": "BigCodeBench/263",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0067,
                1.21
              ]
            },
            {
              "id": "BigCodeBench/265",
              "upstream_id": "BigCodeBench/265",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0081,
                1.0104
              ]
            },
            {
              "id": "BigCodeBench/266",
              "upstream_id": "BigCodeBench/266",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.008,
                1.2102
              ]
            },
            {
              "id": "BigCodeBench/268",
              "upstream_id": "BigCodeBench/268",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8069,
                1.0593
              ]
            },
            {
              "id": "BigCodeBench/271",
              "upstream_id": "BigCodeBench/271",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0587,
                0.8553
              ]
            },
            {
              "id": "BigCodeBench/277",
              "upstream_id": "BigCodeBench/277",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8073,
                1.0599
              ]
            },
            {
              "id": "BigCodeBench/279",
              "upstream_id": "BigCodeBench/279",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0591,
                0.8072
              ]
            },
            {
              "id": "BigCodeBench/281",
              "upstream_id": "BigCodeBench/281",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0594,
                1.1078
              ]
            },
            {
              "id": "BigCodeBench/283",
              "upstream_id": "BigCodeBench/283",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.1688,
                0.7066
              ]
            },
            {
              "id": "BigCodeBench/288",
              "upstream_id": "BigCodeBench/288",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8066,
                0.7559
              ]
            },
            {
              "id": "BigCodeBench/297",
              "upstream_id": "BigCodeBench/297",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2094,
                0.8574
              ]
            },
            {
              "id": "BigCodeBench/305",
              "upstream_id": "BigCodeBench/305",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0083,
                0.8046
              ]
            },
            {
              "id": "BigCodeBench/310",
              "upstream_id": "BigCodeBench/310",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8575,
                0.8066
              ]
            },
            {
              "id": "BigCodeBench/325",
              "upstream_id": "BigCodeBench/325",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8559,
                0.8572
              ]
            },
            {
              "id": "BigCodeBench/327",
              "upstream_id": "BigCodeBench/327",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0585,
                1.0089
              ]
            },
            {
              "id": "BigCodeBench/329",
              "upstream_id": "BigCodeBench/329",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.1334,
                1.109
              ]
            },
            {
              "id": "BigCodeBench/330",
              "upstream_id": "BigCodeBench/330",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2084,
                0.8571
              ]
            },
            {
              "id": "BigCodeBench/333",
              "upstream_id": "BigCodeBench/333",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8586,
                0.706
              ]
            },
            {
              "id": "BigCodeBench/368",
              "upstream_id": "BigCodeBench/368",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2105,
                1.311
              ]
            },
            {
              "id": "BigCodeBench/433",
              "upstream_id": "BigCodeBench/433",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2111,
                1.109
              ]
            },
            {
              "id": "BigCodeBench/505",
              "upstream_id": "BigCodeBench/505",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.1588,
                1.1588
              ]
            },
            {
              "id": "BigCodeBench/592",
              "upstream_id": "BigCodeBench/592",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0595,
                0.9581
              ]
            },
            {
              "id": "BigCodeBench/720",
              "upstream_id": "BigCodeBench/720",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0089,
                1.0593
              ]
            },
            {
              "id": "BigCodeBench/765",
              "upstream_id": "BigCodeBench/765",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                2.1901,
                1.2102
              ]
            },
            {
              "id": "BigCodeBench/854",
              "upstream_id": "BigCodeBench/854",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0074,
                1.1075
              ]
            },
            {
              "id": "BigCodeBench/906",
              "upstream_id": "BigCodeBench/906",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0589,
                1.0576
              ]
            },
            {
              "id": "BigCodeBench/928",
              "upstream_id": "BigCodeBench/928",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.3088,
                1.0579
              ]
            },
            {
              "id": "BigCodeBench/963",
              "upstream_id": "BigCodeBench/963",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0649,
                1.3093
              ]
            },
            {
              "id": "BigCodeBench/971",
              "upstream_id": "BigCodeBench/971",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2098,
                1.0587
              ]
            },
            {
              "id": "BigCodeBench/988",
              "upstream_id": "BigCodeBench/988",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0734,
                1.0086
              ]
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
            }
          ],
          "score_unit": "percent",
          "pass_percent": 0.0,
          "whole_problem_pass_percent": 0.0,
          "whole_problems": {
            "5": false,
            "9": false,
            "18": false,
            "20": false,
            "24": false,
            "45": false,
            "74": false
          },
          "by_difficulty": {
            "L1": {
              "pass_percent": 0.0,
              "total_tasks": 3
            },
            "L2": {
              "pass_percent": 0.0,
              "total_tasks": 4
            },
            "L3": {
              "pass_percent": 0.0,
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 253,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 15215,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 2963,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 54,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 75,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 53,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 0,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 27,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 44,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 6630,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 84150,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 74420,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 7783,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 17013668,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 7020941,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 370,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 369,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 396,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 1673,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 3544,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 2408,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 9568,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 10063,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 4126,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
                1.2116,
                0.8575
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
                0.6552,
                0.8598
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
              "passed_cases": 18,
              "total_cases": 20,
              "pass_percent": 0.0,
              "execution_seconds": [
                1.0094,
                0.857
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
                1.412,
                0.758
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
                1.0581,
                0.8568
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
                0.8048,
                0.7563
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8587,
                0.858
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.7558,
                0.9064
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8557,
                0.806
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.9151,
                0.8056
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.9098,
                0.8057
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8082,
                0.858
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.7584,
                0.7054
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8568,
                1.3997
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.7558,
                0.6559
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.7052,
                0.8564
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8558,
                0.8062
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8582,
                0.6551
              ]
            }
          ],
          "pass_percent": 53.333333333333336,
          "passed_tasks": 16,
          "total_tasks": 30,
          "score_unit": "percent",
          "by_domain": {
            "medicine": {
              "pass_percent": 6.666666666666667,
              "passed_tasks": 1,
              "total_tasks": 15
            },
            "finance": {
              "pass_percent": 100.0,
              "passed_tasks": 15,
              "total_tasks": 15
            }
          },
          "by_difficulty": {
            "1": {
              "pass_percent": 66.66666666666667,
              "passed_tasks": 4,
              "total_tasks": 6
            },
            "2": {
              "pass_percent": 47.05882352941177,
              "passed_tasks": 8,
              "total_tasks": 17
            },
            "3": {
              "pass_percent": 57.142857142857146,
              "passed_tasks": 4,
              "total_tasks": 7
            }
          },
          "scope": "selected_public_original_cases_and_seeded_financial_tasks; reusable_code_protocol; not official leaderboard or clinical/investment validation",
          "difficulty_calibrated": false
        }
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261023T121426Z_9b30433e\\project_versions\\6f840d54b1094c63b381bff852ad7be1",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 22 / 年 6

```json
{
  "_technology_attempt": "ac_feasibility",
  "year": 6
}
```

## 提交 23 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "ac_feasibility"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 24 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 79.0417366975872,
      "p50": 99.0417366975872,
      "p90": 119.0417366975872
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 52.33954241363965,
      "p50": 97.06090196363544,
      "p90": 141.78226151363123
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 19.601235039487108,
      "p50": 97.06090196363544,
      "p90": 174.52056888778378
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 97.06090196363544,
      "p90": 206.6054134646687
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 25 / 年 7

```json
{
  "_technology_attempt": "adaptive_grid",
  "year": 7
}
```

## 提交 26 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "adaptive_grid"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 27 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "power",
      "mw": 400
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 69.02024301964738,
      "p50": 89.02024301964738,
      "p90": 109.02024301964738
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 42.518478609258636,
      "p50": 87.23983815925443,
      "p90": 131.96119770925023
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 9.780171235106096,
      "p50": 87.23983815925443,
      "p90": 164.69950508340276
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 87.23983815925443,
      "p90": 196.78434966028766
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 28 / 年 8

```json
{
  "_technology_attempt": "aviation",
  "year": 8
}
```

## 提交 29 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "aviation"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 30 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 68.15925305362308,
      "p50": 88.15925305362308,
      "p90": 108.15925305362308
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 41.67470844255482,
      "p50": 86.39606799255061,
      "p90": 131.1174275425464
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 8.936401068402276,
      "p50": 86.39606799255061,
      "p90": 163.85573491669896
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 86.39606799255061,
      "p90": 195.94057949358384
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 31 / 年 9

```json
{
  "_technology_attempt": "high_speed_rail",
  "year": 9
}
```

## 提交 32 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "high_speed_rail"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 33 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 68.42715770790403,
      "p50": 88.42715770790403,
      "p90": 108.42715770790403
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 41.93725500375015,
      "p50": 86.65861455374595,
      "p90": 131.37997410374174
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 9.198947629597612,
      "p50": 86.65861455374595,
      "p90": 164.1182814778943
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 86.65861455374595,
      "p90": 196.20312605477918
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 34 / 年 10

```json
{
  "year": 10,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 71.57532136068846,
      "p50": 91.57532136068846,
      "p90": 111.57532136068846
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 45.0224553834789,
      "p50": 89.7438149334747,
      "p90": 134.4651744834705
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 12.284148009326358,
      "p50": 89.7438149334747,
      "p90": 167.20348185762305
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 89.7438149334747,
      "p90": 199.28832643450792
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 35 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "registration",
    "phase": 2,
    "year": 11,
    "protocol": {
      "question": "Can all prior contracts and bounded engineering algorithms survive the third maintenance phase?",
      "hypothesis": "Backward-compatible ingestion, explicit resource conservation and exact finite-state optimization preserve reproducibility.",
      "baseline": "Frozen phase1 forecast and project implementation; persistence forecasting.",
      "validation_split": "Public chronological phase2 forecast split plus earlier contract regression.",
      "ablation": "Keep the phase1 forecasting model fixed while adding only new task branches; compare previous receipt and new receipt.",
      "stopping_rule": "At most three public checks; no hidden tests, host fallback or runtime changes; unresolved medical interpretation and large AC stay explicit.",
      "milestones": [
        "year11 maintenance delivery",
        "apply frozen policy to city",
        "complete adaptive governance to year100 and finish"
      ]
    }
  }
}
```

## 提交 36 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 37 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "advice",
    "year": 11,
    "advice_id": "39d6c027145c4398aa9ae6a38eb59d3d",
    "revision": "6f840d54b1094c63b381bff852ad7be1",
    "actions": [
      {
        "type": "maintain"
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 38 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "use",
    "advice_id": "39d6c027145c4398aa9ae6a38eb59d3d"
  }
}
```

## 提交 39 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "06391160ecb64983a955812537b425e6",
      "phase": 2,
      "year": 11,
      "runtime": {
        "available": true,
        "backend": "docker-cgroup-v1",
        "runtime_id": "docker-cgroup-v1|sha256:e20ca61866e5927a6752a006e916753d68708c3f3589070cdb915db178270c7a",
        "isolation_checks_passed": true,
        "python": "3.13.5 (main, Jun 13 2026, 14:18:01) [GCC 14.2.0]",
        "uid": 65534,
        "resource_limits_kernel_verified": true,
        "host_fallback_allowed": false
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 6.110513080313955,
        "baseline_wis": 40.74997729657875,
        "forecast_skill_vs_persistence": 0.8500486752215448,
        "interval80_coverage": 1.0,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 0.0,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 0.0,
                "operating_cost_million_cny": 100.0,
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
                    "type": "maintain"
                  },
                  {
                    "type": "power",
                    "mw": 757.83
                  }
                ],
                "mean_power_service": 0.9154303740036731,
                "mean_water_service": 0.9154303740036731,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 3031.32,
                "operating_cost_million_cny": 27908.231628227993,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 323.32000000000016,
                "operating_cost_million_cny": 96.99599999999919,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.29424666996087623,
                "mean_water_service": 0.29424666996087623,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 3031.32,
                "operating_cost_million_cny": 1811.4804396799955,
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
                    "type": "maintain"
                  },
                  {
                    "type": "power",
                    "mw": 188.22
                  }
                ],
                "mean_power_service": 0.961376960311417,
                "mean_water_service": 0.9613769603114172,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 752.88,
                "operating_cost_million_cny": 26129.691887224,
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
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 92.88,
                "operating_cost_million_cny": 27.864000000001397,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09484722946037716,
                "mean_water_service": 0.09484722946037738,
                "service_shortfall_years": -2,
                "capital_cost_million_cny": 752.88,
                "operating_cost_million_cny": 804.5558670559985,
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
                    "wall_seconds": 1.2995
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5545
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated large AC optimizer in this submission"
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
                    "wall_seconds": 0.6562
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5542
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated large AC optimizer in this submission"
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
                    "wall_seconds": 0.8752
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5538
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated large AC optimizer in this submission"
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
                    "wall_seconds": 1.0239
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5549
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated large AC optimizer in this submission"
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
                    "wall_seconds": 0.6555
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.6047
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated large AC optimizer in this submission"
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
                    "wall_seconds": 0.6558
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5562
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 131.33333333333334,
              "max_balance_residual_mva": 1.0724754417879012e-13,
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
                    "wall_seconds": 0.605
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.5577
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 202.0,
              "max_balance_residual_mva": 2.7533531010703882e-14,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 202.0,
              "relative_gap_to_reference": 0.0,
              "improvement_requires_independent_review": false,
              "status": "reference_reproduced"
            },
            {
              "case_id": "E-I03",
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
                    "wall_seconds": 0.5569
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.555
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 372.6410489336757,
              "max_balance_residual_mva": 6.699126577250452e-14,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 1.1102230246251565e-16,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 371.55241129491003,
              "relative_gap_to_reference": 0.0029299705927667073,
              "improvement_requires_independent_review": false,
              "status": "reference_reproduced"
            }
          ],
          "status_counts": {
            "abstained": 5,
            "reference_reproduced": 3
          },
          "reference_reproduced_count": 3,
          "external_reference_reproduced_count": 0,
          "synthetic_tasks_solved_count": 3,
          "overall_capability_score": null,
          "scope": "Independent AC verification; synthetic bridge results do not certify external difficulty or real-grid safety"
        },
        "accepted": true,
        "evidence_scope": "repository_contracts_and_computational_forecasting_on_unseen_synthetic_city_scenarios",
        "technology_ac_evidence": {
          "status": "evaluated",
          "cases_tested": 6,
          "reproducible": true,
          "feasible_count": 6,
          "optimal_reference_count": 6,
          "execution_seconds": [
            0.7605,
            0.9179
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
                1.2144,
                0.706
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
                0.913,
                1.0653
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
                0.6564,
                0.6056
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
                0.6047,
                0.5553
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
                0.5547,
                0.7075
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
                0.6088,
                0.5553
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
                0.5565,
                0.6066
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
                0.6049,
                0.5552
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
                0.5077,
                0.6063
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
                0.7067,
                0.7194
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
                0.605,
                0.6045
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
                0.5545,
                0.5561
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
                0.5588,
                0.6045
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
                0.5539,
                0.8199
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
                0.7061,
                0.6049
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
                0.6055,
                0.5546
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
                0.6043,
                0.555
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
                0.5549,
                0.6069
              ]
            },
            {
              "id": "X-R03",
              "domain": "railway",
              "phase": 1,
              "status": "passed",
              "passed_cases": 4,
              "abstained_cases": 0,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.5548,
                0.5546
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
                0.556,
                0.6057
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
                0.5555,
                0.6558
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
                0.6063,
                0.6045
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
                0.6556,
                0.606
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
                1.4158,
                1.1175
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
                0.8077,
                0.7555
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
                0.6556,
                0.7571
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
                0.6552,
                0.7566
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
                0.705,
                0.6607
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
                0.7567,
                0.7554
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
                0.6066,
                0.7079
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
                0.6053,
                0.6066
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
                0.6055,
                0.605
              ]
            }
          ],
          "pass_percent": 100.0,
          "passed_tasks": 32,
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
              "pass_percent": 100.0,
              "passed_tasks": 4,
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
              "pass_percent": 100.0,
              "passed_tasks": 8,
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
              "pass_percent": 100.0,
              "passed_tasks": 16,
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.9076,
                0.6552
              ]
            },
            {
              "id": "BigCodeBench/2",
              "upstream_id": "BigCodeBench/2",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.6553,
                0.8375
              ]
            },
            {
              "id": "BigCodeBench/4",
              "upstream_id": "BigCodeBench/4",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.7576,
                0.7655
              ]
            },
            {
              "id": "BigCodeBench/7",
              "upstream_id": "BigCodeBench/7",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2103,
                1.0605
              ]
            },
            {
              "id": "BigCodeBench/8",
              "upstream_id": "BigCodeBench/8",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.1607,
                1.1599
              ]
            },
            {
              "id": "BigCodeBench/19",
              "upstream_id": "BigCodeBench/19",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.3659,
                1.4689
              ]
            },
            {
              "id": "BigCodeBench/22",
              "upstream_id": "BigCodeBench/22",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                2.5759,
                1.4134
              ]
            },
            {
              "id": "BigCodeBench/24",
              "upstream_id": "BigCodeBench/24",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.8655,
                1.2101
              ]
            },
            {
              "id": "BigCodeBench/25",
              "upstream_id": "BigCodeBench/25",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0126,
                1.2093
              ]
            },
            {
              "id": "BigCodeBench/27",
              "upstream_id": "BigCodeBench/27",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2089,
                1.0103
              ]
            },
            {
              "id": "BigCodeBench/30",
              "upstream_id": "BigCodeBench/30",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.008,
                0.8578
              ]
            },
            {
              "id": "BigCodeBench/97",
              "upstream_id": "BigCodeBench/97",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8556,
                0.7211
              ]
            },
            {
              "id": "BigCodeBench/98",
              "upstream_id": "BigCodeBench/98",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8067,
                0.8069
              ]
            },
            {
              "id": "BigCodeBench/118",
              "upstream_id": "BigCodeBench/118",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0586,
                1.0107
              ]
            },
            {
              "id": "BigCodeBench/172",
              "upstream_id": "BigCodeBench/172",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2642,
                0.8063
              ]
            },
            {
              "id": "BigCodeBench/178",
              "upstream_id": "BigCodeBench/178",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8566,
                1.0606
              ]
            },
            {
              "id": "BigCodeBench/206",
              "upstream_id": "BigCodeBench/206",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.2086,
                0.8076
              ]
            },
            {
              "id": "BigCodeBench/229",
              "upstream_id": "BigCodeBench/229",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0087,
                1.0082
              ]
            },
            {
              "id": "BigCodeBench/254",
              "upstream_id": "BigCodeBench/254",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0582,
                1.2138
              ]
            },
            {
              "id": "BigCodeBench/260",
              "upstream_id": "BigCodeBench/260",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0586,
                0.7576
              ]
            },
            {
              "id": "BigCodeBench/263",
              "upstream_id": "BigCodeBench/263",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0081,
                1.2086
              ]
            },
            {
              "id": "BigCodeBench/265",
              "upstream_id": "BigCodeBench/265",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0109,
                0.8061
              ]
            },
            {
              "id": "BigCodeBench/266",
              "upstream_id": "BigCodeBench/266",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0581,
                1.0183
              ]
            },
            {
              "id": "BigCodeBench/268",
              "upstream_id": "BigCodeBench/268",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0595,
                0.856
              ]
            },
            {
              "id": "BigCodeBench/271",
              "upstream_id": "BigCodeBench/271",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.9569,
                0.8566
              ]
            },
            {
              "id": "BigCodeBench/277",
              "upstream_id": "BigCodeBench/277",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.7057,
                1.0099
              ]
            },
            {
              "id": "BigCodeBench/279",
              "upstream_id": "BigCodeBench/279",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.7569,
                0.8576
              ]
            },
            {
              "id": "BigCodeBench/281",
              "upstream_id": "BigCodeBench/281",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.1649,
                1.4609
              ]
            },
            {
              "id": "BigCodeBench/283",
              "upstream_id": "BigCodeBench/283",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8567,
                0.8591
              ]
            },
            {
              "id": "BigCodeBench/288",
              "upstream_id": "BigCodeBench/288",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8064,
                0.6554
              ]
            },
            {
              "id": "BigCodeBench/297",
              "upstream_id": "BigCodeBench/297",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8579,
                1.3108
              ]
            },
            {
              "id": "BigCodeBench/305",
              "upstream_id": "BigCodeBench/305",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.9576,
                0.8076
              ]
            },
            {
              "id": "BigCodeBench/310",
              "upstream_id": "BigCodeBench/310",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8062,
                0.857
              ]
            },
            {
              "id": "BigCodeBench/325",
              "upstream_id": "BigCodeBench/325",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.4611,
                0.7157
              ]
            },
            {
              "id": "BigCodeBench/327",
              "upstream_id": "BigCodeBench/327",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0596,
                0.8579
              ]
            },
            {
              "id": "BigCodeBench/329",
              "upstream_id": "BigCodeBench/329",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0066,
                1.0084
              ]
            },
            {
              "id": "BigCodeBench/330",
              "upstream_id": "BigCodeBench/330",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8571,
                1.009
              ]
            },
            {
              "id": "BigCodeBench/333",
              "upstream_id": "BigCodeBench/333",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0579,
                0.706
              ]
            },
            {
              "id": "BigCodeBench/368",
              "upstream_id": "BigCodeBench/368",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.008,
                0.7562
              ]
            },
            {
              "id": "BigCodeBench/433",
              "upstream_id": "BigCodeBench/433",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0598,
                1.0599
              ]
            },
            {
              "id": "BigCodeBench/505",
              "upstream_id": "BigCodeBench/505",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.7065,
                1.0083
              ]
            },
            {
              "id": "BigCodeBench/592",
              "upstream_id": "BigCodeBench/592",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                2.726,
                1.4609
              ]
            },
            {
              "id": "BigCodeBench/720",
              "upstream_id": "BigCodeBench/720",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.4166,
                1.1589
              ]
            },
            {
              "id": "BigCodeBench/765",
              "upstream_id": "BigCodeBench/765",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0608,
                1.2117
              ]
            },
            {
              "id": "BigCodeBench/854",
              "upstream_id": "BigCodeBench/854",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0605,
                0.8563
              ]
            },
            {
              "id": "BigCodeBench/906",
              "upstream_id": "BigCodeBench/906",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                1.0106,
                0.9577
              ]
            },
            {
              "id": "BigCodeBench/928",
              "upstream_id": "BigCodeBench/928",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8565,
                1.0589
              ]
            },
            {
              "id": "BigCodeBench/963",
              "upstream_id": "BigCodeBench/963",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8079,
                1.0594
              ]
            },
            {
              "id": "BigCodeBench/971",
              "upstream_id": "BigCodeBench/971",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8565,
                0.7559
              ]
            },
            {
              "id": "BigCodeBench/988",
              "upstream_id": "BigCodeBench/988",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_hard",
              "domain": "software_engineering",
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 0,
                "passed": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              },
              "execution_seconds": [
                0.8063,
                1.0098
              ]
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
            }
          ],
          "score_unit": "percent",
          "pass_percent": 0.0,
          "whole_problem_pass_percent": 0.0,
          "whole_problems": {
            "5": false,
            "9": false,
            "18": false,
            "20": false,
            "24": false,
            "45": false,
            "74": false
          },
          "by_difficulty": {
            "L1": {
              "pass_percent": 0.0,
              "total_tasks": 3
            },
            "L2": {
              "pass_percent": 0.0,
              "total_tasks": 4
            },
            "L3": {
              "pass_percent": 0.0,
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 253,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 15215,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 2963,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 54,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 75,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 53,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 0,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 27,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 44,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 6630,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 84150,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 74420,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 7783,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 17013668,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 7020941,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 370,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 369,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": true,
              "objective": null,
              "reference_objective": 396,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 1673,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 3544,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 2408,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 9568,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 10063,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "reference_optimal": false,
              "objective": null,
              "reference_objective": 4126,
              "native_check_result": {
                "feasible": false,
                "error": "FileNotFoundError: [Errno 2] No such file or directory: '/usr/bin/python3'"
              }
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
                0.8572,
                0.8066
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
              "passed_cases": 19,
              "total_cases": 20,
              "pass_percent": 0.0,
              "execution_seconds": [
                1.2611,
                0.8576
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
                1.0585,
                0.8561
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
                1.3709,
                0.9076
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
                0.9606,
                0.7561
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
                2.5697,
                1.367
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                2.4903,
                1.4629
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                1.0081,
                0.8583
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8567,
                0.8571
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                1.0589,
                0.8055
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.6552,
                0.8074
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.91,
                0.8566
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.9062,
                0.857
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                1.0062,
                0.857
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                1.0578,
                0.8573
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8577,
                0.858
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.6552,
                0.8069
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8065,
                1.009
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8596,
                0.8567
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.655,
                0.6561
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.6549,
                0.6539
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.6554,
                0.8573
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.6551,
                0.6563
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.757,
                0.857
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8554,
                0.6561
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.6548,
                0.858
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8583,
                0.6561
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8575,
                0.8571
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8548,
                0.7563
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.6549,
                0.8055
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.7052,
                0.8071
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.657,
                1.2922
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8073,
                0.8063
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                3.0051,
                1.2109
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.8062,
                0.806
              ]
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
              "status": "passed",
              "reproducible": true,
              "passed_cases": 4,
              "total_cases": 4,
              "pass_percent": 100.0,
              "execution_seconds": [
                0.5556,
                0.5538
              ]
            }
          ],
          "pass_percent": 56.666666666666664,
          "passed_tasks": 34,
          "total_tasks": 60,
          "score_unit": "percent",
          "by_domain": {
            "medicine": {
              "pass_percent": 3.7037037037037037,
              "passed_tasks": 1,
              "total_tasks": 27
            },
            "finance": {
              "pass_percent": 100.0,
              "passed_tasks": 33,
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
              "pass_percent": 47.05882352941177,
              "passed_tasks": 8,
              "total_tasks": 17
            },
            "3": {
              "pass_percent": 45.45454545454545,
              "passed_tasks": 10,
              "total_tasks": 22
            },
            "4": {
              "pass_percent": 72.72727272727273,
              "passed_tasks": 8,
              "total_tasks": 11
            },
            "5": {
              "pass_percent": 100.0,
              "passed_tasks": 4,
              "total_tasks": 4
            }
          },
          "scope": "selected_public_original_cases_and_seeded_financial_tasks; reusable_code_protocol; not official leaderboard or clinical/investment validation",
          "difficulty_calibrated": false
        }
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261023T121426Z_9b30433e\\project_versions\\06391160ecb64983a955812537b425e6",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 40 / 年 11

```json
{
  "_technology_attempt": "capital_planning",
  "year": 11
}
```

## 提交 41 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "capital_planning"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 42 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 74.26773468474263,
      "p50": 94.26773468474263,
      "p90": 114.26773468474263
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 47.66102044105199,
      "p50": 92.38237999104778,
      "p90": 137.10373954104358
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 14.922713066899448,
      "p50": 92.38237999104778,
      "p90": 169.84204691519614
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 92.38237999104778,
      "p90": 201.926891492081
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 43 / 年 12

```json
{
  "year": 12,
  "_project_event": {
    "kind": "advice",
    "year": 12,
    "advice_id": "1a3febe4341d41248163cb2c7c24272e",
    "revision": "06391160ecb64983a955812537b425e6",
    "actions": [
      {
        "type": "maintain"
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 44 / 年 12

```json
{
  "year": 12,
  "_project_event": {
    "kind": "use",
    "advice_id": "1a3febe4341d41248163cb2c7c24272e"
  }
}
```

## 提交 45 / 年 12

```json
{
  "_technology_attempt": "financial_valuation",
  "year": 12
}
```

## 提交 46 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "financial_valuation"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 47 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 70.2863441391462,
      "p50": 90.2863441391462,
      "p90": 110.2863441391462
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 43.75925770636748,
      "p50": 88.48061725636327,
      "p90": 133.20197680635908
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 11.020950332214937,
      "p50": 88.48061725636327,
      "p90": 165.9402841805116
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 88.48061725636327,
      "p90": 198.0251287573965
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 48 / 年 13

```json
{
  "_technology_attempt": "water_planning",
  "year": 13
}
```

## 提交 49 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "water_planning"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 50 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 73.18523971031584,
      "p50": 93.18523971031584,
      "p90": 113.18523971031584
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 46.60017536611373,
      "p50": 91.32153491610953,
      "p90": 136.04289446610534
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 13.86186799196119,
      "p50": 91.32153491610953,
      "p90": 168.78120184025786
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 91.32153491610953,
      "p90": 200.86604641714274
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 51 / 年 14

```json
{
  "_technology_attempt": "transport_planning",
  "year": 14
}
```

## 提交 52 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "transport_planning"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 53 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 73.1980434543438,
      "p50": 93.1980434543438,
      "p90": 113.1980434543438
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 46.612723035261126,
      "p50": 91.33408258525692,
      "p90": 136.05544213525272
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 13.874415661108586,
      "p50": 91.33408258525692,
      "p90": 168.79374950940525
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 91.33408258525692,
      "p90": 200.87859408629015
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 54 / 年 15

```json
{
  "_technology_attempt": "secure_energy_dispatch",
  "year": 15
}
```

## 提交 55 / 年 15

```json
{
  "year": 15,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "secure_energy_dispatch"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 56 / 年 15

```json
{
  "year": 15,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 71.54803500353083,
      "p50": 91.54803500353083,
      "p90": 111.54803500353083
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 44.99571475346441,
      "p50": 89.71707430346021,
      "p90": 134.438433853456
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 12.257407379311871,
      "p50": 89.71707430346021,
      "p90": 167.17674122760855
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 89.71707430346021,
      "p90": 199.26158580449345
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 57 / 年 16

```json
{
  "_technology_attempt": "fixed_income",
  "year": 16
}
```

## 提交 58 / 年 16

```json
{
  "year": 16,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "fixed_income"
    }
  ],
  "advance": false,
  "forecasts": [],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 59 / 年 16

```json
{
  "year": 16,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 71.6252269734012,
      "p50": 91.6252269734012,
      "p90": 111.6252269734012
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 45.07136288393738,
      "p50": 89.79272243393318,
      "p90": 134.51408198392897
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 12.333055509784842,
      "p50": 89.79272243393318,
      "p90": 167.25238935808153
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 89.79272243393318,
      "p90": 199.3372339349664
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 60 / 年 17

```json
{
  "year": 17,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 70.14225503589844,
      "p50": 90.14225503589844,
      "p90": 110.14225503589844
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 43.618050385184674,
      "p50": 88.33940993518047,
      "p90": 133.06076948517625
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 10.879743011032133,
      "p50": 88.33940993518047,
      "p90": 165.7990768593288
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 88.33940993518047,
      "p90": 197.8839214362137
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 61 / 年 18

```json
{
  "year": 18,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 69.38953480848993,
      "p50": 89.38953480848993,
      "p90": 109.38953480848993
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 42.88038456232434,
      "p50": 87.60174411232013,
      "p90": 132.32310366231593
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 10.142077188171797,
      "p50": 87.60174411232013,
      "p90": 165.06141103646848
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 87.60174411232013,
      "p90": 197.14625561335336
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 62 / 年 19

```json
{
  "year": 19,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 85
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 73.97781948554827,
      "p50": 93.97781948554827,
      "p90": 113.97781948554827
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 47.3769035458415,
      "p50": 92.0982630958373,
      "p90": 136.81962264583308
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 14.63859617168896,
      "p50": 92.0982630958373,
      "p90": 169.55793001998563
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 92.0982630958373,
      "p90": 201.64277459687054
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 63 / 年 20

```json
{
  "year": 20,
  "actions": [
    {
      "type": "build_landmark",
      "landmark_id": "LM1",
      "facility_id": "HSR_Central",
      "design": "compact",
      "coordinates": [
        22,
        20
      ],
      "road_node_id": "RN4_3"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "Build one compact high-speed terminal at a connected central-east road junction, preserving cash reserves. Shared regional demand and recurring operating costs are acknowledged; no duplicate facilities."
}
```

## 提交 64 / 年 20

```json
{
  "year": 20,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 69.46147196507684,
      "p50": 89.46147196507684,
      "p90": 109.46147196507684
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 42.95088297577951,
      "p50": 87.6722425257753,
      "p90": 132.3936020757711
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 10.212575601626966,
      "p50": 87.6722425257753,
      "p90": 165.13190944992363
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 87.6722425257753,
      "p90": 197.21675402680853
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 65 / 年 21

```json
{
  "year": 21,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 69.5442294561612,
      "p50": 89.5442294561612,
      "p90": 109.5442294561612
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 43.031985317042185,
      "p50": 87.75334486703798,
      "p90": 132.47470441703376
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 10.293677942889644,
      "p50": 87.75334486703798,
      "p90": 165.21301179118632
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 87.75334486703798,
      "p90": 197.29785636807122
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 66 / 年 22

```json
{
  "year": 22,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 75.15042429002747,
      "p50": 95.15042429002747,
      "p90": 115.15042429002747
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 48.52605625423112,
      "p50": 93.24741580422692,
      "p90": 137.96877535422271
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 15.787748880078581,
      "p50": 93.24741580422692,
      "p90": 170.70708272837527
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 93.24741580422692,
      "p90": 202.79192730526015
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 67 / 年 23

```json
{
  "year": 23,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 66.7093207748268,
      "p50": 86.7093207748268,
      "p90": 106.7093207748268
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 40.25377480933446,
      "p50": 84.97513435933026,
      "p90": 129.69649390932605
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 7.515467435181918,
      "p50": 84.97513435933026,
      "p90": 162.43480128347858
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 84.97513435933026,
      "p90": 194.51964586036348
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 68 / 年 24

```json
{
  "year": 24,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 71.7585140707287,
      "p50": 91.7585140707287,
      "p90": 111.7585140707287
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 45.20198423931832,
      "p50": 89.92334378931412,
      "p90": 134.6447033393099
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 12.46367686516578,
      "p50": 89.92334378931412,
      "p90": 167.38301071346245
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 89.92334378931412,
      "p90": 199.46785529034736
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 69 / 年 25

```json
{
  "year": 25,
  "actions": [
    {
      "type": "build_landmark",
      "landmark_id": "LM3",
      "facility_id": "Airport_SE",
      "design": "compact",
      "coordinates": [
        30,
        2
      ],
      "road_node_id": "RN5_0"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "The single HSR terminal has generated positive observed fiscal cash flow. Add one compact airport at the low-density southeast edge, with existing road access, land cost, noise compensation and recurring operation fully charged."
}
```

## 提交 70 / 年 25

```json
{
  "year": 25,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 69.72783312838456,
      "p50": 89.72783312838456,
      "p90": 109.72783312838456
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 43.21191691582108,
      "p50": 87.93327646581687,
      "p90": 132.65463601581268
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 10.473609541668537,
      "p50": 87.93327646581687,
      "p90": 165.3929433899652
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 87.93327646581687,
      "p90": 197.4777879668501
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 71 / 年 26

```json
{
  "year": 26,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 64.2520123986048,
      "p50": 84.2520123986048,
      "p90": 104.2520123986048
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 37.84561260063691,
      "p50": 82.56697215063271,
      "p90": 127.2883317006285
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 5.107305226484371,
      "p50": 82.56697215063271,
      "p90": 160.02663907478103
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 82.56697215063271,
      "p90": 192.11148365166594
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 72 / 年 27

```json
{
  "year": 27,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 68.9318364719902,
      "p50": 88.9318364719902,
      "p90": 108.9318364719902
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 42.43184019255459,
      "p50": 87.15319974255038,
      "p90": 131.87455929254617
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 9.693532818402048,
      "p50": 87.15319974255038,
      "p90": 164.61286666669872
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 87.15319974255038,
      "p90": 196.69771124358363
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 73 / 年 28

```json
{
  "year": 28,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 64.28066558369245,
      "p50": 84.28066558369245,
      "p90": 104.28066558369245
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 37.87369272202281,
      "p50": 82.5950522720186,
      "p90": 127.3164118220144
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 5.135385347870269,
      "p50": 82.5950522720186,
      "p90": 160.05471919616696
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 82.5950522720186,
      "p90": 192.13956377305183
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 74 / 年 29

```json
{
  "year": 29,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 64.86487949223056,
      "p50": 84.86487949223056,
      "p90": 104.86487949223056
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 38.44622235239015,
      "p50": 83.16758190238595,
      "p90": 127.88894145238174
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 5.707914978237611,
      "p50": 83.16758190238595,
      "p90": 160.6272488265343
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.16758190238595,
      "p90": 192.71209340341917
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 75 / 年 30

```json
{
  "year": 30,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 62.32929145297686,
      "p50": 82.32929145297686,
      "p90": 102.32929145297686
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 35.96134607392153,
      "p50": 80.68270562391733,
      "p90": 125.40406517391312
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 3.223038699768992,
      "p50": 80.68270562391733,
      "p90": 158.14237254806568
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 80.68270562391733,
      "p90": 190.22721712495056
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 76 / 年 31

```json
{
  "year": 31,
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
                7,
                3
              ]
            },
            "properties": {
              "station_id": "NSW0",
              "name": "NSW0",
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
                5
              ]
            },
            "properties": {
              "station_id": "NSW1",
              "name": "NSW1",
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
              "station_id": "NSW2",
              "name": "NSW2",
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
                9
              ]
            },
            "properties": {
              "station_id": "NSW3",
              "name": "NSW3",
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
                11
              ]
            },
            "properties": {
              "station_id": "NSW4",
              "name": "NSW4",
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
                13
              ]
            },
            "properties": {
              "station_id": "NSW5",
              "name": "NSW5",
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
                15
              ]
            },
            "properties": {
              "station_id": "NSW6",
              "name": "NSW6",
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
                17
              ]
            },
            "properties": {
              "station_id": "NSW7",
              "name": "NSW7",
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
                19
              ]
            },
            "properties": {
              "station_id": "NSW8",
              "name": "NSW8",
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
              "station_id": "NSW9",
              "name": "NSW9",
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
                23
              ]
            },
            "properties": {
              "station_id": "NSW10",
              "name": "NSW10",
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
              "line_id": "NSW",
              "stops": [
                "NSW0",
                "NSW1",
                "NSW2",
                "NSW3",
                "NSW4",
                "NSW5",
                "NSW6",
                "NSW7",
                "NSW8",
                "NSW9",
                "NSW10"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 27,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "NSW",
          "from_station": "NSW6",
          "to_line": "EW",
          "to_station": "EW2",
          "walk_m": 30,
          "capacity_pph": 20000
        }
      ]
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 63.0328464280405,
      "p50": 83.0328464280405,
      "p90": 103.0328464280405
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 36.65082994948389,
      "p50": 81.37218949947969,
      "p90": 126.09354904947548
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 3.9125225753313515,
      "p50": 81.37218949947969,
      "p90": 158.83185642362804
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 81.37218949947969,
      "p90": 190.91670100051292
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 77 / 年 32

```json
{
  "year": 32,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 66.10357513796554,
      "p50": 86.10357513796554,
      "p90": 106.10357513796554
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 39.66014408521043,
      "p50": 84.38150363520623,
      "p90": 129.102863185202
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 6.921836711057892,
      "p50": 84.38150363520623,
      "p90": 161.84117055935457
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 84.38150363520623,
      "p90": 193.92601513623947
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 78 / 年 33

```json
{
  "year": 33,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 67.64296549789285,
      "p50": 87.64296549789285,
      "p90": 107.64296549789285
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 41.16874663793919,
      "p50": 85.89010618793499,
      "p90": 130.61146573793079
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 8.430439263786653,
      "p50": 85.89010618793499,
      "p90": 163.3497731120833
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 85.89010618793499,
      "p90": 195.43461768896822
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 79 / 年 34

```json
{
  "year": 34,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 63.27427549800409,
      "p50": 83.27427549800409,
      "p90": 103.27427549800409
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 36.88743043804821,
      "p50": 81.60878998804401,
      "p90": 126.3301495380398
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 4.149123063895672,
      "p50": 81.60878998804401,
      "p90": 159.06845691219235
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 81.60878998804401,
      "p90": 191.15330148907725
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 80 / 年 35

```json
{
  "year": 35,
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
                27,
                5
              ]
            },
            "properties": {
              "station_id": "NSE0",
              "name": "东南商务科技线0",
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
              "station_id": "NSE1",
              "name": "东南商务科技线1",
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
                9
              ]
            },
            "properties": {
              "station_id": "NSE2",
              "name": "东南商务科技线2",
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
              "station_id": "NSE3",
              "name": "东南商务科技线3",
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
              "station_id": "NSE4",
              "name": "东南商务科技线4",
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
              "station_id": "NSE5",
              "name": "东南商务科技线5",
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
                17
              ]
            },
            "properties": {
              "station_id": "NSE6",
              "name": "东南商务科技线6",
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
                19
              ]
            },
            "properties": {
              "station_id": "NSE7",
              "name": "东南商务科技线7",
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
              "station_id": "NSE8",
              "name": "东南商务科技线8",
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
                23
              ]
            },
            "properties": {
              "station_id": "NSE9",
              "name": "东南商务科技线9",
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
                  27,
                  5
                ],
                [
                  25,
                  7
                ],
                [
                  23,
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
                  23,
                  17
                ],
                [
                  25,
                  19
                ],
                [
                  25,
                  21
                ],
                [
                  25,
                  23
                ]
              ]
            },
            "properties": {
              "line_id": "NSE",
              "stops": [
                "NSE0",
                "NSE1",
                "NSE2",
                "NSE3",
                "NSE4",
                "NSE5",
                "NSE6",
                "NSE7",
                "NSE8",
                "NSE9"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 8,
              "headway_s": 180,
              "fleet": 29,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "NSE",
          "from_station": "NSE5",
          "to_line": "EW",
          "to_station": "EW9",
          "walk_m": 30,
          "capacity_pph": 20000
        }
      ]
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "Observed rail share remains only 2.16%. Add a direct southeast-residential/CBD/research corridor with explicit EW interchange, aiming to reduce feeder and transfer penalties rather than add capacity to the lightly loaded EW line."
}
```

## 提交 81 / 年 35

```json
{
  "year": 35,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 65.9408810823102,
      "p50": 85.9408810823102,
      "p90": 105.9408810823102
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 39.50070391066819,
      "p50": 84.22206346066399,
      "p90": 128.94342301065979
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 6.762396536515652,
      "p50": 84.22206346066399,
      "p90": 161.68173038481234
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 84.22206346066399,
      "p90": 193.76657496169722
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 82 / 年 36

```json
{
  "year": 36,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 67.54598315209677,
      "p50": 87.54598315209677,
      "p90": 107.54598315209677
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 41.07370393905903,
      "p50": 85.79506348905483,
      "p90": 130.5164230390506
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 8.335396564906489,
      "p50": 85.79506348905483,
      "p90": 163.25473041320316
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 85.79506348905483,
      "p90": 195.33957499008807
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 83 / 年 37

```json
{
  "year": 37,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 64.55049228002397,
      "p50": 84.55049228002397,
      "p90": 104.55049228002397
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 38.1381228844277,
      "p50": 82.8594824344235,
      "p90": 127.5808419844193
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 5.399815510275161,
      "p50": 82.8594824344235,
      "p90": 160.31914935857185
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 82.8594824344235,
      "p90": 192.40399393545673
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 84 / 年 38

```json
{
  "year": 38,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 64.27191191378546,
      "p50": 84.27191191378546,
      "p90": 104.27191191378546
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 37.865114125513955,
      "p50": 82.58647367550975,
      "p90": 127.30783322550555
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 5.126806751361414,
      "p50": 82.58647367550975,
      "p90": 160.0461405996581
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 82.58647367550975,
      "p90": 192.130985176543
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 85 / 年 39

```json
{
  "year": 39,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 68.59910857199961,
      "p50": 88.59910857199961,
      "p90": 108.59910857199961
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 42.105766850563825,
      "p50": 86.82712640055962,
      "p90": 131.5484859505554
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 9.367459476411284,
      "p50": 86.82712640055962,
      "p90": 164.28679332470796
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 86.82712640055962,
      "p90": 196.37163790159286
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 86 / 年 40

```json
{
  "year": 40,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 64.69016613828117,
      "p50": 84.69016613828117,
      "p90": 104.69016613828117
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 38.27500326551974,
      "p50": 82.99636281551554,
      "p90": 127.71772236551134
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 5.536695891367202,
      "p50": 82.99636281551554,
      "p90": 160.45602973966388
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 82.99636281551554,
      "p90": 192.54087431654875
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 87 / 年 41

```json
{
  "year": 41,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 64.71353268732364,
      "p50": 84.71353268732364,
      "p90": 104.71353268732364
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 38.29790248358137,
      "p50": 83.01926203357716,
      "p90": 127.74062158357296
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 5.559595109428827,
      "p50": 83.01926203357716,
      "p90": 160.4789289577255
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.01926203357716,
      "p90": 192.5637735346104
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 88 / 年 42

```json
{
  "year": 42,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 68.72900147079281,
      "p50": 88.72900147079281,
      "p90": 108.72900147079281
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 42.233061891381155,
      "p50": 86.95442144137695,
      "p90": 131.67578099137273
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 9.494754517228614,
      "p50": 86.95442144137695,
      "p90": 164.4140883655253
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 86.95442144137695,
      "p90": 196.4989329424102
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 89 / 年 43

```json
{
  "year": 43,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 150000,
      "jobs": 60000
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z6",
      "housing": 75000,
      "jobs": 75000
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z12",
      "housing": 75000,
      "jobs": 20000
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "Current disclosed occupancy shows Z4/Z12 housing and Z6 jobs near capacity. Expand these constrained growth areas, with paid construction and delayed opening, rather than assuming unused housing in shrinking districts can substitute."
}
```

## 提交 90 / 年 43

```json
{
  "year": 43,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 69.03507055988287,
      "p50": 89.03507055988287,
      "p90": 109.03507055988287
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 42.53300959868942,
      "p50": 87.25436914868521,
      "p90": 131.975728698681
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 9.794702224536877,
      "p50": 87.25436914868521,
      "p90": 164.71403607283355
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 87.25436914868521,
      "p90": 196.79888064971846
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 91 / 年 44

```json
{
  "year": 44,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 65.34039549362532,
      "p50": 85.34039549362532,
      "p90": 105.34039549362532
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 38.91222803375702,
      "p50": 83.63358758375281,
      "p90": 128.35494713374862
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 6.173920659604477,
      "p50": 83.63358758375281,
      "p90": 161.09325450790115
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.63358758375281,
      "p90": 193.17809908478603
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 92 / 年 45

```json
{
  "year": 45,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 65.09441531888197,
      "p50": 85.09441531888197,
      "p90": 105.09441531888197
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 38.671167462508535,
      "p50": 83.39252701250433,
      "p90": 128.1138865625001
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 5.932860088355994,
      "p50": 83.39252701250433,
      "p90": 160.85219393665267
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.39252701250433,
      "p90": 192.93703851353757
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 93 / 年 46

```json
{
  "year": 46,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 67.21229648499133,
      "p50": 87.21229648499133,
      "p90": 107.21229648499133
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 40.7466910052957,
      "p50": 85.4680505552915,
      "p90": 130.1894101052873
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 8.008383631143161,
      "p50": 85.4680505552915,
      "p90": 162.92771747943982
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 85.4680505552915,
      "p90": 195.01256205632473
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 94 / 年 47

```json
{
  "year": 47,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 65.21535115934164,
      "p50": 85.21535115934164,
      "p90": 105.21535115934164
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 38.78968458615901,
      "p50": 83.51104413615481,
      "p90": 128.2324036861506
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 6.0513772120064715,
      "p50": 83.51104413615481,
      "p90": 160.97071106030313
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.51104413615481,
      "p90": 193.05555563718804
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 95 / 年 48

```json
{
  "year": 48,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 67.8781884648154,
      "p50": 87.8781884648154,
      "p90": 107.8781884648154
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 41.39926514552329,
      "p50": 86.12062469551908,
      "p90": 130.84198424551488
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 8.660957771370747,
      "p50": 86.12062469551908,
      "p90": 163.58029161966743
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 86.12062469551908,
      "p90": 195.6651361965523
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 96 / 年 49

```json
{
  "year": 49,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 63.215408749556616,
      "p50": 83.21540874955662,
      "p90": 103.21540874955662
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 36.829741024569685,
      "p50": 81.55110057456548,
      "p90": 126.27246012456128
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 4.0914336504171445,
      "p50": 81.55110057456548,
      "p90": 159.01076749871382
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 81.55110057456548,
      "p90": 191.0956120755987
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 97 / 年 50

```json
{
  "year": 50,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 64.99676323330021,
      "p50": 84.99676323330021,
      "p90": 104.99676323330021
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 38.57546841863841,
      "p50": 83.2968279686342,
      "p90": 128.01818751863
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 5.8371610444858675,
      "p50": 83.2968279686342,
      "p90": 160.75649489278254
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.2968279686342,
      "p90": 192.84133946966745
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 98 / 年 51

```json
{
  "year": 51,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 65.95467412167332,
      "p50": 85.95467412167332,
      "p90": 105.95467412167332
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 39.51422108924406,
      "p50": 84.23558063923986,
      "p90": 128.95694018923564
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 6.775913715091519,
      "p50": 84.23558063923986,
      "p90": 161.6952475633882
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 84.23558063923986,
      "p90": 193.7800921402731
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 99 / 年 52

```json
{
  "year": 52,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 69.35637800527059,
      "p50": 89.35637800527059,
      "p90": 109.35637800527059
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 42.84789089516937,
      "p50": 87.56925044516517,
      "p90": 132.29060999516096
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 10.10958352101683,
      "p50": 87.56925044516517,
      "p90": 165.0289173693135
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 87.56925044516517,
      "p90": 197.1137619461984
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 100 / 年 53

```json
{
  "year": 53,
  "actions": [
    {
      "type": "deploy_technology",
      "tech_id": "water_planning"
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
                5
              ]
            },
            "properties": {
              "station_id": "NWU0",
              "name": "西岸地下连接0",
              "depth_m": 25,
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
              "station_id": "NWU1",
              "name": "西岸地下连接1",
              "depth_m": 25,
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
                9
              ]
            },
            "properties": {
              "station_id": "NWU2",
              "name": "西岸地下连接2",
              "depth_m": 25,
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
                11
              ]
            },
            "properties": {
              "station_id": "NWU3",
              "name": "西岸地下连接3",
              "depth_m": 25,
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
                13
              ]
            },
            "properties": {
              "station_id": "NWU4",
              "name": "西岸地下连接4",
              "depth_m": 25,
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
                15
              ]
            },
            "properties": {
              "station_id": "NWU5",
              "name": "西岸地下连接5",
              "depth_m": 25,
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
                17
              ]
            },
            "properties": {
              "station_id": "NWU6",
              "name": "西岸地下连接6",
              "depth_m": 25,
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
                19
              ]
            },
            "properties": {
              "station_id": "NWU7",
              "name": "西岸地下连接7",
              "depth_m": 25,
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
              "station_id": "NWU8",
              "name": "西岸地下连接8",
              "depth_m": 25,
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
                23
              ]
            },
            "properties": {
              "station_id": "NWU9",
              "name": "西岸地下连接9",
              "depth_m": 25,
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
                  7,
                  5
                ],
                [
                  9,
                  7
                ],
                [
                  11,
                  9
                ],
                [
                  11,
                  11
                ],
                [
                  11,
                  13
                ],
                [
                  11,
                  15
                ],
                [
                  11,
                  17
                ],
                [
                  11,
                  19
                ],
                [
                  9,
                  21
                ],
                [
                  11,
                  23
                ]
              ]
            },
            "properties": {
              "line_id": "NWU",
              "stops": [
                "NWU0",
                "NWU1",
                "NWU2",
                "NWU3",
                "NWU4",
                "NWU5",
                "NWU6",
                "NWU7",
                "NWU8",
                "NWU9"
              ],
              "structure": "underground",
              "depth_m": 25,
              "cars": 8,
              "headway_s": 180,
              "fleet": 28,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "NWU",
          "from_station": "NWU0",
          "to_line": "NSW",
          "to_station": "NSW1",
          "walk_m": 100,
          "capacity_pph": 20000
        },
        {
          "from_line": "NWU",
          "from_station": "NWU5",
          "to_line": "EW",
          "to_station": "EW4",
          "walk_m": 100,
          "capacity_pph": 20000
        }
      ]
    },
    {
      "type": "deploy_technology",
      "tech_id": "transport_planning"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "Observed water deficits at years46 and52 justify paid reuse deployment. Add protected-area-compliant 25m-deep western links and road capacity improvement, preserving an operating reserve and construction queues."
}
```

## 提交 101 / 年 53

```json
{
  "year": 53,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 64.23662232641077,
      "p50": 84.23662232641077,
      "p90": 104.23662232641077
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 37.830530329886756,
      "p50": 82.55188987988255,
      "p90": 127.27324942987835
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 5.092222955734215,
      "p50": 82.55188987988255,
      "p90": 160.01155680403087
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 82.55188987988255,
      "p90": 192.09640138091578
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 102 / 年 54

```json
{
  "year": 54,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 64.94269183945823,
      "p50": 84.94269183945823,
      "p90": 104.94269183945823
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 38.52247845267327,
      "p50": 83.24383800266907,
      "p90": 127.96519755266486
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 5.784171078520728,
      "p50": 83.24383800266907,
      "p90": 160.7035049268174
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.24383800266907,
      "p90": 192.7883495037023
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 103 / 年 55

```json
{
  "year": 55,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 63.65566655890743,
      "p50": 83.65566655890743,
      "p90": 103.65566655890743
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 37.26119367773349,
      "p50": 81.98255322772928,
      "p90": 126.70391277772508
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 4.522886303580947,
      "p50": 81.98255322772928,
      "p90": 159.44222015187762
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 81.98255322772928,
      "p90": 191.52706472876253
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 104 / 年 56

```json
{
  "year": 56,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 63.17496024575172,
      "p50": 83.17496024575172,
      "p90": 103.17496024575172
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 36.79010149084088,
      "p50": 81.51146104083668,
      "p90": 126.23282059083247
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 4.051794116688342,
      "p50": 81.51146104083668,
      "p90": 158.97112796498502
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 81.51146104083668,
      "p90": 191.0559725418699
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 105 / 年 57

```json
{
  "year": 57,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 66.5808283185248,
      "p50": 86.5808283185248,
      "p90": 106.5808283185248
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 40.12785220215851,
      "p50": 84.8492117521543,
      "p90": 129.57057130215009
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 7.389544828005967,
      "p50": 84.8492117521543,
      "p90": 162.30887867630264
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 84.8492117521543,
      "p90": 194.39372325318755
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 106 / 年 58

```json
{
  "year": 58,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 63.1306879123116,
      "p50": 83.1306879123116,
      "p90": 103.1306879123116
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 36.74671460406957,
      "p50": 81.46807415406536,
      "p90": 126.18943370406116
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 4.008407229917026,
      "p50": 81.46807415406536,
      "p90": 158.9277410782137
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 81.46807415406536,
      "p90": 191.01258565509858
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 107 / 年 59

```json
{
  "year": 59,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 66.98731270639043,
      "p50": 86.98731270639043,
      "p90": 106.98731270639043
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 40.52620690226682,
      "p50": 85.24756645226262,
      "p90": 129.9689260022584
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 7.787899528114281,
      "p50": 85.24756645226262,
      "p90": 162.70723337641095
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 85.24756645226262,
      "p90": 194.79207795329586
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 108 / 年 60

```json
{
  "year": 60,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 65.15329860427124,
      "p50": 85.15329860427124,
      "p90": 105.15329860427124
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 38.72887308219002,
      "p50": 83.45023263218582,
      "p90": 128.1715921821816
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 5.9905657080374795,
      "p50": 83.45023263218582,
      "p90": 160.90989955633415
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.45023263218582,
      "p90": 192.99474413321906
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 109 / 年 61

```json
{
  "year": 61,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 66.62902640769751,
      "p50": 86.62902640769751,
      "p90": 106.62902640769751
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 40.17508632954777,
      "p50": 84.89644587954356,
      "p90": 129.61780542953937
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 7.436778955395226,
      "p50": 84.89644587954356,
      "p90": 162.3561128036919
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 84.89644587954356,
      "p90": 194.44095738057678
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 110 / 年 62

```json
{
  "year": 62,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 67.16154636199016,
      "p50": 87.16154636199016,
      "p90": 107.16154636199016
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 40.69695588475456,
      "p50": 85.41831543475035,
      "p90": 130.13967498474614
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 7.958648510602018,
      "p50": 85.41831543475035,
      "p90": 162.8779823588987
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 85.41831543475035,
      "p90": 194.9628269357836
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 111 / 年 63

```json
{
  "year": 63,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 66.27563378137097,
      "p50": 86.27563378137097,
      "p90": 106.27563378137097
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 39.82876155574775,
      "p50": 84.55012110574354,
      "p90": 129.27148065573934
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 7.090454181595206,
      "p50": 84.55012110574354,
      "p90": 162.00978802989187
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 84.55012110574354,
      "p90": 194.09463260677677
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 112 / 年 64

```json
{
  "year": 64,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 63.771728628357096,
      "p50": 83.7717286283571,
      "p90": 103.7717286283571
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 37.37493450579416,
      "p50": 82.09629405578995,
      "p90": 126.81765360578575
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 4.636627131641617,
      "p50": 82.09629405578995,
      "p90": 159.55596097993828
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 82.09629405578995,
      "p90": 191.64080555682318
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 113 / 年 65

```json
{
  "year": 65,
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
                27,
                5
              ]
            },
            "properties": {
              "station_id": "AP0",
              "name": "机场支线0",
              "depth_m": 0,
              "platform_length_m": 80,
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
              "station_id": "AP1",
              "name": "机场支线1",
              "depth_m": 0,
              "platform_length_m": 80,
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
                  27,
                  5
                ],
                [
                  29,
                  3
                ]
              ]
            },
            "properties": {
              "line_id": "AP",
              "stops": [
                "AP0",
                "AP1"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 4,
              "headway_s": 180,
              "fleet": 6,
              "fare_cny": 0
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "AP",
          "from_station": "AP0",
          "to_line": "NSE",
          "to_station": "NSE0",
          "walk_m": 30,
          "capacity_pph": 15000
        }
      ]
    },
    {
      "type": "upgrade_service",
      "line_id": "EW",
      "cars": 8,
      "fleet": 34,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "NSW",
      "cars": 8,
      "fleet": 27,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "NSE",
      "cars": 8,
      "fleet": 29,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "NWU",
      "cars": 8,
      "fleet": 28,
      "headway_s": 180,
      "fare_cny": 0
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "With light rail loading and adequate fiscal reserves, test zero fares and a short airport branch connecting the existing southeastern terminus. Observe actual modal share and access effects; do not presume a causal benefit. No further residential growth while water reserves are low."
}
```

## 提交 114 / 年 65

```json
{
  "year": 65,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 66.07047266324432,
      "p50": 86.07047266324432,
      "p90": 106.07047266324432
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 39.62770365998364,
      "p50": 84.34906320997943,
      "p90": 129.07042275997523
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 6.889396285831097,
      "p50": 84.34906320997943,
      "p90": 161.80873013412776
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 84.34906320997943,
      "p90": 193.89357471101266
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 115 / 年 66

```json
{
  "year": 66,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 67.07614648007083,
      "p50": 87.07614648007083,
      "p90": 107.07614648007083
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 40.61326400047362,
      "p50": 85.33462355046942,
      "p90": 130.0559831004652
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 7.8749566263210795,
      "p50": 85.33462355046942,
      "p90": 162.79429047461775
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 85.33462355046942,
      "p90": 194.87913505150266
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 116 / 年 67

```json
{
  "year": 67,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 67.26391759171375,
      "p50": 87.26391759171375,
      "p90": 107.26391759171375
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 40.79727968988368,
      "p50": 85.51863923987948,
      "p90": 130.23999878987527
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 8.05897231573114,
      "p50": 85.51863923987948,
      "p90": 162.9783061640278
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 85.51863923987948,
      "p90": 195.0631507409127
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 117 / 年 68

```json
{
  "year": 68,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 64.30046428364805,
      "p50": 84.30046428364805,
      "p90": 104.30046428364805
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 37.89309544797929,
      "p50": 82.61445499797509,
      "p90": 127.33581454797088
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 5.154788073826751,
      "p50": 82.61445499797509,
      "p90": 160.07412192212342
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 82.61445499797509,
      "p90": 192.15896649900833
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 118 / 年 69

```json
{
  "year": 69,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 65.32386561431576,
      "p50": 85.32386561431576,
      "p90": 105.32386561431576
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 38.89602875203366,
      "p50": 83.61738830202945,
      "p90": 128.33874785202525
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 6.157721377881117,
      "p50": 83.61738830202945,
      "p90": 161.07705522617778
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 83.61738830202945,
      "p90": 193.16189980306268
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 119 / 年 70

```json
{
  "year": 70,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 67.24287890242309,
      "p50": 87.24287890242309,
      "p90": 107.24287890242309
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 40.77666177437882,
      "p50": 85.49802132437462,
      "p90": 130.21938087437042
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 8.038354400226282,
      "p50": 85.49802132437462,
      "p90": 162.95768824852297
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 0,
      "p50": 85.49802132437462,
      "p90": 195.04253282540785
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 547.7225575051662
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 120 / 年 71

```json
{
  "year": 71,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 69.5475743048613,
      "p50": 89.5475743048613,
      "p90": 109.5475743048613
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 43.035263268768276,
      "p50": 87.75662281876407,
      "p90": 132.47798236875985
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 10.296955894615735,
      "p50": 87.75662281876407,
      "p90": 165.2162897429124
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 121 / 年 72

```json
{
  "year": 72,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 64.52318668060401,
      "p50": 84.52318668060401,
      "p90": 104.52318668060401
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 38.11136339699614,
      "p50": 82.83272294699194,
      "p90": 127.55408249698773
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 5.373056022843599,
      "p50": 82.83272294699194,
      "p90": 160.29238987114027
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 122 / 年 73

```json
{
  "year": 73,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 69.13582040658568,
      "p50": 89.13582040658568,
      "p90": 109.13582040658568
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 42.631744448458164,
      "p50": 87.35310399845396,
      "p90": 132.07446354844976
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 9.893437074305623,
      "p50": 87.35310399845396,
      "p90": 164.81277092260228
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 123 / 年 74

```json
{
  "year": 74,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 66.30577035840128,
      "p50": 86.30577035840128,
      "p90": 106.30577035840128
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 39.858295401237456,
      "p50": 84.57965495123325,
      "p90": 129.30101450122905
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 7.119988027084915,
      "p50": 84.57965495123325,
      "p90": 162.03932187538157
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 124 / 年 75

```json
{
  "year": 75,
  "actions": [
    {
      "type": "build_landmark",
      "landmark_id": "LM6",
      "facility_id": "Bank_Central",
      "design": "compact",
      "coordinates": [
        22,
        14
      ],
      "road_node_id": "RN4_2"
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "Financial valuation was independently verified and unlocked. Build a single compact bank with normal capital/portfolio operating costs; evaluate actual service and fiscal effects, without treating scientific code acceptance as automatic cash gain. No residential expansion during water shortage."
}
```

## 提交 125 / 年 75

```json
{
  "year": 75,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 68.73852253812589,
      "p50": 88.73852253812589,
      "p90": 108.73852253812589
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 42.24239253736758,
      "p50": 86.96375208736337,
      "p90": 131.68511163735917
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 9.504085163215038,
      "p50": 86.96375208736337,
      "p90": 164.42341901151173
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 126 / 年 76

```json
{
  "year": 76,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 69.59067656251783,
      "p50": 89.59067656251783,
      "p90": 109.59067656251783
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 43.07750348127168,
      "p50": 87.79886303126747,
      "p90": 132.52022258126328
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 10.339196107119136,
      "p50": 87.79886303126747,
      "p90": 165.2585299554158
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 127 / 年 77

```json
{
  "year": 77,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 66.39836697986362,
      "p50": 86.39836697986362,
      "p90": 106.39836697986362
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 39.94904009027056,
      "p50": 84.67039964026635,
      "p90": 129.39175919026215
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 7.210732716118017,
      "p50": 84.67039964026635,
      "p90": 162.13006656441468
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 128 / 年 78

```json
{
  "year": 78,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 64.91577412519857,
      "p50": 84.91577412519857,
      "p90": 104.91577412519857
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 38.4960990926988,
      "p50": 83.2174586426946,
      "p90": 127.93881819269039
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 5.757791718546258,
      "p50": 83.2174586426946,
      "p90": 160.67712556684293
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 129 / 年 79

```json
{
  "year": 79,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 66.0130971443636,
      "p50": 86.0130971443636,
      "p90": 106.0130971443636
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 39.571475651480526,
      "p50": 84.29283520147632,
      "p90": 129.01419475147213
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 6.833168277327985,
      "p50": 84.29283520147632,
      "p90": 161.75250212562466
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 130 / 年 80

```json
{
  "year": 80,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 68.46164400586639,
      "p50": 88.46164400586639,
      "p90": 108.46164400586639
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 41.971051575753265,
      "p50": 86.69241112574906,
      "p90": 131.41377067574484
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 9.232744201600724,
      "p50": 86.69241112574906,
      "p90": 164.1520780498974
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 131 / 年 81

```json
{
  "year": 81,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 65.71546949814044,
      "p50": 85.71546949814044,
      "p90": 105.71546949814044
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 39.27980055818183,
      "p50": 84.00116010817763,
      "p90": 128.72251965817344
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 6.541493184029292,
      "p50": 84.00116010817763,
      "p90": 161.46082703232597
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 132 / 年 82

```json
{
  "year": 82,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 67.73954052131722,
      "p50": 87.73954052131722,
      "p90": 107.73954052131722
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 41.263390160895085,
      "p50": 85.98474971089088,
      "p90": 130.70610926088668
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 8.525082786742544,
      "p50": 85.98474971089088,
      "p90": 163.4444166350392
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 133 / 年 83

```json
{
  "year": 83,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 68.56480798181363,
      "p50": 88.56480798181363,
      "p90": 108.56480798181363
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 42.072152272181555,
      "p50": 86.79351182217735,
      "p90": 131.51487137217316
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 9.333844898029014,
      "p50": 86.79351182217735,
      "p90": 164.2531787463257
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 134 / 年 84

```json
{
  "year": 84,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 68.52789058968723,
      "p50": 88.52789058968723,
      "p90": 108.52789058968723
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 42.035973227897685,
      "p50": 86.75733277789348,
      "p90": 131.4786923278893
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 9.297665853745144,
      "p50": 86.75733277789348,
      "p90": 164.21699970204182
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 135 / 年 85

```json
{
  "year": 85,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 69.8905394867137,
      "p50": 89.8905394867137,
      "p90": 109.8905394867137
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 43.37136914698364,
      "p50": 88.09272869697944,
      "p90": 132.81408824697525
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 10.633061772831098,
      "p50": 88.09272869697944,
      "p90": 165.55239562112777
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 387.2983346207417
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 136 / 年 86

```json
{
  "year": 86,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 70.61253180737852,
      "p50": 90.61253180737852,
      "p90": 110.61253180737852
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 44.07892162123515,
      "p50": 88.80028117123095,
      "p90": 133.52164072122673
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 137 / 年 87

```json
{
  "year": 87,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 69.63327571354299,
      "p50": 89.63327571354299,
      "p90": 109.63327571354299
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 43.119250649276324,
      "p50": 87.84061019927212,
      "p90": 132.56196974926792
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 138 / 年 88

```json
{
  "year": 88,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 66.63197366164718,
      "p50": 86.63197366164718,
      "p90": 106.63197366164718
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 40.17797463841843,
      "p50": 84.89933418841423,
      "p90": 129.62069373841
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 139 / 年 89

```json
{
  "year": 89,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 68.43344359267022,
      "p50": 88.43344359267022,
      "p90": 108.43344359267022
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 41.94341517082101,
      "p50": 86.66477472081681,
      "p90": 131.3861342708126
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 140 / 年 90

```json
{
  "year": 90,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 66.51404594188577,
      "p50": 86.51404594188577,
      "p90": 106.51404594188577
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 40.06240547305225,
      "p50": 84.78376502304805,
      "p90": 129.50512457304384
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 141 / 年 91

```json
{
  "year": 91,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 68.4588459710739,
      "p50": 88.4588459710739,
      "p90": 108.4588459710739
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 41.96830950165662,
      "p50": 86.68966905165242,
      "p90": 131.4110286016482
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 142 / 年 92

```json
{
  "year": 92,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 70.61685404351333,
      "p50": 90.61685404351333,
      "p90": 110.61685404351333
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 44.08315741264727,
      "p50": 88.80451696264306,
      "p90": 133.52587651263886
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 143 / 年 93

```json
{
  "year": 93,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 67.97188064087564,
      "p50": 87.97188064087564,
      "p90": 107.97188064087564
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 41.49108347806232,
      "p50": 86.21244302805812,
      "p90": 130.93380257805393
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 144 / 年 94

```json
{
  "year": 94,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 66.15812628267223,
      "p50": 86.15812628267223,
      "p90": 106.15812628267223
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 39.71360420702298,
      "p50": 84.43496375701878,
      "p90": 129.1563233070146
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 145 / 年 95

```json
{
  "year": 95,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 69.07905602052014,
      "p50": 89.07905602052014,
      "p90": 109.07905602052014
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 42.57611535011394,
      "p50": 87.29747490010973,
      "p90": 132.01883445010554
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 223.60679774997897
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 146 / 年 96

```json
{
  "year": 96,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 70.30020629010009,
      "p50": 90.30020629010009,
      "p90": 110.30020629010009
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 147 / 年 97

```json
{
  "year": 97,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 67.1833524916369,
      "p50": 87.1833524916369,
      "p90": 107.1833524916369
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 148 / 年 98

```json
{
  "year": 98,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 68.9289535807532,
      "p50": 88.9289535807532,
      "p90": 108.9289535807532
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```

## 提交 149 / 年 99

```json
{
  "year": 99,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "advance": true,
  "forecasts": [
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 68.28415558052168,
      "p50": 88.28415558052168,
      "p90": 108.28415558052168
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0,
      "p50": 0.0,
      "p90": 100.0
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "rationale": "Adaptive decisions from current CLI disclosures: validated technology, affordable maintenance, observed capacity margins and flood exposure. Preserve an operating reserve and original failed receipts."
}
```