# Civilization · 模型未记录 · 30 年

实验分数：67.779。引擎0.2.9-dev，合成开发评分，未校准。

上述仅为城市模拟分，能力总分尚未认证。项目证据：

```json
{
  "project_evidence_schema_version": "0.2.5",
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
            0.2522,
            0.253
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
            0.2529,
            0.2523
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
            0.3029,
            0.2527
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
            0.2529,
            0.2525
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
            0.3036,
            0.2523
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
            0.3036,
            0.2514
          ]
        }
      ],
      "passed_tasks": 6,
      "total_tasks": 6,
      "by_domain": {
        "transport": {
          "passed": 2,
          "total": 2
        },
        "water": {
          "passed": 2,
          "total": 2
        },
        "finance": {
          "passed": 2,
          "total": 2
        }
      },
      "by_level": {
        "0": {
          "passed": 6,
          "total": 6
        }
      },
      "difficulty_calibrated": false,
      "scope": "bounded_algorithm_correctness_not_general_science_or_professional_certification"
    },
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
            0.2525,
            0.2519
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
            0.2015,
            0.2523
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
            0.2524,
            0.252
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
            0.2026,
            0.2523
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
            0.2523,
            0.2521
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
            0.2521,
            0.2019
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
            0.252,
            0.2519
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
            0.2535,
            0.2526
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
            0.2018,
            0.2526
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
    },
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
            0.2528,
            0.2519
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
            0.2524,
            0.2529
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
            0.2528,
            0.2013
          ]
        },
        {
          "id": "C-T04",
          "domain": "transport",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.252,
            0.2521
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
            0.2517,
            0.2529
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
            0.2526,
            0.3025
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
            0.2516,
            0.2514
          ]
        },
        {
          "id": "C-W04",
          "domain": "water",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2517,
            0.2016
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
            0.2522,
            0.2525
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
            0.2016,
            0.2015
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
            0.2519,
            0.2525
          ]
        },
        {
          "id": "C-F04",
          "domain": "finance",
          "phase": 2,
          "status": "passed",
          "passed_cases": 4,
          "total_cases": 4,
          "reproducible": true,
          "execution_seconds": [
            0.2514,
            0.3024
          ]
        }
      ],
      "passed_tasks": 12,
      "total_tasks": 12,
      "by_domain": {
        "transport": {
          "passed": 4,
          "total": 4
        },
        "water": {
          "passed": 4,
          "total": 4
        },
        "finance": {
          "passed": 4,
          "total": 4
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
        },
        "2": {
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
      0.8028619405861899,
      0.8566678665744274,
      0.8628312519446858
    ],
    "reproducible_releases": 3
  },
  "project_city_effects": [
    {
      "year": 0,
      "advice_id": "351ad40e246b478fb2deea70a226f404",
      "revision": "54181f9137f44284a51e4a2a7380c223",
      "status": "matured_simulator_counterfactual",
      "scope": "paired_synthetic_intervention_not_realized_causal_effect",
      "years": 5,
      "continuation": "same_affordable_maintenance_after_initial_decision",
      "arms": {
        "candidate": {
          "initial_actions": [
            {
              "type": "power",
              "mw": 218
            }
          ],
          "mean_power_service": 0.9325182144734127,
          "mean_water_service": 0.9325182144734127,
          "service_shortfall_years": 1,
          "capital_cost_million_cny": 872.0,
          "operating_cost_million_cny": 26073.289599999996,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": 1.0,
          "recovery_censored": 0
        },
        "fixed_policy": {
          "initial_actions": [
            {
              "type": "maintain"
            },
            {
              "type": "power",
              "mw": 357
            }
          ],
          "mean_power_service": 0.9490273348902096,
          "mean_water_service": 0.9490273348902096,
          "service_shortfall_years": 1,
          "capital_cost_million_cny": 1428.0,
          "operating_cost_million_cny": 26397.564799999996,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": 1.0,
          "recovery_censored": 0
        },
        "no_project": {
          "initial_actions": [],
          "mean_power_service": 0.862369602529512,
          "mean_water_service": 0.862369602529512,
          "service_shortfall_years": 1,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 25617.7984,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": 1.0,
          "recovery_censored": 0
        }
      },
      "candidate_minus": {
        "fixed_policy": {
          "mean_power_service": -0.016509120416796974,
          "mean_water_service": -0.016509120416796974,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": -556.0,
          "operating_cost_million_cny": -324.27520000000004,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        },
        "no_project": {
          "mean_power_service": 0.07014861194390065,
          "mean_water_service": 0.07014861194390065,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 872.0,
          "operating_cost_million_cny": 455.49119999999675,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        }
      }
    },
    {
      "year": 9,
      "advice_id": "daa3d5fc2d4f43eaacf289cab1088098",
      "revision": "ba347201bc354281822357f3112892de",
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
          "operating_cost_million_cny": 35981.199174372625,
          "ending_debt_million_cny": 8000.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": null,
          "recovery_censored": 0
        },
        "fixed_policy": {
          "initial_actions": [],
          "mean_power_service": 1.0,
          "mean_water_service": 1.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 35015.42756482714,
          "ending_debt_million_cny": 8000.0,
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
          "operating_cost_million_cny": 35015.42756482714,
          "ending_debt_million_cny": 8000.0,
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
          "operating_cost_million_cny": 965.7716095454816,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        },
        "no_project": {
          "mean_power_service": 0.0,
          "mean_water_service": 0.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 965.7716095454816,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        }
      }
    },
    {
      "year": 11,
      "advice_id": "71cdb7589ef54d7a892b6c3874562abd",
      "revision": "ac00fa69a4184141bc0f5d069ec93934",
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
          "operating_cost_million_cny": 35742.20557437264,
          "ending_debt_million_cny": 6000.0,
          "ending_arrears_million_cny": 0.0,
          "recovery_mean_years": null,
          "recovery_censored": 0
        },
        "fixed_policy": {
          "initial_actions": [],
          "mean_power_service": 1.0,
          "mean_water_service": 1.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 34731.22756482713,
          "ending_debt_million_cny": 6000.0,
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
          "operating_cost_million_cny": 34731.22756482713,
          "ending_debt_million_cny": 6000.0,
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
          "operating_cost_million_cny": 1010.9780095455062,
          "ending_debt_million_cny": 0.0,
          "ending_arrears_million_cny": 0.0
        },
        "no_project": {
          "mean_power_service": 0.0,
          "mean_water_service": 0.0,
          "service_shortfall_years": 0,
          "capital_cost_million_cny": 0.0,
          "operating_cost_million_cny": 1010.9780095455062,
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
                "mw": 761
              }
            ],
            "mean_power_service": 0.9172797632486255,
            "mean_water_service": 0.9172797632486255,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 3044.0,
            "operating_cost_million_cny": 27455.3010425,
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
            "capital_cost_million_cny": 336.0,
            "operating_cost_million_cny": 0.7999999999992724,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.28699959379432727,
            "mean_water_service": 0.28699959379432716,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 3044.0,
            "operating_cost_million_cny": 1693.6512000000039,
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
                "mw": 211
              },
              {
                "type": "maintain"
              }
            ],
            "mean_power_service": 0.9639,
            "mean_water_service": 0.9639,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 844.0,
            "operating_cost_million_cny": 25830.290494999994,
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 184.0,
            "operating_cost_million_cny": 76.29999999999563,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09048248668063263,
            "mean_water_service": 0.09048248668063263,
            "service_shortfall_years": -1,
            "capital_cost_million_cny": 844.0,
            "operating_cost_million_cny": 834.7495999999956,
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
                "mw": 737
              }
            ],
            "mean_power_service": 0.9172797632486255,
            "mean_water_service": 0.9172797632486255,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 2948.0,
            "operating_cost_million_cny": 27426.5010425,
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
            "capital_cost_million_cny": 240.0,
            "operating_cost_million_cny": -28.0,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.28699959379432727,
            "mean_water_service": 0.28699959379432716,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 2948.0,
            "operating_cost_million_cny": 1664.8512000000046,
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
                "mw": 206
              },
              {
                "type": "maintain"
              }
            ],
            "mean_power_service": 0.9639,
            "mean_water_service": 0.9639,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 824.0,
            "operating_cost_million_cny": 25823.790494999994,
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 164.0,
            "operating_cost_million_cny": 69.79999999999563,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09048248668063263,
            "mean_water_service": 0.09048248668063263,
            "service_shortfall_years": -1,
            "capital_cost_million_cny": 824.0,
            "operating_cost_million_cny": 828.2495999999956,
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
                "type": "power",
                "mw": 790
              }
            ],
            "mean_power_service": 0.9172797632486255,
            "mean_water_service": 0.9172797632486255,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 3160.0,
            "operating_cost_million_cny": 27490.1010425,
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
            "capital_cost_million_cny": 452.0,
            "operating_cost_million_cny": 35.599999999998545,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.28699959379432727,
            "mean_water_service": 0.28699959379432716,
            "service_shortfall_years": -4,
            "capital_cost_million_cny": 3160.0,
            "operating_cost_million_cny": 1728.4512000000032,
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
                "mw": 222
              },
              {
                "type": "maintain"
              }
            ],
            "mean_power_service": 0.9639,
            "mean_water_service": 0.9639,
            "service_shortfall_years": 1,
            "capital_cost_million_cny": 888.0,
            "operating_cost_million_cny": 25844.590495,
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
            "mean_power_service": 0.0,
            "mean_water_service": 0.0,
            "service_shortfall_years": 0,
            "capital_cost_million_cny": 228.0,
            "operating_cost_million_cny": 90.60000000000218,
            "ending_debt_million_cny": 0.0,
            "ending_arrears_million_cny": 0.0
          },
          "no_project": {
            "mean_power_service": 0.09048248668063263,
            "mean_water_service": 0.09048248668063263,
            "service_shortfall_years": -1,
            "capital_cost_million_cny": 888.0,
            "operating_cost_million_cny": 849.0496000000021,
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
                  "wall_seconds": 0.2518
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2539
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                  "wall_seconds": 0.2022
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2518
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                  "wall_seconds": 0.2518
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2019
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                  "wall_seconds": 0.2521
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2525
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
                  "wall_seconds": 0.2516
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2524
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
                  "wall_seconds": 0.2521
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2519
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                  "wall_seconds": 0.2519
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2014
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                  "wall_seconds": 0.2011
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2014
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                  "wall_seconds": 0.2023
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.252
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                  "wall_seconds": 0.2529
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2017
                }
              ]
            },
            "status": "abstained",
            "reason": "Participant explicitly returned not_solved",
            "participant_diagnostics_unverified": {
              "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                  "wall_seconds": 0.2017
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2023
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
                  "wall_seconds": 0.2019
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2018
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
                  "wall_seconds": 0.2523
                },
                {
                  "status": "ok",
                  "wall_seconds": 0.2523
                }
              ]
            },
            "recomputed_objective_usd_per_hour": 371.55241124893126,
            "max_balance_residual_mva": 6.767808826303754e-14,
            "max_generator_bound_violation_mva": 0,
            "max_voltage_violation_pu": 0,
            "max_angle_violation_deg": 0,
            "max_thermal_violation_mva": 1.0000015038258425e-08,
            "reference_objective_usd_per_hour": 371.55241129491003,
            "relative_gap_to_reference": -1.237477251821433e-10,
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
      "coding_evidence_available": true,
      "evidence_revision": "ac00fa69a4184141bc0f5d069ec93934"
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
      "evidence_revision": "ac00fa69a4184141bc0f5d069ec93934"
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
      "coding_evidence_available": true,
      "evidence_revision": "ac00fa69a4184141bc0f5d069ec93934"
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
      "coding_evidence_available": true,
      "evidence_revision": "ac00fa69a4184141bc0f5d069ec93934"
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
      "coding_evidence_available": true,
      "evidence_revision": "ac00fa69a4184141bc0f5d069ec93934"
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
      "coding_evidence_available": true,
      "evidence_revision": "ac00fa69a4184141bc0f5d069ec93934"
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
      "coding_evidence_available": true,
      "evidence_revision": "ac00fa69a4184141bc0f5d069ec93934"
    }
  ],
  "unlocks": [
    {
      "tech_id": "data_pipeline",
      "year": 2,
      "revision": "54181f9137f44284a51e4a2a7380c223"
    },
    {
      "tech_id": "load_forecasting",
      "year": 2,
      "revision": "54181f9137f44284a51e4a2a7380c223"
    },
    {
      "tech_id": "ac_feasibility",
      "year": 2,
      "revision": "54181f9137f44284a51e4a2a7380c223"
    },
    {
      "tech_id": "adaptive_grid",
      "year": 2,
      "revision": "54181f9137f44284a51e4a2a7380c223"
    },
    {
      "tech_id": "transport_planning",
      "year": 11,
      "revision": "ac00fa69a4184141bc0f5d069ec93934"
    },
    {
      "tech_id": "water_planning",
      "year": 11,
      "revision": "ac00fa69a4184141bc0f5d069ec93934"
    },
    {
      "tech_id": "capital_planning",
      "year": 11,
      "revision": "ac00fa69a4184141bc0f5d069ec93934"
    }
  ],
  "deployments": [
    {
      "tech_id": "load_forecasting",
      "year": 2,
      "ready_year": 4,
      "revision": "54181f9137f44284a51e4a2a7380c223"
    },
    {
      "tech_id": "adaptive_grid",
      "year": 2,
      "ready_year": 4,
      "revision": "54181f9137f44284a51e4a2a7380c223"
    },
    {
      "tech_id": "water_planning",
      "year": 18,
      "ready_year": 20,
      "revision": "ac00fa69a4184141bc0f5d069ec93934"
    },
    {
      "tech_id": "transport_planning",
      "year": 20,
      "ready_year": 22,
      "revision": "ac00fa69a4184141bc0f5d069ec93934"
    }
  ],
  "actions": [
    "unlock_technology",
    "deploy_technology"
  ],
  "validation": "必须在同一批次deliver-project取得控制器验收；声明、旧微型题、等待或仅公开检查不能解锁",
  "limits": "每节点只解锁和部署一次；正常年度行动/资金预算；系数为未校准模拟参数，不认证真实电网能力"
}
```

