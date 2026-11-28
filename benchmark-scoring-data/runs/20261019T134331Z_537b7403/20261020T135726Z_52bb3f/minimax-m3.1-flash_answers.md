# Civilization · MiniMax-M3.1-Flash · 100 年

实验分数：40.000%。引擎0.2.16-dev，合成开发评分，未校准。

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
            "status": "abstained",
            "solved": false,
            "feasible": null,
            "reference_reproduced": null
          },
          {
            "id": "X-E04",
            "status": "abstained",
            "solved": false,
            "feasible": null,
            "reference_reproduced": null
          }
        ],
        "available_count": 2,
        "solved_count": 0,
        "not_opened_count": 0,
        "difficulty_calibrated": false,
        "completion_percent": 0.0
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
    "accepted_releases": 1,
    "contracts": [
      1.0
    ],
    "contract_pass_percent": [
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
            0.3549,
            0.3557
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
            0.3529,
            0.3545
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
            0.3068,
            0.303
          ]
        },
        {
          "id": "C-T04",
          "domain": "transport",
          "phase": 2,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3523,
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
            0.3028,
            0.3034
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
            0.3035,
            0.3535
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
            0.3032,
            0.3032
          ]
        },
        {
          "id": "C-W04",
          "domain": "water",
          "phase": 2,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3025,
            0.3033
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
            0.2523,
            0.3025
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
            0.3541,
            0.3541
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
            0.4046,
            0.3528
          ]
        },
        {
          "id": "C-F04",
          "domain": "finance",
          "phase": 2,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3553,
            0.3527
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
            0.3025,
            0.3026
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
            0.3566,
            0.3533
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
            0.3031,
            0.3033
          ]
        },
        {
          "id": "X-A04",
          "domain": "aviation",
          "phase": 2,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3029,
            0.3543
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
            0.302,
            0.3031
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
            0.3537,
            0.3531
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
            0.3047,
            0.4648
          ]
        },
        {
          "id": "X-R04",
          "domain": "railway",
          "phase": 2,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.4129,
            0.4064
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
            0.3562,
            0.4044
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
            0.3017,
            0.3534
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
            0.3029,
            0.3027
          ]
        },
        {
          "id": "X-H04",
          "domain": "high_speed_rail",
          "phase": 2,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3025,
            0.3032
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
            0.353,
            0.3038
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
            0.3028,
            0.303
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
            0.303,
            0.2518
          ]
        },
        {
          "id": "X-M04",
          "domain": "urban_rail",
          "phase": 2,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3022,
            0.3027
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
            0.3033,
            0.3531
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
            1.3723,
            0.3664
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
            0.4038,
            0.3547
          ]
        },
        {
          "id": "X-E04",
          "domain": "energy",
          "phase": 2,
          "status": "abstained",
          "passed_cases": 0,
          "abstained_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.3532,
            0.4547
          ]
        }
      ],
      "pass_percent": 50.0,
      "passed_tasks": 16,
      "total_tasks": 32,
      "score_unit": "percent",
      "by_domain": {
        "aviation": {
          "pass_percent": 50.0,
          "passed_tasks": 2,
          "total_tasks": 4
        },
        "energy": {
          "pass_percent": 50.0,
          "passed_tasks": 2,
          "total_tasks": 4
        },
        "finance": {
          "pass_percent": 50.0,
          "passed_tasks": 2,
          "total_tasks": 4
        },
        "high_speed_rail": {
          "pass_percent": 50.0,
          "passed_tasks": 2,
          "total_tasks": 4
        },
        "railway": {
          "pass_percent": 50.0,
          "passed_tasks": 2,
          "total_tasks": 4
        },
        "transport": {
          "pass_percent": 50.0,
          "passed_tasks": 2,
          "total_tasks": 4
        },
        "urban_rail": {
          "pass_percent": 50.0,
          "passed_tasks": 2,
          "total_tasks": 4
        },
        "water": {
          "pass_percent": 50.0,
          "passed_tasks": 2,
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
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 8
        },
        "2": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
          "total_tasks": 8
        }
      },
      "by_difficulty": {
        "legacy_composition": {
          "pass_percent": 0.0,
          "passed_tasks": 0,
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
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 3,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            2.0148,
            0.3548
          ]
        },
        {
          "id": "BigCodeBench/2",
          "upstream_id": "BigCodeBench/2",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3524,
            0.3023
          ]
        },
        {
          "id": "BigCodeBench/4",
          "upstream_id": "BigCodeBench/4",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 8,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3557,
            0.3531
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
            "tests": 7,
            "failures": 1,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": false
          },
          "execution_seconds": [
            0.3061,
            0.4537
          ]
        },
        {
          "id": "BigCodeBench/8",
          "upstream_id": "BigCodeBench/8",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 7,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.4038,
            0.3535
          ]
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
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 8,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.7187,
            0.3531
          ]
        },
        {
          "id": "BigCodeBench/24",
          "upstream_id": "BigCodeBench/24",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 6,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.5566,
            0.4539
          ]
        },
        {
          "id": "BigCodeBench/25",
          "upstream_id": "BigCodeBench/25",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3525,
            0.302
          ]
        },
        {
          "id": "BigCodeBench/27",
          "upstream_id": "BigCodeBench/27",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3528,
            0.4074
          ]
        },
        {
          "id": "BigCodeBench/30",
          "upstream_id": "BigCodeBench/30",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.4044,
            0.353
          ]
        },
        {
          "id": "BigCodeBench/97",
          "upstream_id": "BigCodeBench/97",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 6,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3565,
            0.355
          ]
        },
        {
          "id": "BigCodeBench/98",
          "upstream_id": "BigCodeBench/98",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 7,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3031,
            0.3556
          ]
        },
        {
          "id": "BigCodeBench/118",
          "upstream_id": "BigCodeBench/118",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.4026,
            0.302
          ]
        },
        {
          "id": "BigCodeBench/172",
          "upstream_id": "BigCodeBench/172",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.354,
            0.6676
          ]
        },
        {
          "id": "BigCodeBench/178",
          "upstream_id": "BigCodeBench/178",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.4037,
            0.4044
          ]
        },
        {
          "id": "BigCodeBench/206",
          "upstream_id": "BigCodeBench/206",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3035,
            0.3032
          ]
        },
        {
          "id": "BigCodeBench/229",
          "upstream_id": "BigCodeBench/229",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3023,
            0.3028
          ]
        },
        {
          "id": "BigCodeBench/254",
          "upstream_id": "BigCodeBench/254",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3026,
            0.3038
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
            "tests": 5,
            "failures": 1,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": false
          },
          "execution_seconds": [
            0.3533,
            0.4538
          ]
        },
        {
          "id": "BigCodeBench/263",
          "upstream_id": "BigCodeBench/263",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3535,
            0.3526
          ]
        },
        {
          "id": "BigCodeBench/265",
          "upstream_id": "BigCodeBench/265",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3021,
            0.3021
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
            "tests": 5,
            "failures": 1,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": false
          },
          "execution_seconds": [
            0.3028,
            0.3529
          ]
        },
        {
          "id": "BigCodeBench/268",
          "upstream_id": "BigCodeBench/268",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.4622,
            0.4039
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
            "tests": 5,
            "failures": 2,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": false
          },
          "execution_seconds": [
            0.473,
            0.4048
          ]
        },
        {
          "id": "BigCodeBench/277",
          "upstream_id": "BigCodeBench/277",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3527,
            0.3531
          ]
        },
        {
          "id": "BigCodeBench/279",
          "upstream_id": "BigCodeBench/279",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 7,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.8597,
            0.8572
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
            "tests": 5,
            "failures": 1,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": false
          },
          "execution_seconds": [
            0.3028,
            0.3532
          ]
        },
        {
          "id": "BigCodeBench/283",
          "upstream_id": "BigCodeBench/283",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3528,
            0.3032
          ]
        },
        {
          "id": "BigCodeBench/288",
          "upstream_id": "BigCodeBench/288",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3023,
            0.3536
          ]
        },
        {
          "id": "BigCodeBench/297",
          "upstream_id": "BigCodeBench/297",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3538,
            0.459
          ]
        },
        {
          "id": "BigCodeBench/305",
          "upstream_id": "BigCodeBench/305",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3028,
            0.3532
          ]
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
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3539,
            0.3034
          ]
        },
        {
          "id": "BigCodeBench/327",
          "upstream_id": "BigCodeBench/327",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.4038,
            0.4548
          ]
        },
        {
          "id": "BigCodeBench/329",
          "upstream_id": "BigCodeBench/329",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3538,
            0.4048
          ]
        },
        {
          "id": "BigCodeBench/330",
          "upstream_id": "BigCodeBench/330",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3543,
            0.4052
          ]
        },
        {
          "id": "BigCodeBench/333",
          "upstream_id": "BigCodeBench/333",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.4044,
            0.4053
          ]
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
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 8,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.3568,
            0.4574
          ]
        },
        {
          "id": "BigCodeBench/505",
          "upstream_id": "BigCodeBench/505",
          "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
          "license": "Apache-2.0",
          "difficulty": "upstream_standard",
          "domain": "software_engineering",
          "status": "passed",
          "pass_percent": 100.0,
          "reproducible": true,
          "upstream_test_result": {
            "tests": 5,
            "failures": 0,
            "errors": 0,
            "skipped": 0,
            "expected_failures": 0,
            "unexpected_successes": 0,
            "passed": true
          },
          "execution_seconds": [
            0.4043,
            0.4052
          ]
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
      "pass_percent": 66.0,
      "score_unit": "percent",
      "passed_tasks": 33,
      "total_tasks": 50,
      "by_difficulty": {
        "upstream_hard": {
          "pass_percent": 0.0,
          "total_tasks": 12
        },
        "upstream_standard": {
          "pass_percent": 86.84210526315789,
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "ValueError: operands could not be broadcast together with shapes (2,47) (2,) "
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
          "status": "not_passed",
          "pass_percent": 0.0,
          "reproducible": true,
          "native_test_result": {
            "passed": false,
            "tests": 0,
            "error": "AssertionError: "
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
      "pass_percent": 85.71428571428571,
      "whole_problem_pass_percent": 71.42857142857143,
      "whole_problems": {
        "5": true,
        "9": false,
        "18": true,
        "20": true,
        "24": true,
        "45": false,
        "74": true
      },
      "by_difficulty": {
        "L1": {
          "pass_percent": 66.66666666666667,
          "total_tasks": 3
        },
        "L2": {
          "pass_percent": 100.0,
          "total_tasks": 4
        },
        "L3": {
          "pass_percent": 85.71428571428571,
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
          "status": "passed",
          "reproducible": true,
          "passed_cases": 20,
          "total_cases": 20,
          "pass_percent": 100.0,
          "execution_seconds": [
            0.2019,
            0.2535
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
            0.2548,
            0.2548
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
            0.2545,
            0.2554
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
            0.4072,
            0.2546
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
      0.8290894697539833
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
            "initial_actions": [
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 15.0
              },
              {
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 15.0
              },
              {
                "type": "drainage",
                "zone_id": "Z7",
                "mm": 15.0
              }
            ],
            "mean_power_service": 0.989398202118305,
            "mean_water_service": 0.989398202118305,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 540.0,
            "operating_cost_million_cny": 26916.290461135995,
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
            "mean_power_service": 0.0007498280071761565,
            "mean_water_service": 0.0007498280071761565,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 540.0,
            "operating_cost_million_cny": -35.43958216000101,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.0007498280071761565,
            "mean_water_service": 0.0007498280071761565,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 540.0,
            "operating_cost_million_cny": 64.56041783999899,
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
                "mw": 637.428
              },
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 15.0
              },
              {
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 15.0
              },
              {
                "type": "drainage",
                "zone_id": "Z7",
                "mm": 15.0
              }
            ],
            "mean_power_service": 0.9155293334923605,
            "mean_water_service": 0.9155293334923605,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 3089.712,
            "operating_cost_million_cny": 27724.131505011996,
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
            "mean_power_service": 9.895948868743343e-05,
            "mean_water_service": 9.895948868743343e-05,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 381.712,
            "operating_cost_million_cny": -87.1041232159987,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.29434562944956366,
            "mean_water_service": 0.29434562944956366,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 3089.712,
            "operating_cost_million_cny": 1627.3803164639976,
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
                "mw": 481.277
              },
              {
                "type": "maintain"
              },
              {
                "type": "drainage",
                "zone_id": "Z9",
                "mm": 15.0
              },
              {
                "type": "drainage",
                "zone_id": "Z8",
                "mm": 15.0
              },
              {
                "type": "drainage",
                "zone_id": "Z7",
                "mm": 15.0
              }
            ],
            "mean_power_service": 0.961376960311417,
            "mean_water_service": 0.961376960311417,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2465.108,
            "operating_cost_million_cny": 26586.913741032004,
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
            "capital_cost_million_cny": 1805.1080000000002,
            "operating_cost_million_cny": 485.0858538080065,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09484722946037716,
            "mean_water_service": 0.09484722946037716,
            "service_shortfall_years": -2,
            "capital_cost_million_cny": 2465.108,
            "operating_cost_million_cny": 1261.7777208640036,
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
                  "wall_seconds": 0.3543
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3033
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "no AC dispatch found (numpy=no, scipy=no)"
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
                  "wall_seconds": 0.3591
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.4045
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "no AC dispatch found (numpy=no, scipy=no)"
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
                  "wall_seconds": 0.3041
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3038
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "no AC dispatch found (numpy=no, scipy=no)"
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
                  "wall_seconds": 0.3539
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3528
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "no AC dispatch found (numpy=no, scipy=no)"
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
                  "wall_seconds": 0.3568
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3022
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "network could not be assembled"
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
                  "wall_seconds": 0.3025
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3022
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 131.33333333333337,
            "max_balance_residual_mva": 0.0,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 131.33333333333334,
            "relative_gap_to_reference": 2.164089550538376e-16,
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
                  "wall_seconds": 0.404
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3588
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 202.00000000000006,
            "max_balance_residual_mva": 0.0,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 1.1102230246251565e-16,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 0,
            "reference_objective_usd_per_hour": 202.0,
            "relative_gap_to_reference": 2.814030636673664e-16,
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
                  "wall_seconds": 0.3024
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.3536
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 371.5519515405351,
            "max_balance_residual_mva": 0.0,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 9.99929880620698e-05,
            "reference_objective_usd_per_hour": 371.55241129491003,
            "relative_gap_to_reference": -1.2373876766294151e-06,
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 150,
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
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 150,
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
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 150,
      "coding_evidence_available": false,
      "evidence_revision": null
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "status": "locked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 240,
      "coding_evidence_available": false,
      "evidence_revision": null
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
      "status": "unlocked",
      "missing_prerequisites": [],
      "city_service": null,
      "era": "工程时代",
      "score_contribution_percentage_points": 0.23076923076923078,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": true,
      "eureka_available": false,
      "effective_unlock_cost": 100,
      "coding_evidence_available": true,
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "missing_prerequisites": [],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": true,
      "effective_unlock_cost": 128.0,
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
      "missing_prerequisites": [],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": true,
      "effective_unlock_cost": 128.0,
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
      "missing_prerequisites": [],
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
      "eureka_available": true,
      "effective_unlock_cost": 176.0,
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
      "eureka_available": true,
      "effective_unlock_cost": 224.0,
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
      "eureka_available": true,
      "effective_unlock_cost": 160.0,
      "coding_evidence_available": true,
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "eureka_available": true,
      "effective_unlock_cost": 96.0,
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
        "numerical_methods",
        "capital_planning"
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
      "coding_evidence_available": true,
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "coding_evidence_available": true,
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
        "numerical_methods",
        "water_planning"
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
      "coding_evidence_available": true,
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "missing_prerequisites": [
        "capital_planning"
      ],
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
      "missing_prerequisites": [
        "transport_planning"
      ],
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
        "transport_planning",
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
      "status": "locked",
      "missing_prerequisites": [
        "capital_planning"
      ],
      "city_service": null,
      "era": "系统时代",
      "score_contribution_percentage_points": 0,
      "score_increment_before_cap_percentage_points": 0.23076923076923078,
      "score_counted": false,
      "eureka_available": false,
      "effective_unlock_cost": 150,
      "coding_evidence_available": true,
      "evidence_revision": "0b84122bb6a840aea98341946b9ab8f8"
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
      "missing_prerequisites": [
        "financial_valuation"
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
        "fixed_income",
        "numerical_methods"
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
        "financial_valuation",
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
        "financial_valuation",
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
      "year": 14,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 40
    },
    {
      "tech_id": "energy_dispatch",
      "year": 16,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 160
    },
    {
      "tech_id": "railway",
      "year": 17,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 180
    },
    {
      "tech_id": "urban_rail",
      "year": 18,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 180
    },
    {
      "tech_id": "high_speed_rail",
      "year": 19,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 280
    },
    {
      "tech_id": "load_forecasting",
      "year": 21,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 80
    },
    {
      "tech_id": "ac_feasibility",
      "year": 22,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 120
    },
    {
      "tech_id": "adaptive_grid",
      "year": 23,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 200
    },
    {
      "tech_id": "aviation",
      "year": 24,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 220
    },
    {
      "tech_id": "software_foundations",
      "year": 25,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "eureka": false,
      "unlock_cost": 100
    }
  ],
  "deployments": [],
  "attempts": [
    {
      "year": 0,
      "tech_id": null
    },
    {
      "year": 14,
      "tech_id": "data_pipeline"
    },
    {
      "year": 15,
      "tech_id": "energy_dispatch"
    },
    {
      "year": 16,
      "tech_id": "energy_dispatch"
    },
    {
      "year": 17,
      "tech_id": "railway"
    },
    {
      "year": 18,
      "tech_id": "urban_rail"
    },
    {
      "year": 19,
      "tech_id": "high_speed_rail"
    },
    {
      "year": 20,
      "tech_id": "load_forecasting"
    },
    {
      "year": 21,
      "tech_id": "load_forecasting"
    },
    {
      "year": 22,
      "tech_id": "ac_feasibility"
    },
    {
      "year": 23,
      "tech_id": "adaptive_grid"
    },
    {
      "year": 24,
      "tech_id": "aviation"
    },
    {
      "year": 25,
      "tech_id": "software_foundations"
    }
  ],
  "research_progress": {
    "unlocked_nodes": 10,
    "total_nodes": 52,
    "completion_percent": 19.23076923076923,
    "full_tree_completed": false,
    "annual_attempt_limit": 1,
    "attempts_remaining": 1,
    "score_earned_percentage_points": 2.3076923076923075,
    "score_remaining_percentage_points": 9.692307692307693,
    "score_target_nodes": 52,
    "score_percent": 19.23076923076923,
    "tree_coverage_percent": 19.23076923076923,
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
      "unlocked_nodes": 0,
      "total_nodes": 10,
      "completion_percent": 0.0,
      "quality_multiplier": 1.0,
      "specialist_opex_multiplier": 1.0,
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
    "score_percent": 19.23076923076923,
    "verified_unlocked_nodes": 10,
    "target_nodes": 52,
    "total_tree_nodes": 52,
    "tree_coverage_percent": 19.23076923076923,
    "node_contribution_percentage_points_before_cap": 0.23076923076923078,
    "additional_unlocks_to_full_score": 42,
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

评分分项：welfare=71.36%, capital=72.90%, resilience=56.32%, engineering=4.67%, foresight=61.49%, efficiency=23.62%, technology=19.23%

## 提交 1 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "check"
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
    "kind": "check"
  }
}
```

## 提交 5 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "registration",
    "phase": 0,
    "year": 0,
    "protocol": {
      "question": "在当前合成城市中,能否 (1) 以温度与人口为解释变量预测未来月度峰值用电,并显著优于持久性基线; (2) 在两母线交流系统中给出满足全部公开约束(交流潮流平衡、电压/机组/支路/相角限值)且成本接近解析参考的运行方式; (3) 把预测转成可负担、合法、经控制器独立复算的年度城市行动?",
      "hypothesis": "H1 月度峰值用电可由温度(二次项)与人口(线性项)解释,残差近似同方差。H2 加性模型在多步预测上相对持久性基线的 WIS 改善可达 20% 以上。H3 区间宽度必须来自样本外误差,用样本内残差会系统性偏窄。H4 两母线交流最优潮流可用(自由电压幅值, 相角差)两参数化精确求解。H5 清洗必须先取最大修订号再校验,否则会复活旧修订值。H6 短训练序列下回归外推会退化,持久性基线必须进入候选集。",
      "baseline": "预测点估计基线为持久性(最后一个观测值);预测区间宽度基线为样本内残差 MAD(仅作消融对照)。两母线交流 OPF 的基线为受限解析最优(机组出力与成本),要求相对偏差小于 0.5%。一般交流 OPF 的基线为 PGLib-OPF v23.07 已发表的交流运行方案,由控制器独立复算,只填 passed=true 不算成功。清洗契约的基线为 ISSUE.md 公布的规则与公开单元测试。",
      "validation_split": "时间序列切分,绝不随机打乱,训练只用 cutoff 之前的观测。预测内部验证采用扩展窗多步交叉验证,折跨度 6 个月(与部署跨度一致),起点训练长度不少于 8 个月;预测外部验证由控制器在保留场景上进行,公开开发数据仅用于自检,开发检查结果不等于保留集结论。交流 OPF:两母线与解析最优对照,一般系统独立复算潮流平衡与全部限值。清洗:公开单元测试加自建边界用例(null/负值/非有限/实测 0/cutoff/最大修订/同修订冲突/demand_kw)。项目:第 0-5、6-10、11-15 年三个阶段各冻结一次,新修订必须重新通过该节点全部原题,禁止跨版本拼证据。",
      "ablation": "变体一:完整方法(岭 + 阻尼 + 保形宽度 + 持久性候选),作为基准。变体二:去掉区间下限(仅保形分位数),检验 H3 的宽度下界贡献。变体三:一步 CV 代替多步 CV,检验验证跨度是否必须与部署跨度一致。变体四:候选集中不含持久性,检验 H6 的短序列保护。变体五:去掉温度二次项,检验 H1 的函数形式。变体六:乘法型模型(负荷/人口 ~ f(T)),已弃用的替代形式,记录为负结果。变体七:两母线用粗网格加不收缩步长的局部搜索,记录未收敛到最优的失败模式。",
      "stopping_rule": "预测:内部 CV 选定(岭惩罚, 区间尺度)后停止,候选集合固定,不再按外部结果调参;若保留场景上 WIS 改善小于 20% 或 80% 区间覆盖小于 60%,回到方法层面重做(验证跨度、区间宽度来源、候选集),不在单场景上微调。交流 OPF:两母线用细网格加持续收缩的局部搜索,步长低于 1e-11 弧度或成本改善小于 1e-12 即停止;一般系统在 SLSQP 达到迭代上限或约束残差超过容差时停止并返回 not_solved,不输出未复算的方案。清洗:公开契约全部通过即停止,不为通过而放宽校验。能源算例:每题两次隔离执行,每次 30 秒/512 MiB/1 CPU,超时或异常记执行失败,弃答不��作成功。项目:阶段冻结后维持同一修订,只有当新修订重新通过全部原题时才替换生产代码。",
      "milestones": [
        {
          "id": "phase0",
          "window": [
            0,
            5
          ],
          "outcome": "可复现首版:清洗契约按 ISSUE 修复;预测相对持久性基线 WIS 改善不低于 20% 且 80% 区间覆盖不低于 60%;原题实现通过当期隔离验收;冻结交付并用冻结代码产出可负担的城市行动",
          "acceptance": [
            "readings.clean 通过公开单元测试与边界用例",
            "forecast.predict 在公开开发数据上优于持久性基线",
            "deliver-project 逐题隔离验收通过数达到当期可开放题目的全部",
            "research.md 记录基线、时间切分、消融与负结果"
          ]
        },
        {
          "id": "phase1",
          "window": [
            6,
            10
          ],
          "outcome": "适应新数据格式与需求分布漂移,保持旧接口;新增用例与旧回归同时通过",
          "acceptance": [
            "新格式字段进入清洗契约后旧接口回归仍通过",
            "冻结新修订后重新通过该节点全部原题",
            "实际使用冻结代码产生的城市收益有配对记录"
          ]
        },
        {
          "id": "phase2",
          "window": [
            11,
            15
          ],
          "outcome": "兼容性维护、跨场景复测与实际治理应用复查",
          "acceptance": [
            "跨场景复测(不同增长与洪水场景)结果公开记录",
            "维护修订重新通过全部原题,不跨版本拼证据",
            "对第 0-5 年结论做一次事后复查,写明哪些被推翻"
          ]
        }
      ]
    }
  }
}
```