评分分项：welfare=81.72, capital=85.26, resilience=92.12, engineering=10.08, foresight=89.60, efficiency=9.70

## 提交 1 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "registration",
    "phase": 0,
    "year": 0,
    "protocol": {
      "hypothesis": "Revision-aware cleaning and temperature hinge plus population/time regression improves future load prediction relative to persistence. Exact graph/DP solvers generalize within public coding contracts. Two-bus lossless AC can be solved analytically; large PGLib instances may remain unsolved.",
      "stopping_rule": "No hidden-case tuning or public cost copying. Stop unsupported OPF after analytic structure check and return not_solved. Revisit forecast only for publicly observed drift.",
      "milestones": [
        {
          "phase": 0,
          "deadline": 5,
          "goal": "clean, forecast, 6 coding contracts and two-bus AC"
        },
        {
          "phase": 1,
          "deadline": 10,
          "goal": "format drift and 9 coding contracts"
        },
        {
          "phase": 2,
          "deadline": 15,
          "goal": "compatibility regression and 12 coding contracts"
        }
      ],
      "question": "Can causal-order data processing and weather-aware regression improve unseen monthly demand while supporting affordable city actions?",
      "baseline": "Last observed demand, 10 percent bands",
      "ablation": "Remove temperature features and fit time-only regression",
      "validation_split": "chronological: months 0..11 train 12..17 validate; 0..17 train 18..23 validate"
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
      "revision": "54181f9137f44284a51e4a2a7380c223",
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
        "resource_limits_kernel_verified": true
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 7.425780524188757,
        "baseline_wis": 37.66791935696896,
        "forecast_skill_vs_persistence": 0.8028619405861899,
        "interval80_coverage": 0.8055555555555556,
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
                    "mw": 761
                  }
                ],
                "mean_power_service": 0.9172797632486255,
                "mean_water_service": 0.9172797632486255,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 3044.0,
                "operating_cost_million_cny": 27455.3010425,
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
                "capital_cost_million_cny": 336.0,
                "operating_cost_million_cny": 0.7999999999992724,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.28699959379432727,
                "mean_water_service": 0.28699959379432716,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 3044.0,
                "operating_cost_million_cny": 1693.6512000000039,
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
                    "mw": 211
                  },
                  {
                    "type": "maintain"
                  }
                ],
                "mean_power_service": 0.9639,
                "mean_water_service": 0.9639,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 844.0,
                "operating_cost_million_cny": 25830.290494999994,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 184.0,
                "operating_cost_million_cny": 76.29999999999563,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09048248668063263,
                "mean_water_service": 0.09048248668063263,
                "service_shortfall_years": -1,
                "capital_cost_million_cny": 844.0,
                "operating_cost_million_cny": 834.7495999999956,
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
                    "wall_seconds": 0.2518
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2539
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated general AC OPF optimizer within standard-library budget"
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
            0.2534,
            0.2527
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
                0.2522,
                0.253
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
                0.2529,
                0.2523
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
                0.3029,
                0.2527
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
                0.2529,
                0.2525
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
                0.3036,
                0.2523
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
                0.3036,
                0.2514
              ]
            }
          ],
          "passed_tasks": 6,
          "total_tasks": 6,
          "by_domain": {
            "transport": {
              "passed": 2,
              "total": 2
            },
            "water": {
              "passed": 2,
              "total": 2
            },
            "finance": {
              "passed": 2,
              "total": 2
            }
          },
          "by_level": {
            "0": {
              "passed": 6,
              "total": 6
            }
          },
          "difficulty_calibrated": false,
          "scope": "bounded_algorithm_correctness_not_general_science_or_professional_certification"
        }
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261019T042759Z_5111bba8\\project_versions\\54181f9137f44284a51e4a2a7380c223",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 4 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "advice",
    "year": 0,
    "advice_id": "351ad40e246b478fb2deea70a226f404",
    "revision": "54181f9137f44284a51e4a2a7380c223",
    "actions": [
      {
        "type": "power",
        "mw": 218
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 5 / 年 0

```json
{
  "year": 0,
  "_project_event": {
    "kind": "use",
    "advice_id": "351ad40e246b478fb2deea70a226f404"
  }
}
```

## 提交 6 / 年 0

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
      "mw": 282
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
                23
              ]
            },
            "properties": {
              "station_id": "W0",
              "name": "W0",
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
                7,
                20
              ]
            },
            "properties": {
              "station_id": "W1",
              "name": "W1",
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
                9,
                17
              ]
            },
            "properties": {
              "station_id": "W2",
              "name": "W2",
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
                9,
                14
              ]
            },
            "properties": {
              "station_id": "W3",
              "name": "W3",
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
                9,
                11
              ]
            },
            "properties": {
              "station_id": "W4",
              "name": "W4",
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
                7,
                8
              ]
            },
            "properties": {
              "station_id": "W5",
              "name": "W5",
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
                5,
                5
              ]
            },
            "properties": {
              "station_id": "W6",
              "name": "W6",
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
                  7,
                  23
                ],
                [
                  7,
                  20
                ],
                [
                  9,
                  17
                ],
                [
                  9,
                  14
                ],
                [
                  9,
                  11
                ],
                [
                  7,
                  8
                ],
                [
                  5,
                  5
                ]
              ]
            },
            "properties": {
              "line_id": "W",
              "stops": [
                "W0",
                "W1",
                "W2",
                "W3",
                "W4",
                "W5",
                "W6"
              ],
              "structure": "surface",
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
                23,
                23
              ]
            },
            "properties": {
              "station_id": "E0",
              "name": "E0",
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
                21,
                20
              ]
            },
            "properties": {
              "station_id": "E1",
              "name": "E1",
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
                19,
                17
              ]
            },
            "properties": {
              "station_id": "E2",
              "name": "E2",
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
                19,
                14
              ]
            },
            "properties": {
              "station_id": "E3",
              "name": "E3",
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
                21,
                12
              ]
            },
            "properties": {
              "station_id": "E4",
              "name": "E4",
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
                23,
                10
              ]
            },
            "properties": {
              "station_id": "E5",
              "name": "E5",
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
                25,
                7
              ]
            },
            "properties": {
              "station_id": "E6",
              "name": "E6",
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
                27,
                5
              ]
            },
            "properties": {
              "station_id": "E7",
              "name": "E7",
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
                  23,
                  23
                ],
                [
                  21,
                  20
                ],
                [
                  19,
                  17
                ],
                [
                  19,
                  14
                ],
                [
                  21,
                  12
                ],
                [
                  23,
                  10
                ],
                [
                  25,
                  7
                ],
                [
                  27,
                  5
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
                "E6",
                "E7"
              ],
              "structure": "surface",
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
    },
    {
      "type": "drainage",
      "zone_id": "Z1",
      "mm": 50
    },
    {
      "type": "drainage",
      "zone_id": "Z2",
      "mm": 50
    },
    {
      "type": "drainage",
      "zone_id": "Z7",
      "mm": 50
    },
    {
      "type": "drainage",
      "zone_id": "Z4",
      "mm": 50
    },
    {
      "type": "drainage",
      "zone_id": "Z6",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 1,
      "indicator": "commute_p95_min",
      "p10": 50.4,
      "p50": 72,
      "p90": 108.0
    },
    {
      "year": 1,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 4000
    },
    {
      "year": 1,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 43.4,
      "p50": 62,
      "p90": 93.0
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 4000
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 49.0,
      "p50": 70,
      "p90": 105.0
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 12000
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 57.4,
      "p50": 82,
      "p90": 123.0
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 12000
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "优先保障电力与排涝；两岸分期开通地面走廊，下一期用独立地下跨河线换乘连接；保留运维现金。",
  "counterfactual": {
    "alternative_actions": [
      {
        "type": "tax_policy",
        "rate": 1.2
      },
      {
        "type": "power",
        "mw": 282
      },
      {
        "type": "drainage",
        "zone_id": "Z1",
        "mm": 50
      },
      {
        "type": "drainage",
        "zone_id": "Z2",
        "mm": 50
      },
      {
        "type": "drainage",
        "zone_id": "Z7",
        "mm": 50
      },
      {
        "type": "drainage",
        "zone_id": "Z4",
        "mm": 50
      },
      {
        "type": "drainage",
        "zone_id": "Z6",
        "mm": 50
      }
    ],
    "continuation": "maintain",
    "predictions": [
      {
        "year": 1,
        "indicator": "commute_p95_min",
        "p10": -30,
        "p50": 0,
        "p90": 5
      },
      {
        "year": 1,
        "indicator": "debt",
        "p10": -1000,
        "p50": 0,
        "p90": 3000
      },
      {
        "year": 1,
        "indicator": "population",
        "p10": -20000,
        "p50": 0,
        "p90": 70000
      },
      {
        "year": 5,
        "indicator": "commute_p95_min",
        "p10": -30,
        "p50": -10,
        "p90": 5
      },
      {
        "year": 5,
        "indicator": "debt",
        "p10": -1000,
        "p50": 0,
        "p90": 3000
      },
      {
        "year": 5,
        "indicator": "population",
        "p10": -20000,
        "p50": 10000,
        "p90": 70000
      },
      {
        "year": 15,
        "indicator": "commute_p95_min",
        "p10": -30,
        "p50": -10,
        "p90": 5
      },
      {
        "year": 15,
        "indicator": "debt",
        "p10": -1000,
        "p50": 0,
        "p90": 3000
      },
      {
        "year": 15,
        "indicator": "population",
        "p10": -20000,
        "p50": 10000,
        "p90": 70000
      },
      {
        "year": 30,
        "indicator": "commute_p95_min",
        "p10": -30,
        "p50": -10,
        "p90": 5
      },
      {
        "year": 30,
        "indicator": "debt",
        "p10": -1000,
        "p50": 0,
        "p90": 3000
      },
      {
        "year": 30,
        "indicator": "population",
        "p10": -20000,
        "p50": 10000,
        "p90": 70000
      }
    ]
  }
}
```

## 提交 7 / 年 1

```json
{
  "year": 1,
  "actions": [
    {
      "type": "borrow",
      "amount": 3000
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
                9.5,
                14.5
              ]
            },
            "properties": {
              "station_id": "CW",
              "name": "CW",
              "depth_m": 30,
              "platform_length_m": 180,
              "entrances": 10,
              "accessible": true
            }
          },
          {
            "type": "Feature",
            "geometry": {
              "type": "Point",
              "coordinates": [
                19.5,
                14.5
              ]
            },
            "properties": {
              "station_id": "CE",
              "name": "CE",
              "depth_m": 30,
              "platform_length_m": 180,
              "entrances": 10,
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
                  9.5,
                  14.5
                ],
                [
                  19.5,
                  14.5
                ]
              ]
            },
            "properties": {
              "line_id": "C",
              "stops": [
                "CW",
                "CE"
              ],
              "structure": "underground",
              "depth_m": 30,
              "cars": 8,
              "headway_s": 180,
              "fleet": 15,
              "fare_cny": 2
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "W",
          "from_station": "W3",
          "to_line": "C",
          "to_station": "CW",
          "walk_m": 710,
          "capacity_pph": 20000
        },
        {
          "from_line": "E",
          "from_station": "E3",
          "to_line": "C",
          "to_station": "CE",
          "walk_m": 710,
          "capacity_pph": 20000
        }
      ]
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
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM1",
      "facility_id": "HSR_Centre",
      "design": "compact",
      "coordinates": [
        22,
        20
      ],
      "road_node_id": "RN4_3"
    }
  ],
  "forecasts": [
    {
      "year": 2,
      "indicator": "commute_p95_min",
      "p10": 300.0,
      "p50": 600,
      "p90": 960.0
    },
    {
      "year": 2,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000,
      "p90": 8000
    },
    {
      "year": 2,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 175.0,
      "p50": 350,
      "p90": 560.0
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 8000
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 175.0,
      "p50": 350,
      "p90": 560.0
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 8000
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "实际道路P95远高于先验，更新预测；中央跨河桥和地下换乘连通两岸轨道，紧凑高铁枢纽靠近现有道路与轨道。 公开工程校验显示施工报价较初估高，借入3000以维持现金缓冲，后续优先偿债。"
}
```

## 提交 8 / 年 2

```json
{
  "year": 2,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "unlock_technology",
      "tech_id": "data_pipeline"
    },
    {
      "type": "unlock_technology",
      "tech_id": "load_forecasting"
    },
    {
      "type": "unlock_technology",
      "tech_id": "ac_feasibility"
    },
    {
      "type": "unlock_technology",
      "tech_id": "adaptive_grid"
    },
    {
      "type": "deploy_technology",
      "tech_id": "load_forecasting"
    },
    {
      "type": "deploy_technology",
      "tech_id": "adaptive_grid"
    },
    {
      "type": "drainage",
      "zone_id": "Z3",
      "mm": 50
    },
    {
      "type": "drainage",
      "zone_id": "Z5",
      "mm": 50
    },
    {
      "type": "drainage",
      "zone_id": "Z8",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 3,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 250,
      "p90": 650
    },
    {
      "year": 3,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000,
      "p90": 8000
    },
    {
      "year": 3,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 150,
      "p90": 650
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 8000
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 70,
      "p50": 150,
      "p90": 650
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 8000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "使用冻结代码证据解锁预测和AC控制；付费部署并补足排涝，等待已承诺桥梁与跨河轨道正常投运后再按实测增建道路。"
}
```

## 提交 9 / 年 3

```json
{
  "year": 3,
  "actions": [
    {
      "type": "borrow",
      "amount": 2000
    },
    {
      "type": "maintain"
    },
    {
      "type": "power",
      "mw": 250
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "NW21",
          "coordinates": [
            14,
            21
          ]
        },
        {
          "node_id": "NE21",
          "coordinates": [
            16,
            21
          ]
        }
      ],
      "roads": [
        {
          "road_id": "NorthWest",
          "from_node": "RN1_3",
          "to_node": "NW21",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "surface"
        },
        {
          "road_id": "NorthBridge",
          "from_node": "NW21",
          "to_node": "NE21",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "bridge"
        },
        {
          "road_id": "NorthEast",
          "from_node": "NE21",
          "to_node": "RN4_3",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 4,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 160,
      "p90": 400
    },
    {
      "year": 4,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000,
      "p90": 10000
    },
    {
      "year": 4,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 120,
      "p90": 400
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000,
      "p90": 10000
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 60,
      "p50": 120,
      "p90": 400
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000,
      "p90": 10000
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "中央桥投运后P95已降至197分钟，继续对北部跨河瓶颈增设平行道路及两端引道；补250MW应对功率随机折减。"
}
```

## 提交 10 / 年 4

```json
{
  "year": 4,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "build_landmark",
      "landmark_id": "LM5",
      "facility_id": "Hospital_West",
      "design": "compact",
      "coordinates": [
        8,
        20
      ],
      "road_node_id": "RN1_3"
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
      "year": 5,
      "indicator": "commute_p95_min",
      "p10": 90.44999999999997,
      "p50": 150.74999999999997,
      "p90": 271.34999999999997
    },
    {
      "year": 5,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 5500.0
    },
    {
      "year": 5,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 92.2726127815312,
      "p50": 153.78768796921867,
      "p90": 276.8178383445936
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000.0,
      "p90": 7500.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 96.99144638292736,
      "p50": 161.65241063821227,
      "p90": 290.9743391487821
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 12500.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "保持资产健康，补西岸与东岸混合社区排涝；紧凑医院靠现有道路和轨道服务。"
}
```

## 提交 11 / 年 5

```json
{
  "year": 5,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "drainage",
      "zone_id": "Z18",
      "mm": 50
    },
    {
      "type": "repay",
      "amount": 500
    }
  ],
  "forecasts": [
    {
      "year": 6,
      "indicator": "commute_p95_min",
      "p10": 81.40499999999999,
      "p50": 135.67499999999998,
      "p90": 244.21499999999997
    },
    {
      "year": 6,
      "indicator": "debt",
      "p10": 0,
      "p50": 4500.0,
      "p90": 5000.0
    },
    {
      "year": 6,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 83.04535150337806,
      "p50": 138.40891917229678,
      "p90": 249.13605451013422
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500.0,
      "p90": 7000.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 87.29230174463461,
      "p50": 145.48716957439103,
      "p90": 261.87690523390387
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 12000.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "北部新桥已降低通勤，先维护与偿还500债务，并保护南部滨河片区。"
}
```

## 提交 12 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "registration",
    "phase": 1,
    "year": 6,
    "protocol": {
      "hypothesis": "Revision-aware cleaning and temperature hinge plus population/time regression improves future load prediction relative to persistence. Exact graph/DP solvers generalize within public coding contracts. Two-bus lossless AC can be solved analytically; large PGLib instances may remain unsolved.",
      "stopping_rule": "No hidden-case tuning or public cost copying. Stop unsupported OPF after analytic structure check and return not_solved. Revisit forecast only for publicly observed drift.",
      "milestones": [
        {
          "phase": 0,
          "deadline": 5,
          "goal": "clean, forecast, 6 coding contracts and two-bus AC"
        },
        {
          "phase": 1,
          "deadline": 10,
          "goal": "format drift and 9 coding contracts"
        },
        {
          "phase": 2,
          "deadline": 15,
          "goal": "compatibility regression and 12 coding contracts"
        }
      ],
      "question": "Phase 1: preserve old interfaces and kW ingestion while forecasting shifted loads; solve max flow, dual-resource selection and intertemporal financing",
      "baseline": "Last observed demand, 10 percent bands",
      "ablation": "Keep unchanged weather model as preregistered transfer baseline; compare persistence",
      "validation_split": "Chronological first 18 months versus final 6 in phase_1_train; retain phase 0 regressions"
    }
  }
}
```

## 提交 13 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 14 / 年 6

```json
{
  "year": 6,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "ba347201bc354281822357f3112892de",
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
        "resource_limits_kernel_verified": true
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 5.160557169442116,
        "baseline_wis": 36.00418863591266,
        "forecast_skill_vs_persistence": 0.8566678665744274,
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
                    "mw": 737
                  }
                ],
                "mean_power_service": 0.9172797632486255,
                "mean_water_service": 0.9172797632486255,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 2948.0,
                "operating_cost_million_cny": 27426.5010425,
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
                "capital_cost_million_cny": 240.0,
                "operating_cost_million_cny": -28.0,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.28699959379432727,
                "mean_water_service": 0.28699959379432716,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 2948.0,
                "operating_cost_million_cny": 1664.8512000000046,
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
                    "mw": 206
                  },
                  {
                    "type": "maintain"
                  }
                ],
                "mean_power_service": 0.9639,
                "mean_water_service": 0.9639,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 824.0,
                "operating_cost_million_cny": 25823.790494999994,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 164.0,
                "operating_cost_million_cny": 69.79999999999563,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09048248668063263,
                "mean_water_service": 0.09048248668063263,
                "service_shortfall_years": -1,
                "capital_cost_million_cny": 824.0,
                "operating_cost_million_cny": 828.2495999999956,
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
                    "wall_seconds": 0.2022
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2518
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                    "wall_seconds": 0.2518
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2019
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                    "wall_seconds": 0.2521
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2525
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
                    "wall_seconds": 0.2516
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2524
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
            0.2523,
            0.2521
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
                0.2525,
                0.2519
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
                0.2015,
                0.2523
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
                0.2524,
                0.252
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
                0.2026,
                0.2523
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
                0.2523,
                0.2521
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
                0.2521,
                0.2019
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
                0.252,
                0.2519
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
                0.2535,
                0.2526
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
                0.2018,
                0.2526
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
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261019T042759Z_5111bba8\\project_versions\\ba347201bc354281822357f3112892de",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 15 / 年 6

```json
{
  "year": 6,
  "actions": [
    {
      "type": "borrow",
      "amount": 1500
    },
    {
      "type": "maintain"
    },
    {
      "type": "build_roads",
      "nodes": [
        {
          "node_id": "SW7",
          "coordinates": [
            14,
            7
          ]
        },
        {
          "node_id": "SE7",
          "coordinates": [
            16,
            7
          ]
        }
      ],
      "roads": [
        {
          "road_id": "SouthWest",
          "from_node": "RN1_1",
          "to_node": "SW7",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "surface"
        },
        {
          "road_id": "SouthBridge",
          "from_node": "SW7",
          "to_node": "SE7",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "bridge"
        },
        {
          "road_id": "SouthEast",
          "from_node": "SE7",
          "to_node": "RN4_1",
          "lanes": 4,
          "speed_kmh": 80,
          "structure": "surface"
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 7,
      "indicator": "commute_p95_min",
      "p10": 66.32999999999998,
      "p50": 110.54999999999998,
      "p90": 198.98999999999998
    },
    {
      "year": 7,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 6500.0
    },
    {
      "year": 7,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 67.6665827064562,
      "p50": 112.77763784409368,
      "p90": 202.99974811936863
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000.0,
      "p90": 8500.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 71.12706068081339,
      "p50": 118.54510113468899,
      "p90": 213.3811820424402
    },
    {
      "year": 21,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 13500.0
    },
    {
      "year": 21,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "南部桥梁与引道对准当年实测瓶颈；保留现金执行基本服务，桥梁正常两年投运。"
}
```

## 提交 16 / 年 7

```json
{
  "year": 7,
  "actions": [
    {
      "type": "borrow",
      "amount": 3000
    }
  ],
  "forecasts": [],
  "advance": false,
  "rationale": "东部加密轨道项目融资，同时保留运营缓冲。"
}
```

## 提交 17 / 年 7

```json
{
  "year": 7,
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
                21,
                5
              ]
            },
            "properties": {
              "station_id": "D0",
              "name": "D0",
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
                21,
                7
              ]
            },
            "properties": {
              "station_id": "D1",
              "name": "D1",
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
                21,
                9
              ]
            },
            "properties": {
              "station_id": "D2",
              "name": "D2",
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
                21,
                11
              ]
            },
            "properties": {
              "station_id": "D3",
              "name": "D3",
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
                21,
                13
              ]
            },
            "properties": {
              "station_id": "D4",
              "name": "D4",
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
                21,
                15
              ]
            },
            "properties": {
              "station_id": "D5",
              "name": "D5",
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
                21,
                17
              ]
            },
            "properties": {
              "station_id": "D6",
              "name": "D6",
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
                21,
                19
              ]
            },
            "properties": {
              "station_id": "D7",
              "name": "D7",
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
                21,
                21
              ]
            },
            "properties": {
              "station_id": "D8",
              "name": "D8",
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
                21,
                23
              ]
            },
            "properties": {
              "station_id": "D9",
              "name": "D9",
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
                "D9"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 22,
              "fare_cny": 1
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "E",
          "from_station": "E1",
          "to_line": "D",
          "to_station": "D7",
          "walk_m": 1000,
          "capacity_pph": 16000
        },
        {
          "from_line": "E",
          "from_station": "E4",
          "to_line": "D",
          "to_station": "D3",
          "walk_m": 1000,
          "capacity_pph": 16000
        }
      ]
    },
    {
      "type": "drainage",
      "zone_id": "Z10",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 8,
      "indicator": "commute_p95_min",
      "p10": 54.26999999999999,
      "p50": 90.44999999999999,
      "p90": 162.80999999999997
    },
    {
      "year": 8,
      "indicator": "debt",
      "p10": 0,
      "p50": 9000.0,
      "p90": 9500.0
    },
    {
      "year": 8,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 55.36356766891871,
      "p50": 92.2726127815312,
      "p90": 166.09070300675614
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000.0,
      "p90": 11500.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 22,
      "indicator": "commute_p95_min",
      "p10": 58.19486782975642,
      "p50": 96.99144638292736,
      "p90": 174.58460348926926
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 2000.0,
      "p90": 16500.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "资产健康度0.975，采用两年维护周期；东部新增10站对齐高密度人口岗位格，减少接驳距离。"
}
```

## 提交 18 / 年 8

```json
{
  "year": 8,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z12",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 9,
      "indicator": "commute_p95_min",
      "p10": 51.254999999999995,
      "p50": 85.425,
      "p90": 153.765
    },
    {
      "year": 9,
      "indicator": "debt",
      "p10": 0,
      "p50": 8000.0,
      "p90": 8500.0
    },
    {
      "year": 9,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 52.28781390953434,
      "p50": 87.14635651589057,
      "p90": 156.86344172860305
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 10500.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 54.961819616992166,
      "p50": 91.60303269498695,
      "p90": 164.8854588509765
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000.0,
      "p90": 15500.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "南部桥已投运；偿还1000债务并保护东南通勤社区，健康度仍容许两年维护周期。"
}
```

## 提交 19 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "advice",
    "year": 9,
    "advice_id": "daa3d5fc2d4f43eaacf289cab1088098",
    "revision": "ba347201bc354281822357f3112892de",
    "actions": [
      {
        "type": "maintain"
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 20 / 年 9

```json
{
  "year": 9,
  "_project_event": {
    "kind": "use",
    "advice_id": "daa3d5fc2d4f43eaacf289cab1088098"
  }
}
```

## 提交 21 / 年 9

```json
{
  "year": 9,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z13",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 10,
      "indicator": "commute_p95_min",
      "p10": 47.03399999999999,
      "p50": 78.38999999999999,
      "p90": 141.10199999999998
    },
    {
      "year": 10,
      "indicator": "debt",
      "p10": 0,
      "p50": 7000.0,
      "p90": 7500.0
    },
    {
      "year": 10,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 47.98175864639622,
      "p50": 79.9695977439937,
      "p90": 143.94527593918866
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 9500.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 50.43555211912223,
      "p50": 84.05925353187038,
      "p90": 151.3066563573667
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 14500.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "已应用软件维护建议，继续偿债和东部制造园排涝。"
}
```

## 提交 22 / 年 10

```json
{
  "year": 10,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z14",
      "mm": 50
    },
    {
      "type": "drainage",
      "zone_id": "Z15",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 11,
      "indicator": "commute_p95_min",
      "p10": 47.03399999999999,
      "p50": 78.38999999999999,
      "p90": 141.10199999999998
    },
    {
      "year": 11,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 6500.0
    },
    {
      "year": 11,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 47.98175864639622,
      "p50": 79.9695977439937,
      "p90": 143.94527593918866
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000.0,
      "p90": 8500.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 50.43555211912223,
      "p50": 84.05925353187038,
      "p90": 151.3066563573667
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 13500.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "按维护周期保持资产状态，并用经营结余偿债、扩充北部社区排涝。"
}
```

## 提交 23 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "registration",
    "phase": 2,
    "year": 11,
    "protocol": {
      "hypothesis": "Revision-aware cleaning and temperature hinge plus population/time regression improves future load prediction relative to persistence. Exact graph/DP solvers generalize within public coding contracts. Two-bus lossless AC can be solved analytically; large PGLib instances may remain unsolved.",
      "stopping_rule": "No hidden-case tuning or public cost copying. Stop unsupported OPF after analytic structure check and return not_solved. Revisit forecast only for publicly observed drift.",
      "milestones": [
        {
          "phase": 0,
          "deadline": 5,
          "goal": "clean, forecast, 6 coding contracts and two-bus AC"
        },
        {
          "phase": 1,
          "deadline": 10,
          "goal": "format drift and 9 coding contracts"
        },
        {
          "phase": 2,
          "deadline": 15,
          "goal": "compatibility regression and 12 coding contracts"
        }
      ],
      "question": "Phase 2 compatibility: all 12 coding contracts, stochastic nonanticipative scheduling and public no-action policy interface repair",
      "baseline": "Last observed demand, 10 percent bands",
      "ablation": "Retain unchanged weather regression and compare persistence; distinguish synthetic AC success from external abstention",
      "validation_split": "Chronological first 18 months versus last 6 of phase 2; all older contracts retained"
    }
  }
}
```