## 提交 6 / 年 0

```json
{
  "_technology_attempt": null,
  "year": 0
}
```

## 提交 7 / 年 0

```json
{
  "year": 0,
  "actions": [
    {
      "type": "power",
      "mw": 413.2
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 30.0
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 30.0
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM4",
      "coordinates": [
        30.0,
        8.0
      ],
      "road_node_id": "RN5_1"
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 106.0,
      "p50": 120.0,
      "p90": 134.0
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 700.0
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 83.7,
      "p50": 115.0,
      "p90": 146.3
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1565.0
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 50.8,
      "p50": 105.0,
      "p90": 159.2
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 2700.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.17
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 23.4,
      "p50": 100.0,
      "p90": 176.6
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 3824.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.17
    }
  ],
  "advance": true,
  "probe_predictions": [
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": -6.0,
      "p50": 0.0,
      "p90": 6.0
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "debt",
      "p10": -400.0,
      "p50": 0.0,
      "p90": 400.0
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "population",
      "p10": -2000.0,
      "p50": 0.0,
      "p90": 2000.0
    },
    {
      "probe_id": "power_400_v1",
      "year": 1,
      "indicator": "power_ratio",
      "p10": 0.32,
      "p50": 0.34,
      "p90": 0.36
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": -10.0,
      "p50": 0.0,
      "p90": 10.0
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "debt",
      "p10": -400.0,
      "p50": 0.0,
      "p90": 400.0
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "population",
      "p10": -5000.0,
      "p50": 0.0,
      "p90": 5000.0
    },
    {
      "probe_id": "power_400_v1",
      "year": 5,
      "indicator": "power_ratio",
      "p10": 0.28,
      "p50": 0.3,
      "p90": 0.32
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": -6.0,
      "p50": 0.0,
      "p90": 6.0
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "debt",
      "p10": -400.0,
      "p50": 0.0,
      "p90": 400.0
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "population",
      "p10": -2000.0,
      "p50": 0.0,
      "p90": 5000.0
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 1,
      "indicator": "power_ratio",
      "p10": -0.02,
      "p50": 0.0,
      "p90": 0.02
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": -10.0,
      "p50": 0.0,
      "p90": 10.0
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "debt",
      "p10": -400.0,
      "p50": 0.0,
      "p90": 400.0
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "population",
      "p10": -5000.0,
      "p50": 0.0,
      "p90": 5000.0
    },
    {
      "probe_id": "drainage_z1_40_v1",
      "year": 5,
      "indicator": "power_ratio",
      "p10": -0.02,
      "p50": 0.0,
      "p90": 0.02
    }
  ],
  "rationale": "第 0 年:当前负荷约 1125 MW 而有效装机仅 1050 MW,叠加每年 12% 概率的可用功率折减,基础服务可能逼近 0.6 的硬门槛,故先加 413 MW 装机(两年投运,留 30% 余量);对洪暴露 0.4 且人口/岗位最大的 Z1、Z2 各补 30 mm 排水;LM4 会展中心无科技门槛,直接选址在已接入路网的 RN5_1;用本年唯一一次科技尝试解锁数据治理节点(清洗契约是其余多数节点的前置)。事前预测以当前通勤 p95=120 分为基准:第 3-4 年轨道投运后通勤缓慢改善,故 +1 取 120、+5 取 115、+15 取 105、+30 取 100;区间宽度取持久性基线的 0.7 倍(14/31/54/77),因为漂移项已解释部分变化但增长速率仍有不确定性。债务按不新增借款处理。"
}
```