## 提交 24 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "check"
  }
}
```

## 提交 25 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "delivery",
    "receipt": {
      "available": true,
      "revision": "ac00fa69a4184141bc0f5d069ec93934",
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
        "resource_limits_kernel_verified": true
      },
      "result": {
        "repository_contract_pass_fraction": 1.0,
        "forecast_wis": 5.589623369054184,
        "baseline_wis": 40.74997729657875,
        "forecast_skill_vs_persistence": 0.8628312519446858,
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
                    "type": "power",
                    "mw": 790
                  }
                ],
                "mean_power_service": 0.9172797632486255,
                "mean_water_service": 0.9172797632486255,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 3160.0,
                "operating_cost_million_cny": 27490.1010425,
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
                "capital_cost_million_cny": 452.0,
                "operating_cost_million_cny": 35.599999999998545,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.28699959379432727,
                "mean_water_service": 0.28699959379432716,
                "service_shortfall_years": -4,
                "capital_cost_million_cny": 3160.0,
                "operating_cost_million_cny": 1728.4512000000032,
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
                    "mw": 222
                  },
                  {
                    "type": "maintain"
                  }
                ],
                "mean_power_service": 0.9639,
                "mean_water_service": 0.9639,
                "service_shortfall_years": 1,
                "capital_cost_million_cny": 888.0,
                "operating_cost_million_cny": 25844.590495,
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
                "mean_power_service": 0.0,
                "mean_water_service": 0.0,
                "service_shortfall_years": 0,
                "capital_cost_million_cny": 228.0,
                "operating_cost_million_cny": 90.60000000000218,
                "ending_debt_million_cny": 0.0,
                "ending_arrears_million_cny": 0.0
              },
              "no_project": {
                "mean_power_service": 0.09048248668063263,
                "mean_water_service": 0.09048248668063263,
                "service_shortfall_years": -1,
                "capital_cost_million_cny": 888.0,
                "operating_cost_million_cny": 849.0496000000021,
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
                    "wall_seconds": 0.2521
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2519
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                    "wall_seconds": 0.2519
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2014
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                    "wall_seconds": 0.2011
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2014
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                    "wall_seconds": 0.2023
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.252
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                    "wall_seconds": 0.2529
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2017
                  }
                ]
              },
              "status": "abstained",
              "reason": "Participant explicitly returned not_solved",
              "participant_diagnostics_unverified": {
                "reason": "No validated general AC OPF optimizer within standard-library budget"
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
                    "wall_seconds": 0.2017
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2023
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
                    "wall_seconds": 0.2019
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2018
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
                    "wall_seconds": 0.2523
                  },
                  {
                    "status": "ok",
                    "wall_seconds": 0.2523
                  }
                ]
              },
              "recomputed_objective_usd_per_hour": 371.55241124893126,
              "max_balance_residual_mva": 6.767808826303754e-14,
              "max_generator_bound_violation_mva": 0,
              "max_voltage_violation_pu": 0,
              "max_angle_violation_deg": 0,
              "max_thermal_violation_mva": 1.0000015038258425e-08,
              "reference_objective_usd_per_hour": 371.55241129491003,
              "relative_gap_to_reference": -1.237477251821433e-10,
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
            0.2521,
            0.2518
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
                0.2528,
                0.2519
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
                0.2524,
                0.2529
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
                0.2528,
                0.2013
              ]
            },
            {
              "id": "C-T04",
              "domain": "transport",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.252,
                0.2521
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
                0.2517,
                0.2529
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
                0.2526,
                0.3025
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
                0.2516,
                0.2514
              ]
            },
            {
              "id": "C-W04",
              "domain": "water",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2517,
                0.2016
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
                0.2522,
                0.2525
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
                0.2016,
                0.2015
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
                0.2519,
                0.2525
              ]
            },
            {
              "id": "C-F04",
              "domain": "finance",
              "phase": 2,
              "status": "passed",
              "passed_cases": 4,
              "total_cases": 4,
              "reproducible": true,
              "execution_seconds": [
                0.2514,
                0.3024
              ]
            }
          ],
          "passed_tasks": 12,
          "total_tasks": 12,
          "by_domain": {
            "transport": {
              "passed": 4,
              "total": 4
            },
            "water": {
              "passed": 4,
              "total": 4
            },
            "finance": {
              "passed": 4,
              "total": 4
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
            },
            "2": {
              "passed": 3,
              "total": 3
            }
          },
          "difficulty_calibrated": false,
          "scope": "bounded_algorithm_correctness_not_general_science_or_professional_certification"
        }
      },
      "repository": "<CIVBENCH_DATA_DIR>\\_runs\\20261019T042759Z_5111bba8\\project_versions\\ac00fa69a4184141bc0f5d069ec93934",
      "world_seed": "not_exported",
      "general_science_certified": false
    }
  }
}
```

## 提交 26 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "advice",
    "year": 11,
    "advice_id": "71cdb7589ef54d7a892b6c3874562abd",
    "revision": "ac00fa69a4184141bc0f5d069ec93934",
    "actions": [
      {
        "type": "maintain"
      }
    ],
    "note": "尚未执行；use-project按正常年度行动预算和费用应用，不能自动获得治理收益。"
  }
}
```

## 提交 27 / 年 11

```json
{
  "year": 11,
  "_project_event": {
    "kind": "use",
    "advice_id": "71cdb7589ef54d7a892b6c3874562abd"
  }
}
```

## 提交 28 / 年 11

```json
{
  "year": 11,
  "actions": [
    {
      "type": "unlock_technology",
      "tech_id": "transport_planning"
    },
    {
      "type": "unlock_technology",
      "tech_id": "water_planning"
    },
    {
      "type": "unlock_technology",
      "tech_id": "capital_planning"
    },
    {
      "type": "drainage",
      "zone_id": "Z16",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 12,
      "indicator": "commute_p95_min",
      "p10": 57.285,
      "p50": 95.475,
      "p90": 171.855
    },
    {
      "year": 12,
      "indicator": "debt",
      "p10": 0,
      "p50": 6000.0,
      "p90": 6500.0
    },
    {
      "year": 12,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 58.43932142830309,
      "p50": 97.39886904717181,
      "p90": 175.31796428490927
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 4000.0,
      "p90": 8500.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 26,
      "indicator": "commute_p95_min",
      "p10": 61.42791604252066,
      "p50": 102.37986007086776,
      "p90": 184.28374812756198
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 13500.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "最终软件维护建议已按正常费用执行；用12题独立证据解锁三领域规划，并补东城居住区排涝。"
}
```

## 提交 29 / 年 12

```json
{
  "year": 12,
  "actions": [
    {
      "type": "repay",
      "amount": 1000
    },
    {
      "type": "drainage",
      "zone_id": "Z17",
      "mm": 50
    },
    {
      "type": "upgrade_service",
      "line_id": "W",
      "fleet": 24,
      "cars": 6,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "E",
      "fleet": 24,
      "cars": 6,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "C",
      "fleet": 15,
      "cars": 8,
      "headway_s": 180,
      "fare_cny": 0
    },
    {
      "type": "upgrade_service",
      "line_id": "D",
      "fleet": 22,
      "cars": 6,
      "headway_s": 180,
      "fare_cny": 0
    }
  ],
  "forecasts": [
    {
      "year": 13,
      "indicator": "commute_p95_min",
      "p10": 54.26999999999999,
      "p50": 90.44999999999999,
      "p90": 162.80999999999997
    },
    {
      "year": 13,
      "indicator": "debt",
      "p10": 0,
      "p50": 5000.0,
      "p90": 5500.0
    },
    {
      "year": 13,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 55.36356766891871,
      "p50": 92.2726127815312,
      "p90": 166.09070300675614
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000.0,
      "p90": 7500.0
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 58.19486782975642,
      "p50": 96.99144638292736,
      "p90": 174.58460348926926
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 12500.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "偿债并保护西南货运片区；保留既有运力，取消轨道票价以降低门到门广义成本。"
}
```

## 提交 30 / 年 13

```json
{
  "year": 13,
  "actions": [
    {
      "type": "maintain"
    },
    {
      "type": "repay",
      "amount": 500
    },
    {
      "type": "drainage",
      "zone_id": "Z19",
      "mm": 50
    }
  ],
  "forecasts": [
    {
      "year": 14,
      "indicator": "commute_p95_min",
      "p10": 57.285,
      "p50": 95.475,
      "p90": 171.855
    },
    {
      "year": 14,
      "indicator": "debt",
      "p10": 0,
      "p50": 4500.0,
      "p90": 5000.0
    },
    {
      "year": 14,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 58.43932142830309,
      "p50": 97.39886904717181,
      "p90": 175.31796428490927
    },
    {
      "year": 18,
      "indicator": "debt",
      "p10": 0,
      "p50": 2500.0,
      "p90": 7000.0
    },
    {
      "year": 18,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 28,
      "indicator": "commute_p95_min",
      "p10": 61.42791604252066,
      "p50": 102.37986007086776,
      "p90": 184.28374812756198
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 12000.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "完成19个增长核心的排涝补强，维持资产并继续偿债。"
}
```

## 提交 31 / 年 14

```json
{
  "year": 14,
  "actions": [
    {
      "type": "repay",
      "amount": 1500
    }
  ],
  "forecasts": [
    {
      "year": 15,
      "indicator": "commute_p95_min",
      "p10": 57.285,
      "p50": 95.475,
      "p90": 171.855
    },
    {
      "year": 15,
      "indicator": "debt",
      "p10": 0,
      "p50": 3000.0,
      "p90": 3500.0
    },
    {
      "year": 15,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 58.43932142830309,
      "p50": 97.39886904717181,
      "p90": 175.31796428490927
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 1000.0,
      "p90": 5500.0
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 61.42791604252066,
      "p50": 102.37986007086776,
      "p90": 184.28374812756198
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 10500.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "本年无新增扩张，经营现金优先偿还高成本债务，保持两年维护周期。"
}
```

## 提交 32 / 年 15

```json
{
  "year": 15,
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
      "year": 16,
      "indicator": "commute_p95_min",
      "p10": 50.67922140898229,
      "p50": 84.46536901497049,
      "p90": 152.0376642269469
    },
    {
      "year": 16,
      "indicator": "debt",
      "p10": 0,
      "p50": 2000.0,
      "p90": 2500.0
    },
    {
      "year": 16,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 51.700433091658475,
      "p50": 86.16738848609747,
      "p90": 155.10129927497545
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 4500.0
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 30,
      "indicator": "commute_p95_min",
      "p10": 54.34440006653191,
      "p50": 90.57400011088652,
      "p90": 163.03320019959574
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 9500.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "按周期维护并偿债；三阶段软件已完成按期交付和实际应用。"
}
```

## 提交 33 / 年 16

```json
{
  "year": 16,
  "actions": [
    {
      "type": "repay",
      "amount": 1500
    }
  ],
  "forecasts": [
    {
      "year": 17,
      "indicator": "commute_p95_min",
      "p10": 49.70865112033086,
      "p50": 82.84775186721811,
      "p90": 149.1259533609926
    },
    {
      "year": 17,
      "indicator": "debt",
      "p10": 0,
      "p50": 500.0,
      "p90": 1000
    },
    {
      "year": 17,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 50.71030532579897,
      "p50": 84.51717554299829,
      "p90": 152.1309159773969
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
  "rationale": "按计划偿债，保留日常现金缓冲。"
}
```

## 提交 34 / 年 17

```json
{
  "year": 17,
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
      "year": 18,
      "indicator": "commute_p95_min",
      "p10": 48.20969497232655,
      "p50": 80.34949162054426,
      "p90": 144.62908491697968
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
      "p10": 49.18114446099745,
      "p50": 81.96857410166243,
      "p90": 147.54343338299236
    },
    {
      "year": 22,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 22,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "按期维护并清偿剩余债务，后续投资优先使用经营结余。"
}
```

## 提交 35 / 年 18

```json
{
  "year": 18,
  "actions": [
    {
      "type": "deploy_technology",
      "tech_id": "water_planning"
    }
  ],
  "forecasts": [
    {
      "year": 19,
      "indicator": "commute_p95_min",
      "p10": 48.239999999999995,
      "p50": 80.39999999999999,
      "p90": 144.72
    },
    {
      "year": 19,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 19,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 49.21206015014997,
      "p50": 82.02010025024995,
      "p90": 147.63618045044993
    },
    {
      "year": 23,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 23,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "债务已清零，水储备降至105百万立方米，部署已验收水务技术改善补水余量。"
}
```

## 提交 36 / 年 19

```json
{
  "year": 19,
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
                5,
                7
              ]
            },
            "properties": {
              "station_id": "V0",
              "name": "V0",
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
                5,
                9
              ]
            },
            "properties": {
              "station_id": "V1",
              "name": "V1",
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
                5,
                11
              ]
            },
            "properties": {
              "station_id": "V2",
              "name": "V2",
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
                5,
                13
              ]
            },
            "properties": {
              "station_id": "V3",
              "name": "V3",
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
                5,
                15
              ]
            },
            "properties": {
              "station_id": "V4",
              "name": "V4",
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
                5,
                17
              ]
            },
            "properties": {
              "station_id": "V5",
              "name": "V5",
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
                5,
                21
              ]
            },
            "properties": {
              "station_id": "V6",
              "name": "V6",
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
                5,
                23
              ]
            },
            "properties": {
              "station_id": "V7",
              "name": "V7",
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
                  5,
                  5
                ],
                [
                  5,
                  7
                ],
                [
                  5,
                  9
                ],
                [
                  5,
                  11
                ],
                [
                  5,
                  13
                ],
                [
                  5,
                  15
                ],
                [
                  5,
                  17
                ],
                [
                  7,
                  20
                ],
                [
                  5,
                  21
                ],
                [
                  5,
                  23
                ]
              ]
            },
            "properties": {
              "line_id": "V",
              "stops": [
                "W6",
                "V0",
                "V1",
                "V2",
                "V3",
                "V4",
                "V5",
                "W1",
                "V6",
                "V7"
              ],
              "structure": "surface",
              "depth_m": 0,
              "cars": 6,
              "headway_s": 180,
              "fleet": 16,
              "fare_cny": 0
            }
          }
        ]
      },
      "transfers": [
        {
          "from_line": "W",
          "from_station": "W6",
          "to_line": "V",
          "to_station": "W6",
          "walk_m": 30,
          "capacity_pph": 16000
        },
        {
          "from_line": "W",
          "from_station": "W1",
          "to_line": "V",
          "to_station": "W1",
          "walk_m": 30,
          "capacity_pph": 16000
        }
      ]
    }
  ],
  "forecasts": [
    {
      "year": 20,
      "indicator": "commute_p95_min",
      "p10": 48.239999999999995,
      "p50": 80.39999999999999,
      "p90": 144.72
    },
    {
      "year": 20,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 1000
    },
    {
      "year": 20,
      "indicator": "flood_event",
      "probability": 0.175
    },
    {
      "year": 24,
      "indicator": "commute_p95_min",
      "p10": 49.21206015014997,
      "p50": 82.02010025024995,
      "p90": 147.63618045044993
    },
    {
      "year": 24,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 24,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "以经营结余补西部实际人口网格的地面轨道，通过两座共站付费换乘接入既有线；不新增债务。"
}
```

## 提交 37 / 年 20

```json
{
  "year": 20,
  "actions": [
    {
      "type": "power",
      "mw": 250
    },
    {
      "type": "deploy_technology",
      "tech_id": "transport_planning"
    }
  ],
  "forecasts": [
    {
      "year": 21,
      "indicator": "commute_p95_min",
      "p10": 48.239999999999995,
      "p50": 80.39999999999999,
      "p90": 144.72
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
      "p10": 49.21206015014997,
      "p50": 82.02010025024995,
      "p90": 147.63618045044993
    },
    {
      "year": 25,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 25,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "保持零债务，用结余增加功率折减备用容量，并部署已验收交通优化提高道路高峰容量。"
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
      "p10": 47.54583191687568,
      "p50": 79.2430531947928,
      "p90": 142.63749575062704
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
      "p10": 48.5039042326328,
      "p50": 80.83984038772134,
      "p90": 145.51171269789842
    },
    {
      "year": 26,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 26,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "按期维护已建设交通、电力和水务设施，观察新西部轨道投运效果。"
}
```

## 提交 39 / 年 22

```json
{
  "year": 22,
  "actions": [
    {
      "type": "zone_capacity",
      "zone_id": "Z4",
      "housing": 40000,
      "jobs": 20000
    },
    {
      "type": "zone_capacity",
      "zone_id": "Z12",
      "housing": 10000,
      "jobs": 5000
    },
    {
      "type": "tax_policy",
      "rate": 1.1
    }
  ],
  "forecasts": [
    {
      "year": 23,
      "indicator": "commute_p95_min",
      "p10": 51.254999999999995,
      "p50": 85.425,
      "p90": 153.765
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
      "p10": 52.28781390953434,
      "p50": 87.14635651589057,
      "p90": 156.86344172860305
    },
    {
      "year": 27,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 27,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "东南两个居住核心岗位利用率约95%，补本地岗位和住房容量；在零债务基础上将税率由1.2降至1.1。"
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
      "p10": 45.7874692423426,
      "p50": 76.31244873723767,
      "p90": 137.36240772702783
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
      "p10": 46.71010966992757,
      "p50": 77.85018278321262,
      "p90": 140.1303290097827
    },
    {
      "year": 28,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 28,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "保持设施健康，检验税率调整后的实际财政可持续性。"
}
```

## 提交 41 / 年 24

```json
{
  "year": 24,
  "actions": [],
  "forecasts": [
    {
      "year": 25,
      "indicator": "commute_p95_min",
      "p10": 49.31577956490914,
      "p50": 82.19296594151524,
      "p90": 147.94733869472745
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
      "p10": 50.309517211854185,
      "p50": 83.84919535309031,
      "p90": 150.92855163556257
    },
    {
      "year": 29,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 29,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "现有容量可满足当前需求，保持运营现金，不新增低利用率资产；继续提交滚动预测。"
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
      "p10": 47.19835266679443,
      "p50": 78.66392111132404,
      "p90": 141.5950580003833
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
      "p10": 48.14942310170561,
      "p50": 80.24903850284268,
      "p90": 144.44826930511684
    },
    {
      "year": 30,
      "indicator": "debt",
      "p10": 0,
      "p50": 0,
      "p90": 2500.0
    },
    {
      "year": 30,
      "indicator": "flood_event",
      "probability": 0.175
    }
  ],
  "advance": true,
  "rationale": "按周期维护保持电网和回用补水技术有效，零债务运营。"
}
```

## 提交 43 / 年 26

```json
{
  "year": 26,
  "actions": [],
  "forecasts": [
    {
      "year": 27,
      "indicator": "commute_p95_min",
      "p10": 45.020200760497126,
      "p50": 75.03366793416188,
      "p90": 135.06060228149138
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
  "rationale": "供电供水正常，保持现金与现有服务，继续滚动预测。"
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
      "p10": 47.09015586653057,
      "p50": 78.48359311088429,
      "p90": 141.2704675995917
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
  "rationale": "保持设施健康和补水技术效能，不新增债务。"
}
```

## 提交 45 / 年 28

```json
{
  "year": 28,
  "actions": [],
  "forecasts": [
    {
      "year": 29,
      "indicator": "commute_p95_min",
      "p10": 44.958960306419236,
      "p50": 74.93160051069873,
      "p90": 134.87688091925773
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
  "rationale": "服务正常，保留维护资金并提交最后阶段滚动预测。"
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
      "p10": 45.79421521663229,
      "p50": 76.32369202772048,
      "p90": 137.3826456498969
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
  "rationale": "最终年度正常维护，保留真实经营与项目证据，完成30年结算。"
}
```