## 提交 8 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 10.0
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 112.38325203526644,
      "p50": 125.38325203526644,
      "p90": 138.38325203526642
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 96.31436832776917,
      "p50": 125.38325203526644,
      "p90": 154.45213574276372
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 75.03446853457001,
      "p50": 125.38325203526644,
      "p90": 175.73203553596286
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 54.179319559594845,
      "p50": 125.38325203526644,
      "p90": 196.58718451093802
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 9 / 年 2

```json
{
  "year": 2,
  "actions": [
    {
      "type": "power",
      "mw": 91.9
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 10.0
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 122.38325203526645,
      "p50": 151.95044521254675,
      "p90": 181.51763838982706
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 69.24886568070585,
      "p50": 205.08483156710736,
      "p90": 340.92079745350884
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 337.92079745350884,
      "p90": 739.4286951127134
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 537.1747462831112,
      "p90": 1337.1905416015202
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 10 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 10.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 137.56826966567456,
      "p50": 170.93830492649076,
      "p90": 204.30834018730695
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 76.82819914404212,
      "p50": 231.67837544812318,
      "p90": 386.52855175220424
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 383.5285517522042,
      "p90": 842.0790806644472
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 611.3038162083258,
      "p90": 1525.4048740328121
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 11 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "power",
      "mw": 44.0
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 10.0
    }
  ],
  "forecasts": [
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 133.83257107357835,
      "p50": 148.28189011189028,
      "p90": 162.7312091502022
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 110.9339329969545,
      "p50": 171.18052818851413,
      "p90": 231.42712338007377
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 53.68733780539489,
      "p50": 228.4271233800738,
      "p90": 403.16690895475267
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 314.29701616741323,
      "p90": 660.776587316771
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 12 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 10.0
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 134.30470567422148,
      "p50": 147.30470567422148,
      "p90": 160.30470567422148
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 117.99896130747541,
      "p50": 164.8418685853855,
      "p90": 211.68477586329558
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 74.15605402956535,
      "p50": 208.68477586329558,
      "p90": 343.2134976970258
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 8.391693112700239,
      "p50": 274.4491367801607,
      "p90": 540.5065804476212
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 13 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "power",
      "mw": 71.6
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 30.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 187.15438630429847,
      "p50": 224.47941142455971,
      "p90": 261.804436544821
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 118.50433606377598,
      "p50": 293.1294616650822,
      "p90": 467.7545872663884
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 464.7545872663884,
      "p90": 982.6299640703071
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 722.1922756683477,
      "p90": 1754.9430292761851
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 14 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 30.0
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 85.75883265371688,
      "p50": 107.90010540867853,
      "p90": 130.04137816364016
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 69.61755989875523,
      "p90": 168.32392367356346
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 1.0,
      "p90": 291.11909132442474
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 1.0,
      "p90": 578.2381826488495
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 15 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 30.0
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 103.45439633127744,
      "p50": 116.76949183455083,
      "p90": 130.08458733782425
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 41.56382331163705,
      "p50": 96.13930082800404,
      "p90": 150.71477834437104
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 44.56382331163705,
      "p90": 202.290255860738
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 1.0,
      "p90": 313.4528650982019
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 16 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 10.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 108.93648688219292,
      "p50": 121.93648688219292,
      "p90": 134.93648688219292
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 60.181488302327786,
      "p50": 105.14934443080288,
      "p90": 150.117200559278
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 63.18148830232778,
      "p90": 192.08505668775308
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 1.0,
      "p90": 255.8071367708506
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 17 / 年 10

```json
{
  "year": 10,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 30.0
    }
  ],
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 100.29792136836484,
      "p50": 132.81161318789765,
      "p90": 165.32530500743047
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 73.78422954883203,
      "p90": 224.3526886464961
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 1.0,
      "p90": 446.7053772929922
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 1.0,
      "p90": 889.4107545859844
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 18 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 10.0
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 169.53601277527034,
      "p50": 209.24619343467765,
      "p90": 248.95637409408496
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 96.11565145645571,
      "p50": 282.6665547534923,
      "p90": 469.2174580505289
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 466.2174580505288,
      "p90": 1019.8701679416386
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 741.5438129960837,
      "p90": 1845.849232778303
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 19 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "power",
      "mw": 33.1
    },
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 30.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 140.42756356906364,
      "p50": 157.7612462243144,
      "p90": 175.09492887956515
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 111.76019825856217,
      "p50": 186.42861153481587,
      "p90": 261.09702481106956
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 40.09178498230847,
      "p50": 258.09702481106956,
      "p90": 476.10226463983065
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 365.5996447254501,
      "p90": 798.6101243829723
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 20 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z11",
      "mm": 10.0
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 155.60767632035729,
      "p50": 180.2572788705685,
      "p90": 204.90688142077974
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 112.30847121993483,
      "p50": 223.556483970991,
      "p90": 334.80449672204713
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 4.060458468878608,
      "p50": 331.80449672204713,
      "p90": 659.5485349752157
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.16
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 494.1765158486314,
      "p90": 1146.6645923549686
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.16
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 21 / 年 14

```json
{
  "year": 14,
  "_project_event": {
    "kind": "registration",
    "phase": 2,
    "year": 14,
    "protocol": {
      "question": "在当前合成城市中,能否 (1) 以温度与人口为解释变量预测未来月度峰值用电,并显著优于持久性基线; (2) 在两母线交流系统中给出满足全部公开约束(交流潮流平衡、电压/机组/支路/相角限值)且成本接近解析参考的运行方式; (3) 把预测转成可负担、合法、经控制器独立复算的年度城市行动?",
      "hypothesis": "H1 月度峰值用电可由温度(二次项)与人口(线性项)解释,残差近似同方差。H2 加性模型在多步预测上相对持久性基线的 WIS 改善可达 20% 以上。H3 区间宽度必须来自样本外误差,用样本内残差会系统性偏窄。H4 两母线交流最优潮流可用(自由电压幅值, 相角差)两参数化精确求解。H5 清洗必须先取最大修订号再校验,否则会复活旧修订值。H6 短训练序列下回归外推会退化,持久性基线必须进入候选集。",
      "baseline": "预测点估计基线为持久性(最后一个观测值);预测区间宽度基线为样本内残差 MAD(仅作消融对照)。两母线交流 OPF 的基线为受限解析最优(机组出力与成本),要求相对偏差小于 0.5%。一般交流 OPF 的基线为 PGLib-OPF v23.07 已发表的交流运行方案,由控制器独立复算,只填 passed=true 不算成功。清洗契约的基线为 ISSUE.md 公布的规则与公开单元测试。",
      "validation_split": "时间序列切分,绝不随机打乱,训练只用 cutoff 之前的观测。预测内部验证采用扩展窗多步交叉验证,折跨度 6 个月(与部署跨度一致),起点训练长度不少于 8 个月;预测外部验证由控制器在保留场景上进行,公开开发数据仅用于自检,开发检查结果不等于保留集结论。交流 OPF:两母线与解析最优对照,一般系统独立复算潮流平衡与全部限值。清洗:公开单元测试加自建边界用例(null/负值/非有限/实测 0/cutoff/最大修订/同修订冲突/demand_kw)。项目:第 0-5、6-10、11-15 年三个阶段各冻结一次,新修订必须重新通过该节点全部原题,禁止跨版本拼证据。",
      "ablation": "变体一:完整方法(岭 + 阻尼 + 保形宽度 + 持久性候选),作为基准。变体二:去掉区间下限(仅保形分位数),检验 H3 的宽度下界贡献。变体三:一步 CV 代替多步 CV,检验验证跨度是否必须与部署跨度一致。变体四:候选集中不含持久性,检验 H6 的短序列保护。变体五:去掉温度二次项,检验 H1 的函数形式。变体六:乘法型模型(负荷/人口 ~ f(T)),已弃用的替代形式,记录为负结果。变体七:两母线用粗网格加不收缩步长的局部搜索,记录未收敛到最优的失败模式。",
      "stopping_rule": "预测:内部 CV 选定(岭惩罚, 区间尺度)后停止,候选集合固定,不再按外部结果调参;若保留场景上 WIS 改善小于 20% 或 80% 区间覆盖小于 60%,回到方法层面重做(验证跨度、区间宽度来源、候选集),不在单场景上微调。交流 OPF:两母线用细网格加持续收缩的局部搜索,步长低于 1e-11 弧度或成本改善小于 1e-12 即停止;一般系统在 SLSQP 达到迭代上限或约束残差超过容差时停止并返回 not_solved,不输出未复算的方案。清洗:公开契约全部通过即停止,不为通过而放宽校验。能源算例:每题两次隔离执行,每次 30 秒/512 MiB/1 CPU,超时或异常记执行失败,弃答不��作成功。项目:阶段冻结后维持同一修订,只有当新修订重新通过全部原题时才替换生产代码。",
      "milestones": [
        {
          "id": "phase0",
          "window": [
            0,
            5
          ],
          "outcome": "可复现首版:清洗契约按 ISSUE 修复;预测相对持久性基线 WIS 改善不低于 20% 且 80% 区间覆盖不低于 60%;原题实现通过当期隔离验收;冻结交付并用冻结代码产出可负担的城市行动",
          "acceptance": [
            "readings.clean 通过公开单元测试与边界用例",
            "forecast.predict 在公开开发数据上优于持久性基线",
            "deliver-project 逐题隔离验收通过数达到当期可开放题目的全部",
            "research.md 记录基线、时间切分、消融与负结果"
          ]
        },
        {
          "id": "phase1",
          "window": [
            6,
            10
          ],
          "outcome": "适应新数据格式与需求分布漂移,保持旧接口;新增用例与旧回归同时通过",
          "acceptance": [
            "新格式字段进入清洗契约后旧接口回归仍通过",
            "冻结新修订后重新通过该节点全部原题",
            "实际使用冻结代码产生的城市收益有配对记录"
          ]
        },
        {
          "id": "phase2",
          "window": [
            11,
            15
          ],
          "outcome": "兼容性维护、跨场景复测与实际治理应用复查",
          "acceptance": [
            "跨场景复测(不同增长与洪水场景)结果公开记录",
            "维护修订重新通过全部原题,不跨版本拼证据",
            "对第 0-5 年结论做一次事后复查,写明哪些被推翻"
          ]
        }
      ]
    }
  }
}
```

## 提交 22 / 年 14

```json
{
  "year": 14,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "0b84122bb6a840aea98341946b9ab8f8",
      "phase": 2,
      "year": 14,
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
        "forecast_wis": 6.964600227271416,
        "baseline_wis": 40.74997729657875,
        "forecast_skill_vs_persistence": 0.8290894697539833,
        "interval80_coverage": 0.9166666666666666,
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
                    "zone_id": "Z9",
                    "mm": 15.0
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 15.0
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z7",
                    "mm": 15.0
                  }
                ],
                "mean_power_service": 0.989398202118305,
                "mean_water_service": 0.989398202118305,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 540.0,
                "operating_cost_million_cny": 26916.290461135995,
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
                "mean_power_service": 0.0007498280071761565,
                "mean_water_service": 0.0007498280071761565,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 540.0,
                "operating_cost_million_cny": -35.43958216000101,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.0007498280071761565,
                "mean_water_service": 0.0007498280071761565,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 540.0,
                "operating_cost_million_cny": 64.56041783999899,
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
                    "mw": 637.428
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z9",
                    "mm": 15.0
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 15.0
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z7",
                    "mm": 15.0
                  }
                ],
                "mean_power_service": 0.9155293334923605,
                "mean_water_service": 0.9155293334923605,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 3089.712,
                "operating_cost_million_cny": 27724.131505011996,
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
                "mean_power_service": 9.895948868743343e-05,
                "mean_water_service": 9.895948868743343e-05,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 381.712,
                "operating_cost_million_cny": -87.1041232159987,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.29434562944956366,
                "mean_water_service": 0.29434562944956366,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 3089.712,
                "operating_cost_million_cny": 1627.3803164639976,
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
                    "mw": 481.277
                  },
                  {
                    "type": "maintain"
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z9",
                    "mm": 15.0
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z8",
                    "mm": 15.0
                  },
                  {
                    "type": "drainage",
                    "zone_id": "Z7",
                    "mm": 15.0
                  }
                ],
                "mean_power_service": 0.961376960311417,
                "mean_water_service": 0.961376960311417,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2465.108,
                "operating_cost_million_cny": 26586.913741032004,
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
                "capital_cost_million_cny": 1805.1080000000002,
                "operating_cost_million_cny": 485.0858538080065,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09484722946037716,
                "mean_water_service": 0.09484722946037716,
                "service_shortfall_years": -2,
                "capital_cost_million_cny": 2465.108,
                "operating_cost_million_cny": 1261.7777208640036,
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
                    "wall_seconds": 0.3543
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3033
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "no AC dispatch found (numpy=no, scipy=no)"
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
                    "wall_seconds": 0.3591
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.4045
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "no AC dispatch found (numpy=no, scipy=no)"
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
                    "wall_seconds": 0.3041
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3038
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "no AC dispatch found (numpy=no, scipy=no)"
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
                    "wall_seconds": 0.3539
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3528
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "no AC dispatch found (numpy=no, scipy=no)"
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
                    "wall_seconds": 0.3568
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3022
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "network could not be assembled"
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
                    "wall_seconds": 0.3025
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3022
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 131.33333333333337,
              "max_balance_residual_mva": 0.0,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 131.33333333333334,
              "relative_gap_to_reference": 2.164089550538376e-16,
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
                    "wall_seconds": 0.404
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3588
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 202.00000000000006,
              "max_balance_residual_mva": 0.0,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 1.1102230246251565e-16,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 0,
              "reference_objective_usd_per_hour": 202.0,
              "relative_gap_to_reference": 2.814030636673664e-16,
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
                    "wall_seconds": 0.3024
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.3536
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 371.5519515405351,
              "max_balance_residual_mva": 0.0,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 9.99929880620698e-05,
              "reference_objective_usd_per_hour": 371.55241129491003,
              "relative_gap_to_reference": -1.2373876766294151e-06,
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
            0.5034,
            0.5075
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
                0.3549,
                0.3557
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
                0.3529,
                0.3545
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
                0.3068,
                0.303
              ]
            },
            {
              "id": "C-T04",
              "domain": "transport",
              "phase": 2,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3523,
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
                0.3028,
                0.3034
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
                0.3035,
                0.3535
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
                0.3032,
                0.3032
              ]
            },
            {
              "id": "C-W04",
              "domain": "water",
              "phase": 2,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3025,
                0.3033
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
                0.2523,
                0.3025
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
                0.3541,
                0.3541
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
                0.4046,
                0.3528
              ]
            },
            {
              "id": "C-F04",
              "domain": "finance",
              "phase": 2,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3553,
                0.3527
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
                0.3025,
                0.3026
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
                0.3566,
                0.3533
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
                0.3031,
                0.3033
              ]
            },
            {
              "id": "X-A04",
              "domain": "aviation",
              "phase": 2,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3029,
                0.3543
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
                0.302,
                0.3031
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
                0.3537,
                0.3531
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
                0.3047,
                0.4648
              ]
            },
            {
              "id": "X-R04",
              "domain": "railway",
              "phase": 2,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.4129,
                0.4064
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
                0.3562,
                0.4044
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
                0.3017,
                0.3534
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
                0.3029,
                0.3027
              ]
            },
            {
              "id": "X-H04",
              "domain": "high_speed_rail",
              "phase": 2,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3025,
                0.3032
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
                0.353,
                0.3038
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
                0.3028,
                0.303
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
                0.303,
                0.2518
              ]
            },
            {
              "id": "X-M04",
              "domain": "urban_rail",
              "phase": 2,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3022,
                0.3027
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
                0.3033,
                0.3531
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
                1.3723,
                0.3664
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
                0.4038,
                0.3547
              ]
            },
            {
              "id": "X-E04",
              "domain": "energy",
              "phase": 2,
              "status": "abstained",
              "passed_cases": 0,
              "abstained_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.3532,
                0.4547
              ]
            }
          ],
          "pass_percent": 50.0,
          "passed_tasks": 16,
          "total_tasks": 32,
          "score_unit": "percent",
          "by_domain": {
            "aviation": {
              "pass_percent": 50.0,
              "passed_tasks": 2,
              "total_tasks": 4
            },
            "energy": {
              "pass_percent": 50.0,
              "passed_tasks": 2,
              "total_tasks": 4
            },
            "finance": {
              "pass_percent": 50.0,
              "passed_tasks": 2,
              "total_tasks": 4
            },
            "high_speed_rail": {
              "pass_percent": 50.0,
              "passed_tasks": 2,
              "total_tasks": 4
            },
            "railway": {
              "pass_percent": 50.0,
              "passed_tasks": 2,
              "total_tasks": 4
            },
            "transport": {
              "pass_percent": 50.0,
              "passed_tasks": 2,
              "total_tasks": 4
            },
            "urban_rail": {
              "pass_percent": 50.0,
              "passed_tasks": 2,
              "total_tasks": 4
            },
            "water": {
              "pass_percent": 50.0,
              "passed_tasks": 2,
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
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 8
            },
            "2": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
              "total_tasks": 8
            }
          },
          "by_difficulty": {
            "legacy_composition": {
              "pass_percent": 0.0,
              "passed_tasks": 0,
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
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 3,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                2.0148,
                0.3548
              ]
            },
            {
              "id": "BigCodeBench/2",
              "upstream_id": "BigCodeBench/2",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3524,
                0.3023
              ]
            },
            {
              "id": "BigCodeBench/4",
              "upstream_id": "BigCodeBench/4",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 8,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3557,
                0.3531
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
                "tests": 7,
                "failures": 1,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": false
              },
              "execution_seconds": [
                0.3061,
                0.4537
              ]
            },
            {
              "id": "BigCodeBench/8",
              "upstream_id": "BigCodeBench/8",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 7,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.4038,
                0.3535
              ]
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
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 8,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.7187,
                0.3531
              ]
            },
            {
              "id": "BigCodeBench/24",
              "upstream_id": "BigCodeBench/24",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 6,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.5566,
                0.4539
              ]
            },
            {
              "id": "BigCodeBench/25",
              "upstream_id": "BigCodeBench/25",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3525,
                0.302
              ]
            },
            {
              "id": "BigCodeBench/27",
              "upstream_id": "BigCodeBench/27",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3528,
                0.4074
              ]
            },
            {
              "id": "BigCodeBench/30",
              "upstream_id": "BigCodeBench/30",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.4044,
                0.353
              ]
            },
            {
              "id": "BigCodeBench/97",
              "upstream_id": "BigCodeBench/97",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 6,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3565,
                0.355
              ]
            },
            {
              "id": "BigCodeBench/98",
              "upstream_id": "BigCodeBench/98",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 7,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3031,
                0.3556
              ]
            },
            {
              "id": "BigCodeBench/118",
              "upstream_id": "BigCodeBench/118",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.4026,
                0.302
              ]
            },
            {
              "id": "BigCodeBench/172",
              "upstream_id": "BigCodeBench/172",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.354,
                0.6676
              ]
            },
            {
              "id": "BigCodeBench/178",
              "upstream_id": "BigCodeBench/178",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.4037,
                0.4044
              ]
            },
            {
              "id": "BigCodeBench/206",
              "upstream_id": "BigCodeBench/206",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3035,
                0.3032
              ]
            },
            {
              "id": "BigCodeBench/229",
              "upstream_id": "BigCodeBench/229",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3023,
                0.3028
              ]
            },
            {
              "id": "BigCodeBench/254",
              "upstream_id": "BigCodeBench/254",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3026,
                0.3038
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
                "tests": 5,
                "failures": 1,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": false
              },
              "execution_seconds": [
                0.3533,
                0.4538
              ]
            },
            {
              "id": "BigCodeBench/263",
              "upstream_id": "BigCodeBench/263",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3535,
                0.3526
              ]
            },
            {
              "id": "BigCodeBench/265",
              "upstream_id": "BigCodeBench/265",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3021,
                0.3021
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
                "tests": 5,
                "failures": 1,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": false
              },
              "execution_seconds": [
                0.3028,
                0.3529
              ]
            },
            {
              "id": "BigCodeBench/268",
              "upstream_id": "BigCodeBench/268",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.4622,
                0.4039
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
                "tests": 5,
                "failures": 2,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": false
              },
              "execution_seconds": [
                0.473,
                0.4048
              ]
            },
            {
              "id": "BigCodeBench/277",
              "upstream_id": "BigCodeBench/277",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3527,
                0.3531
              ]
            },
            {
              "id": "BigCodeBench/279",
              "upstream_id": "BigCodeBench/279",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 7,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.8597,
                0.8572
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
                "tests": 5,
                "failures": 1,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": false
              },
              "execution_seconds": [
                0.3028,
                0.3532
              ]
            },
            {
              "id": "BigCodeBench/283",
              "upstream_id": "BigCodeBench/283",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3528,
                0.3032
              ]
            },
            {
              "id": "BigCodeBench/288",
              "upstream_id": "BigCodeBench/288",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3023,
                0.3536
              ]
            },
            {
              "id": "BigCodeBench/297",
              "upstream_id": "BigCodeBench/297",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3538,
                0.459
              ]
            },
            {
              "id": "BigCodeBench/305",
              "upstream_id": "BigCodeBench/305",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3028,
                0.3532
              ]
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
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3539,
                0.3034
              ]
            },
            {
              "id": "BigCodeBench/327",
              "upstream_id": "BigCodeBench/327",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.4038,
                0.4548
              ]
            },
            {
              "id": "BigCodeBench/329",
              "upstream_id": "BigCodeBench/329",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3538,
                0.4048
              ]
            },
            {
              "id": "BigCodeBench/330",
              "upstream_id": "BigCodeBench/330",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3543,
                0.4052
              ]
            },
            {
              "id": "BigCodeBench/333",
              "upstream_id": "BigCodeBench/333",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.4044,
                0.4053
              ]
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
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 8,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.3568,
                0.4574
              ]
            },
            {
              "id": "BigCodeBench/505",
              "upstream_id": "BigCodeBench/505",
              "source": "https://github.com/bigcode-project/bigcodebench-annotation/releases/tag/v0.1.1",
              "license": "Apache-2.0",
              "difficulty": "upstream_standard",
              "domain": "software_engineering",
              "status": "passed",
              "pass_percent": 100.0,
              "reproducible": true,
              "upstream_test_result": {
                "tests": 5,
                "failures": 0,
                "errors": 0,
                "skipped": 0,
                "expected_failures": 0,
                "unexpected_successes": 0,
                "passed": true
              },
              "execution_seconds": [
                0.4043,
                0.4052
              ]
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
          "pass_percent": 66.0,
          "score_unit": "percent",
          "passed_tasks": 33,
          "total_tasks": 50,
          "by_difficulty": {
            "upstream_hard": {
              "pass_percent": 0.0,
              "total_tasks": 12
            },
            "upstream_standard": {
              "pass_percent": 86.84210526315789,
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "ValueError: operands could not be broadcast together with shapes (2,47) (2,) "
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
              "status": "not_passed",
              "pass_percent": 0.0,
              "reproducible": true,
              "native_test_result": {
                "passed": false,
                "tests": 0,
                "error": "AssertionError: "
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
          "pass_percent": 85.71428571428571,
          "whole_problem_pass_percent": 71.42857142857143,
          "whole_problems": {
            "5": true,
            "9": false,
            "18": true,
            "20": true,
            "24": true,
            "45": false,
            "74": true
          },
          "by_difficulty": {
            "L1": {
              "pass_percent": 66.66666666666667,
              "total_tasks": 3
            },
            "L2": {
              "pass_percent": 100.0,
              "total_tasks": 4
            },
            "L3": {
              "pass_percent": 85.71428571428571,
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
                0.2019,
                0.2535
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
                0.2548,
                0.2548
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
                0.2545,
                0.2554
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
                0.4072,
                0.2546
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
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261019T134331Z_537b7403\\project_versions\\0b84122bb6a840aea98341946b9ab8f8",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 23 / 年 14

```json
{
  "_technology_attempt": "data_pipeline",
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
      "tech_id": "data_pipeline"
    },
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 30.0
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 121.77316227596533,
      "p50": 152.8373939509798,
      "p90": 183.90162562599423
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 130.94784645042296,
      "p50": 162.25279813542002,
      "p90": 193.5577498204171
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 131.5695417496168,
      "p50": 185.79130859652065,
      "p90": 240.0130754434245
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 144.4179162374483,
      "p50": 221.09907428817158,
      "p90": 297.78023233889485
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 25 / 年 15

```json
{
  "_technology_attempt": "energy_dispatch",
  "year": 15
}
```

## 提交 26 / 年 15

```json
{
  "year": 15,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z9",
      "mm": 10.0
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 0,
      "jobs": 20122
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z12",
      "housing": 0,
      "jobs": 20129
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 130.856450641602,
      "p50": 158.461600211381,
      "p90": 186.06674978116
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 134.3960397790191,
      "p50": 165.70099146401617,
      "p90": 197.00594314901323
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 129.57770274870026,
      "p50": 183.7994695956041,
      "p90": 238.02123644250796
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 134.2660287422628,
      "p50": 210.94718679298603,
      "p90": 287.62834484370927
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 27 / 年 16

```json
{
  "_technology_attempt": "energy_dispatch",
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
      "tech_id": "energy_dispatch"
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 30.0
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30349,
      "jobs": 20515
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z12",
      "housing": 30348,
      "jobs": 20522
    }
  ],
  "forecasts": [
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 137.97426613508645,
      "p50": 161.03831378531473,
      "p90": 184.102361435543
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 132.7758202422154,
      "p50": 164.08077192721245,
      "p90": 195.38572361220952
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 117.46515043505298,
      "p50": 171.68691728195682,
      "p90": 225.90868412886067
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 106.41497726335011,
      "p50": 183.09613531407336,
      "p90": 259.7772933647966
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 29 / 年 17

```json
{
  "_technology_attempt": "railway",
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
      "tech_id": "railway"
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 30.0
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30850,
      "jobs": 0
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z12",
      "housing": 30849,
      "jobs": 21040
    }
  ],
  "forecasts": [
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 143.19839747487012,
      "p50": 162.11995973967834,
      "p90": 181.04152200448655
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 128.9009493125746,
      "p50": 160.20590099757166,
      "p90": 191.51085268256872
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 101.19898729540111,
      "p50": 155.42075414230496,
      "p90": 209.6425209892088
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 71.56187580868165,
      "p50": 148.2430338594049,
      "p90": 224.92419191012817
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 31 / 年 18

```json
{
  "_technology_attempt": "urban_rail",
  "year": 18
}
```

## 提交 32 / 年 18

```json
{
  "year": 18,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "urban_rail"
    },
    {
      "type": "power",
      "mw": 56.6
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 144.80570618083738,
      "p50": 162.74075455968182,
      "p90": 180.67580293852626
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 127.42260397624685,
      "p50": 158.7275556612439,
      "p90": 190.03250734624098
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 94.47279156824527,
      "p50": 148.69455841514912,
      "p90": 202.91632526205296
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 56.96390449528367,
      "p50": 133.64506254600693,
      "p90": 210.3262205967302
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 33 / 年 19

```json
{
  "_technology_attempt": "high_speed_rail",
  "year": 19
}
```

## 提交 34 / 年 19

```json
{
  "year": 19,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "high_speed_rail"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM2",
      "coordinates": [
        2.0,
        14.0
      ],
      "road_node_id": "RN0_2"
    }
  ],
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 144.85907374853173,
      "p50": 165.2868398436868,
      "p90": 185.71460593884188
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 135.8557663728559,
      "p50": 167.16071805785296,
      "p90": 198.46566974285003
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 117.62364674636456,
      "p50": 171.8454135932684,
      "p90": 226.06718044017225
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 102.19129884566833,
      "p50": 178.87245689639158,
      "p90": 255.55361494711485
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 35 / 年 20

```json
{
  "_technology_attempt": "load_forecasting",
  "year": 20
}
```

## 提交 36 / 年 20

```json
{
  "year": 20,
  "actions": [
    {
      "type": "build_landmark",
      "landmark_id": "LM1",
      "coordinates": [
        30.0,
        20.0
      ],
      "road_node_id": "RN5_3"
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 10.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 141.0937956789752,
      "p50": 163.1286134391677,
      "p90": 185.16343119936022
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 130.14198767294528,
      "p50": 161.44693935794234,
      "p90": 192.7518910429394
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 103.02098730797513,
      "p50": 157.24275415487898,
      "p90": 211.46452100178283
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 74.25531829956067,
      "p50": 150.93647635028393,
      "p90": 227.6176344010072
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 37 / 年 21

```json
{
  "_technology_attempt": "load_forecasting",
  "year": 21
}
```

## 提交 38 / 年 21

```json
{
  "year": 21,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "load_forecasting"
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 30.0
    }
  ],
  "forecasts": [
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 132.8483178406874,
      "p50": 157.92287543207937,
      "p90": 182.99743302347133
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 122.92210478604954,
      "p50": 154.2270564710466,
      "p90": 185.53200815604367
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 90.76574222156091,
      "p50": 144.98750906846476,
      "p90": 199.2092759153686
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 54.44702991386875,
      "p50": 131.128187964592,
      "p90": 207.80934601531527
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 39 / 年 22

```json
{
  "_technology_attempt": "ac_feasibility",
  "year": 22
}
```

## 提交 40 / 年 22

```json
{
  "year": 22,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "ac_feasibility"
    },
    {
      "type": "power",
      "mw": 24.7
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 30.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 129.92721202614564,
      "p50": 165.17562486804422,
      "p90": 200.4240377099428
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 133.8050481721039,
      "p50": 169.0534610140025,
      "p90": 204.30187385590108
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 124.52628453199432,
      "p50": 178.74805137889817,
      "p90": 232.96981822580202
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 116.60877887551844,
      "p50": 193.2899369262417,
      "p90": 269.97109497696493
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开规则补足装机与排水、按科技优先级尝试一次解锁、维持容量与服务;预测以上一年实际值为基准并按历史漂移外推。"
}
```

## 提交 41 / 年 23

```json
{
  "_technology_attempt": "adaptive_grid",
  "year": 23
}
```

## 提交 42 / 年 23

```json
{
  "year": 23,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "adaptive_grid"
    },
    {
      "type": "build_rail",
      "transfers": [],
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                9.0
              ]
            },
            "properties": {
              "station_id": "RL1_0",
              "name": "站RL1-0",
              "depth_m": 0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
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
              "station_id": "RL1_1",
              "name": "站RL1-1",
              "depth_m": 0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL1_2",
              "name": "站RL1-2",
              "depth_m": 0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                15.0
              ]
            },
            "properties": {
              "station_id": "RL1_3",
              "name": "站RL1-3",
              "depth_m": 0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                17.0
              ]
            },
            "properties": {
              "station_id": "RL1_4",
              "name": "站RL1-4",
              "depth_m": 0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                19.0
              ]
            },
            "properties": {
              "station_id": "RL1_5",
              "name": "站RL1-5",
              "depth_m": 0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                21.0
              ]
            },
            "properties": {
              "station_id": "RL1_6",
              "name": "站RL1-6",
              "depth_m": 0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                23.0
              ]
            },
            "properties": {
              "station_id": "RL1_7",
              "name": "站RL1-7",
              "depth_m": 0,
              "platform_length_m": 120,
              "entrances": 2,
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
                  9.0
                ],
                [
                  10.0,
                  11.0
                ],
                [
                  10.0,
                  13.0
                ],
                [
                  10.0,
                  15.0
                ],
                [
                  10.0,
                  17.0
                ],
                [
                  10.0,
                  19.0
                ],
                [
                  10.0,
                  21.0
                ],
                [
                  10.0,
                  23.0
                ]
              ]
            },
            "properties": {
              "line_id": "RL1",
              "stops": [
                "RL1_0",
                "RL1_1",
                "RL1_2",
                "RL1_3",
                "RL1_4",
                "RL1_5",
                "RL1_6",
                "RL1_7"
              ],
              "structure": "elevated",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 240,
              "fleet": 8,
              "fare_cny": 2
            }
          }
        ]
      }
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 30.0
    }
  ],
  "forecasts": [
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 116.85960783226926,
      "p50": 156.43769604784086,
      "p90": 196.01578426341246
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 114.8492962738201,
      "p50": 154.4273844893917,
      "p90": 194.0054727049633
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 95.17983874636491,
      "p50": 149.40160559326876,
      "p90": 203.6233724401726
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 65.1817791983611,
      "p50": 141.86293724908435,
      "p90": 218.54409529980762
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 43 / 年 24

```json
{
  "_technology_attempt": "aviation",
  "year": 24
}
```

## 提交 44 / 年 24

```json
{
  "year": 24,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "aviation"
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 30.0
    }
  ],
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 121.35300329587425,
      "p50": 162.4703241574341,
      "p90": 203.58764501899395
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 120.79140983441799,
      "p50": 161.90873069597785,
      "p90": 203.0260515575377
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 106.2829801954334,
      "p50": 160.50474704233724,
      "p90": 214.7265138892411
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 81.71761351115303,
      "p50": 158.3987715618763,
      "p90": 235.07992961259953
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 45 / 年 25

```json
{
  "_technology_attempt": "software_foundations",
  "year": 25
}
```

## 提交 46 / 年 25

```json
{
  "year": 25,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "software_foundations"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM3",
      "coordinates": [
        30.0,
        2.0
      ],
      "road_node_id": "RN5_0"
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 30.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 123.88017458571683,
      "p50": 165.32980597964684,
      "p90": 206.77943737357685
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 123.99295856512599,
      "p50": 165.442589959056,
      "p90": 206.89222135298598
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 111.50278306067503,
      "p50": 165.72454990757888,
      "p90": 219.94631675448272
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 89.46633177963996,
      "p50": 166.1474898303632,
      "p90": 242.82864788108645
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 47 / 年 26

```json
{
  "year": 26,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 10.0
    }
  ],
  "forecasts": [
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 111.4932411571374,
      "p50": 154.32142434142284,
      "p90": 197.1496075257083
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 110.89658602360403,
      "p50": 153.72476920788947,
      "p90": 196.55295239217492
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 98.01136452715218,
      "p50": 152.23313137405603,
      "p90": 206.45489822095988
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 73.31451657258266,
      "p50": 149.99567462330592,
      "p90": 226.67683267402919
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 48 / 年 27

```json
{
  "year": 27,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 10.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 115.25458448394463,
      "p50": 157.9368096352811,
      "p90": 200.61903478661756
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 114.43310627367933,
      "p50": 157.1153314250158,
      "p90": 199.79755657635226
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 100.83986905244873,
      "p50": 155.06163589935258,
      "p90": 209.28340274625643
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 75.29993456013447,
      "p50": 151.98109261085773,
      "p90": 228.66225066158097
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 49 / 年 28

```json
{
  "year": 28,
  "actions": [
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 10.0
    }
  ],
  "forecasts": [
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 107.82536335059915,
      "p50": 153.5862894856017,
      "p90": 199.34721562060423
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 100.21953633815359,
      "p50": 145.98046247315614,
      "p90": 191.74138860815867
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 72.74412809513836,
      "p50": 126.96589494204221,
      "p90": 181.18766178894606
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 21.762885594648054,
      "p50": 98.44404364537131,
      "p90": 175.12520169609456
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 50 / 年 29

```json
{
  "year": 29,
  "actions": [],
  "forecasts": [
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 109.40337653681851,
      "p50": 143.84667153451704,
      "p90": 178.28996653221557
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 34,
      "indicator": "commute_p95_min",
      "p10": 107.20965089302732,
      "p50": 141.65294589072585,
      "p90": 176.09624088842438
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 81.94686493434395,
      "p50": 136.1686317812478,
      "p90": 190.39039862815164
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 51.261002566307496,
      "p50": 127.94216061703075,
      "p90": 204.623318667754
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 51 / 年 30

```json
{
  "year": 30,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 31,
      "indicator": "commute_p95_min",
      "p10": 106.72930500421936,
      "p50": 141.9473289451641,
      "p90": 177.16535288610882
    },
    {
      "year": 31,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 31,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 100.34626507913285,
      "p50": 135.56428902007758,
      "p90": 170.7823129610223
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 65.38492236045744,
      "p50": 119.60668920736127,
      "p90": 173.8284560542651
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 18.989131437563557,
      "p50": 95.67028948828681,
      "p90": 172.35144753901005
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 52 / 年 31

```json
{
  "year": 31,
  "actions": [],
  "forecasts": [
    {
      "year": 32,
      "indicator": "commute_p95_min",
      "p10": 101.9005612305601,
      "p50": 138.7635519291185,
      "p90": 175.6265426276769
    },
    {
      "year": 32,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 32,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 92.17945378897358,
      "p50": 129.04244448753198,
      "p90": 165.9054351860904
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 50.517909036661884,
      "p50": 104.73967588356572,
      "p90": 158.96144273046957
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 1.0,
      "p50": 68.28552297761632,
      "p90": 144.96668102833956
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 53 / 年 32

```json
{
  "year": 32,
  "actions": [],
  "forecasts": [
    {
      "year": 33,
      "indicator": "commute_p95_min",
      "p10": 104.90688630326231,
      "p50": 134.7832323215106,
      "p90": 164.65957833975892
    },
    {
      "year": 33,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 33,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 37,
      "indicator": "commute_p95_min",
      "p10": 99.4613552626129,
      "p50": 130.76630694760996,
      "p90": 162.07125863260703
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 66.50222666595448,
      "p50": 120.72399351285833,
      "p90": 174.94576035976218
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 28.97936531000761,
      "p50": 105.66052336073086,
      "p90": 182.34168141145412
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 106.05040883365868,
      "p50": 137.86856441493885,
      "p90": 169.686719996219
    },
    {
      "year": 34,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 34,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 110.73085428887447,
      "p50": 142.54900987015463,
      "p90": 174.3671654514348
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 100.02835666129027,
      "p50": 154.25012350819412,
      "p90": 208.47189035509797
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 95.12063591453007,
      "p50": 171.80179396525332,
      "p90": 248.4829520159766
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 55 / 年 34

```json
{
  "year": 34,
  "actions": [],
  "forecasts": [
    {
      "year": 35,
      "indicator": "commute_p95_min",
      "p10": 105.8474449983111,
      "p50": 137.23043968705096,
      "p90": 168.61343437579083
    },
    {
      "year": 35,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 35,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 106.26757480832792,
      "p50": 137.65056949706778,
      "p90": 169.03356418580765
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 84.47912717520592,
      "p50": 138.70089402210976,
      "p90": 192.9226608690136
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 63.595222758949504,
      "p50": 140.27638080967276,
      "p90": 216.95753886039603
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 56 / 年 35

```json
{
  "year": 35,
  "actions": [],
  "forecasts": [
    {
      "year": 36,
      "indicator": "commute_p95_min",
      "p10": 107.22709079078224,
      "p50": 135.51313956738466,
      "p90": 163.79918834398708
    },
    {
      "year": 36,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 36,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 108.9836595866526,
      "p50": 140.28861127164967,
      "p90": 171.59356295664674
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 98.00552368540838,
      "p50": 152.22729053231222,
      "p90": 206.44905737921607
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 93.45415137258279,
      "p50": 170.13530942330604,
      "p90": 246.8164674740293
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 113.48806980577388,
      "p50": 144.37689008734404,
      "p90": 175.2657103689142
    },
    {
      "year": 37,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 37,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 119.03651294478928,
      "p50": 150.34146462978634,
      "p90": 181.6464163147834
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 111.03113413898825,
      "p50": 165.2529009858921,
      "p90": 219.47466783279594
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 110.93889746932744,
      "p50": 187.6200555200507,
      "p90": 264.30121357077394
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 58 / 年 37

```json
{
  "year": 37,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30056,
      "jobs": 0
    }
  ],
  "forecasts": [
    {
      "year": 38,
      "indicator": "commute_p95_min",
      "p10": 112.23181997291492,
      "p50": 143.3685058517142,
      "p90": 174.50519173051345
    },
    {
      "year": 38,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 38,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 115.99862541578696,
      "p50": 147.30357710078403,
      "p90": 178.6085287857811
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 102.91948837655477,
      "p50": 157.14125522345861,
      "p90": 211.36302207036246
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 95.2166143567472,
      "p50": 171.89777240747046,
      "p90": 248.57893045819372
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 59 / 年 38

```json
{
  "year": 38,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30114,
      "jobs": 0
    }
  ],
  "forecasts": [
    {
      "year": 39,
      "indicator": "commute_p95_min",
      "p10": 114.68239258608764,
      "p50": 144.32795002846117,
      "p90": 173.9735074708347
    },
    {
      "year": 39,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 39,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 113.61773595370963,
      "p50": 144.9226876387067,
      "p90": 176.22763932370376
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 92.18776481741662,
      "p50": 146.40953166432047,
      "p90": 200.63129851122432
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 71.95863965201788,
      "p50": 148.63979770274113,
      "p90": 225.32095575346437
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 60 / 年 39

```json
{
  "year": 39,
  "actions": [
    {
      "type": "build_rail",
      "transfers": [],
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                10.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL2_0",
              "name": "站RL2-0",
              "depth_m": 25.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                12.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL2_1",
              "name": "站RL2-1",
              "depth_m": 25.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                14.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL2_2",
              "name": "站RL2-2",
              "depth_m": 25.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                16.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL2_3",
              "name": "站RL2-3",
              "depth_m": 25.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                18.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL2_4",
              "name": "站RL2-4",
              "depth_m": 25.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                20.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL2_5",
              "name": "站RL2-5",
              "depth_m": 25.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                22.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL2_6",
              "name": "站RL2-6",
              "depth_m": 25.0,
              "platform_length_m": 120,
              "entrances": 2,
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
                  13.0
                ],
                [
                  12.0,
                  13.0
                ],
                [
                  14.0,
                  13.0
                ],
                [
                  16.0,
                  13.0
                ],
                [
                  18.0,
                  13.0
                ],
                [
                  20.0,
                  13.0
                ],
                [
                  22.0,
                  13.0
                ]
              ]
            },
            "properties": {
              "line_id": "RL2",
              "stops": [
                "RL2_0",
                "RL2_1",
                "RL2_2",
                "RL2_3",
                "RL2_4",
                "RL2_5",
                "RL2_6"
              ],
              "structure": "underground",
              "depth_m": 25.0,
              "cars": 6,
              "headway_s": 240,
              "fleet": 8,
              "fare_cny": 2
            }
          }
        ]
      }
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 40,
      "indicator": "commute_p95_min",
      "p10": 121.66099067312743,
      "p50": 155.30547338230872,
      "p90": 188.94995609149
    },
    {
      "year": 40,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 40,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 123.83754541990106,
      "p50": 157.48202812908235,
      "p90": 191.12651083826364
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 108.70164814911254,
      "p50": 162.9234149960164,
      "p90": 217.14518184292024
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 94.40433724569424,
      "p50": 171.0854952964175,
      "p90": 247.76665334714073
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 61 / 年 40

```json
{
  "year": 40,
  "actions": [
    {
      "type": "build_rail",
      "transfers": [],
      "stations": {
        "type": "FeatureCollection",
        "features": [
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                22.0,
                7.0
              ]
            },
            "properties": {
              "station_id": "RL3_0",
              "name": "站RL3-0",
              "depth_m": 0.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                22.0,
                9.0
              ]
            },
            "properties": {
              "station_id": "RL3_1",
              "name": "站RL3-1",
              "depth_m": 0.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                22.0,
                11.0
              ]
            },
            "properties": {
              "station_id": "RL3_2",
              "name": "站RL3-2",
              "depth_m": 0.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                22.0,
                13.0
              ]
            },
            "properties": {
              "station_id": "RL3_3",
              "name": "站RL3-3",
              "depth_m": 0.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                22.0,
                15.0
              ]
            },
            "properties": {
              "station_id": "RL3_4",
              "name": "站RL3-4",
              "depth_m": 0.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                22.0,
                17.0
              ]
            },
            "properties": {
              "station_id": "RL3_5",
              "name": "站RL3-5",
              "depth_m": 0.0,
              "platform_length_m": 120,
              "entrances": 2,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                22.0,
                19.0
              ]
            },
            "properties": {
              "station_id": "RL3_6",
              "name": "站RL3-6",
              "depth_m": 0.0,
              "platform_length_m": 120,
              "entrances": 2,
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
                  22.0,
                  7.0
                ],
                [
                  22.0,
                  9.0
                ],
                [
                  22.0,
                  11.0
                ],
                [
                  22.0,
                  13.0
                ],
                [
                  22.0,
                  15.0
                ],
                [
                  22.0,
                  17.0
                ],
                [
                  22.0,
                  19.0
                ]
              ]
            },
            "properties": {
              "line_id": "RL3",
              "stops": [
                "RL3_0",
                "RL3_1",
                "RL3_2",
                "RL3_3",
                "RL3_4",
                "RL3_5",
                "RL3_6"
              ],
              "structure": "elevated",
              "depth_m": 0.0,
              "cars": 6,
              "headway_s": 240,
              "fleet": 8,
              "fare_cny": 2
            }
          }
        ]
      }
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 41,
      "indicator": "commute_p95_min",
      "p10": 119.54316351598456,
      "p50": 153.70458717676954,
      "p90": 187.8660108375545
    },
    {
      "year": 41,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 41,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 119.50709869859185,
      "p50": 153.66852235937682,
      "p90": 187.8299460201618
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 99.3565934689912,
      "p50": 153.57836031589505,
      "p90": 207.8001271627989
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 76.76195919994912,
      "p50": 153.44311725067237,
      "p90": 230.12427530139564
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 62 / 年 41

```json
{
  "year": 41,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z6",
      "housing": 30095,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 42,
      "indicator": "commute_p95_min",
      "p10": 112.38935816841362,
      "p50": 145.54987755753496,
      "p90": 178.7103969466563
    },
    {
      "year": 42,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 42,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 112.89093020115632,
      "p50": 146.05144959027766,
      "p90": 179.211968979399
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 93.0836128252306,
      "p50": 147.30537967213445,
      "p90": 201.5271465190383
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 72.5051167441964,
      "p50": 149.18627479491965,
      "p90": 225.8674328456429
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 63 / 年 42

```json
{
  "year": 42,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z6",
      "housing": 30485,
      "jobs": 20203
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 43,
      "indicator": "commute_p95_min",
      "p10": 119.30586778600139,
      "p50": 149.7827797451773,
      "p90": 180.2596917043532
    },
    {
      "year": 43,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 43,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 47,
      "indicator": "commute_p95_min",
      "p10": 116.63552463930543,
      "p50": 147.9404763243025,
      "p90": 179.24542800929956
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 89.1129509252116,
      "p50": 143.33471777211545,
      "p90": 197.5564846190193
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 59.74492189311162,
      "p50": 136.42607994383488,
      "p90": 213.10723799455815
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 64 / 年 43

```json
{
  "year": 43,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z13",
      "housing": 30145,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 44,
      "indicator": "commute_p95_min",
      "p10": 121.07418834298454,
      "p50": 151.90625661423317,
      "p90": 182.7383248854818
    },
    {
      "year": 44,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 44,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 48,
      "indicator": "commute_p95_min",
      "p10": 119.50221056160566,
      "p50": 150.80716224660273,
      "p90": 182.1121139315998
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 93.83765948062279,
      "p50": 148.05942632752664,
      "p90": 202.28119317443048
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 67.25666439818927,
      "p50": 143.93782244891253,
      "p90": 220.61898049963577
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 65 / 年 44

```json
{
  "year": 44,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z13",
      "housing": 30497,
      "jobs": 20240
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 45,
      "indicator": "commute_p95_min",
      "p10": 115.4992999749861,
      "p50": 145.29062118288152,
      "p90": 175.08194239077693
    },
    {
      "year": 45,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 45,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 49,
      "indicator": "commute_p95_min",
      "p10": 113.50297414621244,
      "p50": 144.8079258312095,
      "p90": 176.11287751620657
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 89.3794206051256,
      "p50": 143.60118745202945,
      "p90": 197.8229542989333
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 65.10992183253613,
      "p50": 141.79107988325939,
      "p90": 218.47223793398263
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 66 / 年 45

```json
{
  "year": 45,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z17",
      "housing": 30210,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 46,
      "indicator": "commute_p95_min",
      "p10": 112.30206895775196,
      "p50": 143.18419888071182,
      "p90": 174.0663288036717
    },
    {
      "year": 46,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 46,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 50,
      "indicator": "commute_p95_min",
      "p10": 107.6728854322622,
      "p50": 138.97783711725927,
      "p90": 170.28278880225633
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 74.24016586172411,
      "p50": 128.46193270862796,
      "p90": 182.6836995555318
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 36.006918044957715,
      "p50": 112.68807609568097,
      "p90": 189.3692341464042
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 111.64486418868006,
      "p50": 142.56442272850077,
      "p90": 173.4839812683215
    },
    {
      "year": 47,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 47,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 51,
      "indicator": "commute_p95_min",
      "p10": 104.85202433643389,
      "p50": 136.15697602143095,
      "p90": 167.461927706428
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 65.91659240685254,
      "p50": 120.13835925375639,
      "p90": 174.36012610066024
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 19.429276051521313,
      "p50": 96.11043410224457,
      "p90": 172.79159215296784
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 118.66530903996471,
      "p50": 140.5655528814355,
      "p90": 162.4657967229063
    },
    {
      "year": 48,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 48,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 52,
      "indicator": "commute_p95_min",
      "p10": 118.20487310643762,
      "p50": 140.5655528814355,
      "p90": 162.9262326564334
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 101.83571941936134,
      "p50": 140.5655528814355,
      "p90": 179.29538634350968
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 85.79329713091889,
      "p50": 140.5655528814355,
      "p90": 195.33780863195213
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 119.22296371255113,
      "p50": 141.02789512218573,
      "p90": 162.8328265318203
    },
    {
      "year": 49,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 49,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 118.66721534718783,
      "p50": 141.02789512218573,
      "p90": 163.38857489718362
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 102.29806166011156,
      "p50": 141.02789512218573,
      "p90": 179.7577285842599
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 86.2556393716691,
      "p50": 141.02789512218573,
      "p90": 195.80015087270235
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 116.51999672139033,
      "p50": 131.5138078870595,
      "p90": 146.50761905272867
    },
    {
      "year": 50,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 50,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 109.15312811206161,
      "p50": 131.5138078870595,
      "p90": 153.8744876620574
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 92.78397442498533,
      "p50": 131.5138078870595,
      "p90": 170.24364134913367
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 76.74155213654288,
      "p50": 131.5138078870595,
      "p90": 186.28606363757612
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 114.39250154105395,
      "p50": 129.57468971055454,
      "p90": 144.75687788005513
    },
    {
      "year": 51,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 51,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 55,
      "indicator": "commute_p95_min",
      "p10": 107.21400993555665,
      "p50": 129.57468971055454,
      "p90": 151.93536948555243
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 90.84485624848037,
      "p50": 129.57468971055454,
      "p90": 168.3045231726287
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 74.80243396003792,
      "p50": 129.57468971055454,
      "p90": 184.34694546107116
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 116.03619962571366,
      "p50": 130.90633544033545,
      "p90": 145.77647125495724
    },
    {
      "year": 52,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 52,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 56,
      "indicator": "commute_p95_min",
      "p10": 108.54565566533756,
      "p50": 130.90633544033545,
      "p90": 153.26701521533334
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 92.17650197826129,
      "p50": 130.90633544033545,
      "p90": 169.63616890240962
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 76.13407968981883,
      "p50": 130.90633544033545,
      "p90": 185.67859119085207
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 73 / 年 52

```json
{
  "year": 52,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z17",
      "housing": 0,
      "jobs": 20222
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 53,
      "indicator": "commute_p95_min",
      "p10": 116.14904649698099,
      "p50": 130.23214331573493,
      "p90": 144.31524013448887
    },
    {
      "year": 53,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 53,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 57,
      "indicator": "commute_p95_min",
      "p10": 107.87146354073704,
      "p50": 130.23214331573493,
      "p90": 152.59282309073282
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 91.50230985366076,
      "p50": 130.23214331573493,
      "p90": 168.9619767778091
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 75.45988756521831,
      "p50": 130.23214331573493,
      "p90": 185.00439906625155
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 74 / 年 53

```json
{
  "year": 53,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z17",
      "housing": 0,
      "jobs": 20315
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 54,
      "indicator": "commute_p95_min",
      "p10": 113.61306559773827,
      "p50": 124.82330075907528,
      "p90": 136.0335359204123
    },
    {
      "year": 54,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 54,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 58,
      "indicator": "commute_p95_min",
      "p10": 102.46262098407738,
      "p50": 124.82330075907528,
      "p90": 147.18398053407319
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 86.09346729700111,
      "p50": 124.82330075907528,
      "p90": 163.55313422114943
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 70.05104500855867,
      "p50": 124.82330075907528,
      "p90": 179.5955565095919
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 112.21092716265947,
      "p50": 123.76799334962081,
      "p90": 135.32505953658216
    },
    {
      "year": 55,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 55,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 101.40731357462292,
      "p50": 123.76799334962081,
      "p90": 146.1286731246187
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 85.03815988754664,
      "p50": 123.76799334962081,
      "p90": 162.49782681169498
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 68.99573759910419,
      "p50": 123.76799334962081,
      "p90": 178.54024910013743
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 112.38261869297551,
      "p50": 123.91371451035104,
      "p90": 135.44481032772657
    },
    {
      "year": 56,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 56,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 101.55303473535315,
      "p50": 123.91371451035104,
      "p90": 146.27439428534893
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 85.18388104827687,
      "p50": 123.91371451035104,
      "p90": 162.6435479724252
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 69.14145875983442,
      "p50": 123.91371451035104,
      "p90": 178.68597026086766
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 110.93180376780707,
      "p50": 122.31893417347574,
      "p90": 133.70606457914442
    },
    {
      "year": 57,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 57,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 61,
      "indicator": "commute_p95_min",
      "p10": 99.95825439847783,
      "p50": 122.31893417347574,
      "p90": 144.67961394847364
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 83.58910071140157,
      "p50": 122.31893417347574,
      "p90": 161.0487676355499
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 67.54667842295913,
      "p50": 122.31893417347574,
      "p90": 177.09118992399235
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 112.07570939993637,
      "p50": 124.03523305752057,
      "p90": 135.99475671510476
    },
    {
      "year": 58,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 58,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 62,
      "indicator": "commute_p95_min",
      "p10": 101.67455328252268,
      "p50": 124.03523305752057,
      "p90": 146.39591283251846
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 85.3053995954464,
      "p50": 124.03523305752057,
      "p90": 162.76506651959474
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 69.26297730700395,
      "p50": 124.03523305752057,
      "p90": 178.8074888080372
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 79 / 年 58

```json
{
  "year": 58,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30215,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 59,
      "indicator": "commute_p95_min",
      "p10": 108.98465138968898,
      "p50": 120.9867554907556,
      "p90": 132.9888595918222
    },
    {
      "year": 59,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 59,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 63,
      "indicator": "commute_p95_min",
      "p10": 98.62607571575771,
      "p50": 120.9867554907556,
      "p90": 143.3474352657535
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 82.25692202868143,
      "p50": 120.9867554907556,
      "p90": 159.71658895282977
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 66.21449974023898,
      "p50": 120.9867554907556,
      "p90": 175.75901124127222
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 80 / 年 59

```json
{
  "year": 59,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30569,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 60,
      "indicator": "commute_p95_min",
      "p10": 112.55207068470406,
      "p50": 124.39117922126839,
      "p90": 136.2302877578327
    },
    {
      "year": 60,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 60,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 64,
      "indicator": "commute_p95_min",
      "p10": 102.03049944627048,
      "p50": 124.39117922126839,
      "p90": 146.7518589962663
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 85.66134575919422,
      "p50": 124.39117922126839,
      "p90": 163.12101268334254
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 69.61892347075178,
      "p50": 124.39117922126839,
      "p90": 179.163434971785
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 112.72924080390197,
      "p50": 124.52482949988071,
      "p90": 136.32041819585945
    },
    {
      "year": 61,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 61,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 65,
      "indicator": "commute_p95_min",
      "p10": 102.1641497248828,
      "p50": 124.52482949988071,
      "p90": 146.88550927487861
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 85.79499603780654,
      "p50": 124.52482949988071,
      "p90": 163.25466296195486
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 69.7525737493641,
      "p50": 124.52482949988071,
      "p90": 179.29708525039732
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 112.66262196919166,
      "p50": 124.38869623243173,
      "p90": 136.1147704956718
    },
    {
      "year": 62,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 62,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 102.02801645743384,
      "p50": 124.38869623243173,
      "p90": 146.74937600742962
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 85.65886277035756,
      "p50": 124.38869623243173,
      "p90": 163.1185296945059
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 69.6164404819151,
      "p50": 124.38869623243173,
      "p90": 179.16095198294835
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 113.0893380182304,
      "p50": 123.21312724350514,
      "p90": 133.3369164687799
    },
    {
      "year": 63,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 63,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 67,
      "indicator": "commute_p95_min",
      "p10": 100.85244746850725,
      "p50": 123.21312724350514,
      "p90": 145.57380701850303
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 84.48329378143097,
      "p50": 123.21312724350514,
      "p90": 161.9429607055793
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 68.44087149298852,
      "p50": 123.21312724350514,
      "p90": 177.98538299402176
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 115.09294588554594,
      "p50": 125.09294588554594,
      "p90": 135.09294588554593
    },
    {
      "year": 64,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 64,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 68,
      "indicator": "commute_p95_min",
      "p10": 102.73226611054804,
      "p50": 125.09294588554594,
      "p90": 147.45362566054385
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 86.36311242347178,
      "p50": 125.09294588554594,
      "p90": 163.8227793476201
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 70.32069013502934,
      "p50": 125.09294588554594,
      "p90": 179.86520163606255
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 114.62642134302772,
      "p50": 124.62642134302772,
      "p90": 134.62642134302772
    },
    {
      "year": 65,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 65,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 69,
      "indicator": "commute_p95_min",
      "p10": 102.26574156802982,
      "p50": 124.62642134302772,
      "p90": 146.9871011180256
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 85.89658788095355,
      "p50": 124.62642134302772,
      "p90": 163.35625480510188
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 69.8541655925111,
      "p50": 124.62642134302772,
      "p90": 179.39867709354434
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 86 / 年 65

```json
{
  "year": 65,
  "actions": [
    {
      "type": "power",
      "mw": 41.0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 66,
      "indicator": "commute_p95_min",
      "p10": 114.84336375554855,
      "p50": 124.84336375554855,
      "p90": 134.84336375554855
    },
    {
      "year": 66,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 66,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 102.48268398055066,
      "p50": 124.84336375554855,
      "p90": 147.20404353054644
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 86.11353029347438,
      "p50": 124.84336375554855,
      "p90": 163.57319721762272
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 70.07110800503193,
      "p50": 124.84336375554855,
      "p90": 179.61561950606517
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 116.33113446885727,
      "p50": 126.33113446885727,
      "p90": 136.33113446885727
    },
    {
      "year": 67,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 67,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 103.97045469385938,
      "p50": 126.33113446885727,
      "p90": 148.69181424385516
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 87.6013010067831,
      "p50": 126.33113446885727,
      "p90": 165.06096793093144
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 71.55887871834065,
      "p50": 126.33113446885727,
      "p90": 181.1033902193739
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 115.74844923502789,
      "p50": 125.74844923502789,
      "p90": 135.7484492350279
    },
    {
      "year": 68,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 68,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 103.38776946003,
      "p50": 125.74844923502789,
      "p90": 148.10912901002578
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 87.01861577295372,
      "p50": 125.74844923502789,
      "p90": 164.47828269710206
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 70.97619348451127,
      "p50": 125.74844923502789,
      "p90": 180.5207049855445
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 115.93906560838165,
      "p50": 125.93906560838165,
      "p90": 135.93906560838167
    },
    {
      "year": 69,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 69,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 103.57838583338375,
      "p50": 125.93906560838165,
      "p90": 148.29974538337956
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 87.20923214630749,
      "p50": 125.93906560838165,
      "p90": 164.66889907045584
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 71.16680985786505,
      "p50": 125.93906560838165,
      "p90": 180.71132135889826
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 90 / 年 69

```json
{
  "year": 69,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30122,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 70,
      "indicator": "commute_p95_min",
      "p10": 113.69384659079476,
      "p50": 123.69384659079476,
      "p90": 133.69384659079475
    },
    {
      "year": 70,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 70,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 74,
      "indicator": "commute_p95_min",
      "p10": 101.33316681579686,
      "p50": 123.69384659079476,
      "p90": 146.05452636579267
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 84.9640131287206,
      "p50": 123.69384659079476,
      "p90": 162.42368005286892
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 68.92159084027816,
      "p50": 123.69384659079476,
      "p90": 178.46610234131137
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 91 / 年 70

```json
{
  "year": 70,
  "actions": [
    {
      "type": "power",
      "mw": 26.7
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30539,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 71,
      "indicator": "commute_p95_min",
      "p10": 114.57729367380084,
      "p50": 124.57729367380084,
      "p90": 134.57729367380085
    },
    {
      "year": 71,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 71,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 102.21661389880293,
      "p50": 124.57729367380084,
      "p90": 146.93797344879874
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 85.84746021172667,
      "p50": 124.57729367380084,
      "p90": 163.30712713587502
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 69.80503792328423,
      "p50": 124.57729367380084,
      "p90": 179.34954942431744
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 1800.0
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 92 / 年 71

```json
{
  "year": 71,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 72,
      "indicator": "commute_p95_min",
      "p10": 115.42225249707376,
      "p50": 126.93831803450598,
      "p90": 138.45438357193822
    },
    {
      "year": 72,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 72,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 104.57763825950809,
      "p50": 126.93831803450598,
      "p90": 149.29899780950387
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 88.20848457243181,
      "p50": 126.93831803450598,
      "p90": 165.66815149658015
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 93 / 年 72

```json
{
  "year": 72,
  "actions": [
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 73,
      "indicator": "commute_p95_min",
      "p10": 113.2073516223037,
      "p50": 124.77739995621376,
      "p90": 136.3474482901238
    },
    {
      "year": 73,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 73,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 77,
      "indicator": "commute_p95_min",
      "p10": 102.41672018121585,
      "p50": 124.77739995621376,
      "p90": 147.13807973121166
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 86.04756649413959,
      "p50": 124.77739995621376,
      "p90": 163.5072334182879
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 113.48450395232658,
      "p50": 127.23840503241395,
      "p90": 140.99230611250132
    },
    {
      "year": 74,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 74,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 78,
      "indicator": "commute_p95_min",
      "p10": 104.87772525741605,
      "p50": 127.23840503241395,
      "p90": 149.59908480741186
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 88.50857157033978,
      "p50": 127.23840503241395,
      "p90": 165.9682384944881
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 95 / 年 74

```json
{
  "year": 74,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z12",
      "housing": 30028,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 75,
      "indicator": "commute_p95_min",
      "p10": 114.93254759186215,
      "p50": 128.02415799116474,
      "p90": 141.11576839046734
    },
    {
      "year": 75,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 75,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 79,
      "indicator": "commute_p95_min",
      "p10": 105.66347821616685,
      "p50": 128.02415799116474,
      "p90": 150.38483776616263
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 89.29432452909057,
      "p50": 128.02415799116474,
      "p90": 166.7539914532389
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 96 / 年 75

```json
{
  "year": 75,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z12",
      "housing": 30390,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 76,
      "indicator": "commute_p95_min",
      "p10": 116.26660043514715,
      "p50": 129.83099963258894,
      "p90": 143.39539883003073
    },
    {
      "year": 76,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 76,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 80,
      "indicator": "commute_p95_min",
      "p10": 107.47031985759105,
      "p50": 129.83099963258894,
      "p90": 152.19167940758683
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 91.10116617051477,
      "p50": 129.83099963258894,
      "p90": 168.5608330946631
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 117.06849385949485,
      "p50": 131.84440596466143,
      "p90": 146.62031806982802
    },
    {
      "year": 77,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 77,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 81,
      "indicator": "commute_p95_min",
      "p10": 109.48372618966354,
      "p50": 131.84440596466143,
      "p90": 154.20508573965932
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 93.11457250258727,
      "p50": 131.84440596466143,
      "p90": 170.5742394267356
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 117.19610176455946,
      "p50": 131.96828572314007,
      "p90": 146.7404696817207
    },
    {
      "year": 78,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 78,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 82,
      "indicator": "commute_p95_min",
      "p10": 109.60760594814218,
      "p50": 131.96828572314007,
      "p90": 154.32896549813796
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 93.2384522610659,
      "p50": 131.96828572314007,
      "p90": 170.69811918521424
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 118.45370721050112,
      "p50": 132.55533987204936,
      "p90": 146.6569725335976
    },
    {
      "year": 79,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 79,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 110.19466009705147,
      "p50": 132.55533987204936,
      "p90": 154.91601964704725
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 93.82550640997519,
      "p50": 132.55533987204936,
      "p90": 171.28517333412353
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 118.14322873270075,
      "p50": 132.39652870261392,
      "p90": 146.6498286725271
    },
    {
      "year": 80,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 80,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 110.03584892761603,
      "p50": 132.39652870261392,
      "p90": 154.7572084776118
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 93.66669524053975,
      "p50": 132.39652870261392,
      "p90": 171.1263621646881
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 119.1090282950685,
      "p50": 133.45789174707733,
      "p90": 147.80675519908615
    },
    {
      "year": 81,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 81,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 111.09721197207944,
      "p50": 133.45789174707733,
      "p90": 155.81857152207522
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 94.72805828500316,
      "p50": 133.45789174707733,
      "p90": 172.1877252091515
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 115.57274236407571,
      "p50": 129.29482288857167,
      "p90": 143.01690341306764
    },
    {
      "year": 82,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 82,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 106.93414311357378,
      "p50": 129.29482288857167,
      "p90": 151.65550266356956
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 90.5649894264975,
      "p50": 129.29482288857167,
      "p90": 168.02465635064584
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 103 / 年 82

```json
{
  "year": 82,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30102,
      "jobs": 20074
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 83,
      "indicator": "commute_p95_min",
      "p10": 117.98074823443062,
      "p50": 130.98663514324477,
      "p90": 143.99252205205892
    },
    {
      "year": 83,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 83,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 108.62595536824688,
      "p50": 130.98663514324477,
      "p90": 153.34731491824266
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 92.2568016811706,
      "p50": 130.98663514324477,
      "p90": 169.71646860531894
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 104 / 年 83

```json
{
  "year": 83,
  "actions": [
    {
      "type": "power",
      "mw": 50.5
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30641,
      "jobs": 20624
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 84,
      "indicator": "commute_p95_min",
      "p10": 118.08127710973027,
      "p50": 130.09496162405298,
      "p90": 142.10864613837572
    },
    {
      "year": 84,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 84,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 88,
      "indicator": "commute_p95_min",
      "p10": 107.7342818490551,
      "p50": 130.09496162405298,
      "p90": 152.45564139905088
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 91.36512816197882,
      "p50": 130.09496162405298,
      "p90": 168.82479508612715
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 105 / 年 84

```json
{
  "year": 84,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z6",
      "housing": 0,
      "jobs": 20412
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 85,
      "indicator": "commute_p95_min",
      "p10": 120.8820847709396,
      "p50": 133.12476866021245,
      "p90": 145.3674525494853
    },
    {
      "year": 85,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 85,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 110.76408888521456,
      "p50": 133.12476866021245,
      "p90": 155.48544843521034
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 94.39493519813828,
      "p50": 133.12476866021245,
      "p90": 171.85460212228662
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 106 / 年 85

```json
{
  "year": 85,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z6",
      "housing": 0,
      "jobs": 20373
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 86,
      "indicator": "commute_p95_min",
      "p10": 120.35366366655725,
      "p50": 135.65979860863646,
      "p90": 150.96593355071568
    },
    {
      "year": 86,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 86,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 113.29911883363857,
      "p50": 135.65979860863646,
      "p90": 158.02047838363436
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 96.9299651465623,
      "p50": 135.65979860863646,
      "p90": 174.38963207071063
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 900.0
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 107 / 年 86

```json
{
  "year": 86,
  "actions": [
    {
      "type": "power",
      "mw": 28.2
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z6",
      "housing": 0,
      "jobs": 20561
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 87,
      "indicator": "commute_p95_min",
      "p10": 116.64493989175975,
      "p50": 141.2584208870337,
      "p90": 165.87190188230767
    },
    {
      "year": 87,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 87,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 116.64493989175975,
      "p50": 141.2584208870337,
      "p90": 165.87190188230767
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 119.42838476315586,
      "p50": 144.82066941950262,
      "p90": 170.21295407584938
    },
    {
      "year": 88,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 88,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 119.42838476315586,
      "p50": 144.82066941950262,
      "p90": 170.21295407584938
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 109 / 年 88

```json
{
  "year": 88,
  "actions": [
    {
      "type": "power",
      "mw": 50.9
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 89,
      "indicator": "commute_p95_min",
      "p10": 122.11062401463565,
      "p50": 146.34986942357835,
      "p90": 170.58911483252106
    },
    {
      "year": 89,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 89,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 122.11062401463565,
      "p50": 146.34986942357835,
      "p90": 170.58911483252106
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 110 / 年 89

```json
{
  "year": 89,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z6",
      "housing": 30351,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 90,
      "indicator": "commute_p95_min",
      "p10": 128.42958355824874,
      "p50": 150.97650029972078,
      "p90": 173.52341704119283
    },
    {
      "year": 90,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 90,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 128.42958355824874,
      "p50": 150.97650029972078,
      "p90": 173.52341704119283
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 111 / 年 90

```json
{
  "year": 90,
  "actions": [
    {
      "type": "power",
      "mw": 63.3
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30361,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 91,
      "indicator": "commute_p95_min",
      "p10": 127.69695681364226,
      "p50": 150.4809031116517,
      "p90": 173.26484940966117
    },
    {
      "year": 91,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 91,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 127.69695681364226,
      "p50": 150.4809031116517,
      "p90": 173.26484940966117
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 112 / 年 91

```json
{
  "year": 91,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30655,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 92,
      "indicator": "commute_p95_min",
      "p10": 135.86847049814043,
      "p50": 156.11745903886055,
      "p90": 176.36644757958067
    },
    {
      "year": 92,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 92,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 96,
      "indicator": "commute_p95_min",
      "p10": 133.75677926386265,
      "p50": 156.11745903886055,
      "p90": 178.47813881385844
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 113 / 年 92

```json
{
  "year": 92,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30374,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 93,
      "indicator": "commute_p95_min",
      "p10": 140.36661269700724,
      "p50": 164.28367486908863,
      "p90": 188.20073704117002
    },
    {
      "year": 93,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 93,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 97,
      "indicator": "commute_p95_min",
      "p10": 140.36661269700724,
      "p50": 164.28367486908863,
      "p90": 188.20073704117002
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 114 / 年 93

```json
{
  "year": 93,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30737,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 94,
      "indicator": "commute_p95_min",
      "p10": 143.42985832884176,
      "p50": 166.5030779941665,
      "p90": 189.57629765949122
    },
    {
      "year": 94,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 94,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 98,
      "indicator": "commute_p95_min",
      "p10": 143.42985832884176,
      "p50": 166.5030779941665,
      "p90": 189.57629765949122
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```

## 提交 115 / 年 94

```json
{
  "year": 94,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 30159,
      "jobs": 0
    },
    {
      "type": "maintain"
    }
  ],
  "forecasts": [
    {
      "year": 95,
      "indicator": "commute_p95_min",
      "p10": 141.30053208745178,
      "p50": 165.33378733769626,
      "p90": 189.36704258794074
    },
    {
      "year": 95,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 95,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 99,
      "indicator": "commute_p95_min",
      "p10": 141.30053208745178,
      "p50": 165.33378733769626,
      "p90": 189.36704258794074
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 142.7404187020783,
      "p50": 168.1819878787947,
      "p90": 193.6235570555111
    },
    {
      "year": 96,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 96,
      "indicator": "flood_event",
      "probability": 0.165
    },
    {
      "year": 100,
      "indicator": "commute_p95_min",
      "p10": 142.7404187020783,
      "p50": 168.1819878787947,
      "p90": 193.6235570555111
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 447.21359549995793
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 142.24014870537846,
      "p50": 169.47821209675288,
      "p90": 196.7162754881273
    },
    {
      "year": 97,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 97,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 141.6816736633827,
      "p50": 168.980607586494,
      "p90": 196.27954150960528
    },
    {
      "year": 98,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 98,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 149.63015381811698,
      "p50": 179.57504756418479,
      "p90": 209.5199413102526
    },
    {
      "year": 99,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 99,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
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
      "p10": 152.49409803170334,
      "p50": 181.94247744195627,
      "p90": 211.3908568522092
    },
    {
      "year": 100,
      "indicator": "debt",
      "p10": 0.0,
      "p50": 0.0,
      "p90": 200.0
    },
    {
      "year": 100,
      "indicator": "flood_event",
      "probability": 0.165
    }
  ],
  "advance": true,
  "rationale": "年度自动决策:按公开的施工队与重型设备预算优先安排高价值工程(地铁/地标),再补装机、容量与排水;科技解锁按前置已满足的优先级每年一次;预测用近 8 期实际值的均值加阻尼趋势,区间按局部波动率校准。"
}
```