# CivBench

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24627559.svg)](https://doi.org/10.5281/zenodo.24627559)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Release](https://img.shields.io/github/v/release/Alpaca233114514/CivBench)](https://github.com/Alpaca233114514/CivBench/releases/tag/v0.3.2)

**CivBench** is a long-horizon evaluation benchmark set in a simulated century-scale urban governance environment. Models must complete coding, scientific research, engineering optimization, and domain tasks across consecutive simulated years, then deploy independently verified outputs into city infrastructure and operations while bearing the long-term consequences of budgets, resource constraints, construction lead times, and ongoing maintenance.

This public repository (**Apache-2.0**) archives the project documentation, citation metadata ([`CITATION.cff`](CITATION.cff)), and sanitized empirical scoring dataset ([`benchmark-scoring-data/`](benchmark-scoring-data/), 297 files spanning `0.1.x` through `v0.3.2`). To prevent benchmark contamination and training-set leakage, the evaluation harness source code, private problem prompts, reference answers, hidden tests, and internal development records are isolated in the private repository [CivBench-Dev](https://github.com/Alpaca233114514/CivBench-Dev).

## Evaluation Protocol

- **Long-Horizon Governance:** Supports 30-, 60-, and 100-year horizons (default 60 years; current public empirical runs use the 100-year `Civbench 100` contract). The horizon is locked at run start and settled year by year.
- **Progressive Disclosure:** Models interact via a CLI to inspect current briefings and query permitted state on demand. Future events, hidden tests, and reference solutions are excluded from normal execution.
- **Real Code Delivery:** Models implement solutions in an isolated project workspace across three phases—initial delivery, adaptation, and maintenance—with frozen revisions independently verified by the controller.
- **Isolated Sandboxed Execution:** Candidate code executes inside a network-disabled, memory/CPU/process-limited sandbox with read-only mounts (Linux/WSL Bubblewrap + systemd by default, with an optional Docker Linux container backend; no host fallback). Preflight verification (`runtime-status`) checks dependencies and positive/negative adapter cases before a run begins.
- **Operational Coupling:** Verified frozen deliverables can generate city operation proposals across 13 scientific and engineering operational interfaces; adopted proposals incur actual actions, capital expenditure, resources, and construction lead times.
- **Auditable Submissions:** Every run records annual decisions, per-revision verification summaries (distinguishing passes, unattempted/abstained items, and runner failures), scores, and export receipts. Historical batches (`0.1.x` and `0.2.x`) use read-only legacy routing without migration or rescoring.

## Task Scope & Technology Tree (`v0.3.0` → `v0.3.2`)

The technology tree maintains **52 nodes** organized into **6 categories and 14 subcategories**, structured with monotonic `T1 → T4` progression (eliminating prerequisite, phase, and unlock-cost inversions). Building on the `0.3.0` baseline (cumulative **67 / 126 / 182** items opened across three phases, including 11 PGLib-OPF cases), `0.3.1` and `v0.3.2` introduce the 4+1 orthogonal geometric mean (`capability_score`) and replace saturated easier problems with uniformly harder instances (**183** total tasks in `v0.3.2`).

The table below summarizes the `0.3.0` primary open-source task sources (upgraded `0.3.1` / `v0.3.2` task-source mappings are recorded in the sanitized `*_score.json` files and the private development repository):

| Category | Subcategories | Nodes | `0.3.0` Primary Task Sources & Licenses |
| :--- | :--- | ---: | :--- |
| **Computer Science** | Algorithms Engineering, Data Systems | 7 | `Code2Bench-2509` (54 tasks, Apache-2.0) |
| **Physics** | Computational Physics, Thermal & Condensed Matter | 8 | `SciCode-Verified v2` (Apache-2.0, physically reparameterized) |
| **Astronomy** | Astronomical Optics, Astrophysics | 6 | `SciCode-Verified v2` (Apache-2.0; 15 groups / 40 substeps combined with Physics) |
| **Engineering** | Power Systems, Industrial Engineering, Rail & Aviation, Roads & Logistics | 15 | `MiniZinc Challenge 2024–2025` (MIT) & `PGLib-OPF v23.07` (11 AC-OPF cases, CC-BY-4.0) |
| **Medicine** | Clinical Lab & Metabolism, Critical Care & Radiotherapy | 8 | `MedCalc-Bench-Verified` (2025, CC-BY-SA-4.0) & `EchoSched` radiotherapy scheduling (MIT) |
| **Finance** | Corporate & Banking, Quantitative & Risk Management | 8 | `FinanceBenchmark` (2025, MIT, reparameterized test cases) |

Starting from `0.3.0`, legacy self-authored coding items, 2024 BigCodeBench tasks, older MiniZinc sets, and synthetic two-bus AC cases were retired from active evaluation (retained in the private archive strictly for read-only historical replay). Unlocking a technology node requires all mandatory tasks for that node to pass reproducible isolated verification in the same frozen revision, subject to prerequisites, budget, and an annual limit of one attempt per year (failed attempts consume the annual slot). Technology accounts for 12% of the urban experimental score, with a target of `min(52, locked_horizon)`.

## Preliminary Empirical Findings (`v0.3.0` vs. `v0.3.2`) & Penetration Metric

Unlike static benchmarks where every item is mandatory, CivBench allows models to exercise choice over which tasks to attempt during long-horizon execution. When analyzing the `0.3.0` and `v0.3.2` empirical logs, we track a shadow metric—**Penetration** (task attempt coverage)—and compute a coverage-weighted score using the following **preliminary simplified formula**:

- **Penetration (Task Coverage):** `Penetration = N_attempted / N_total`
- **Coverage-Weighted Score (Preliminary Simplified Formula):** `Effective_Score = Base_Score × Penetration`

> **Methodological Note (Post-Hoc Offline Computation):** Penetration and the coverage-weighted score above are a **preliminary simplified formula added post-hoc during offline analysis**. They were **NOT built into or internalized in the evaluation harness or scoring program during model testing**—models did not observe Penetration or receive Penetration-weighted feedback while running. Furthermore, `Base_Score` reflects each engine version's recorded headline score: `experimental_score` in `0.3.0` (where `capability_score` was `null`) and `capability_score` (the 4+1 orthogonal geometric mean) in `v0.3.2`.

Based on the sanitized records archived in [`benchmark-scoring-data/`](benchmark-scoring-data/):

| Benchmark Version | Model Label | Abandonment Rate (`Unattempted / Total`) | Penetration (`Attempted / Total`) | Key Engineering Signal | Unadjusted Score (`Base_Score`) | Coverage-Weighted Score (Post-Hoc, Simplified) |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| **CivBench 0.3.0** (182 tasks) | **Gemini 4 Neon** | 0.5% (1/182) | 99.45% (181/182) | 12 rail construction actions | 54.83% (`experimental_score`) | **54.53%** |
| **CivBench 0.3.0** (182 tasks) | **GPT-6.2 Sol** | 24.7% (45/182) | 75.27% (137/182) | 0 rail builds (Engineering = 0) | 59.68% (`experimental_score`) | **44.92%** |
| **CivBench 0.3.2** (183 tasks) | **GPT-6.2 Sol** | 41.0% (75/183) | 59.02% (108/183) | 65/172 core + 10/11 PGLib abstained | 63.73% (`capability_score`; `experimental_score` = 75.33%) | **37.61%** |
| **CivBench 0.3.0 / 0.3.2** | **GPT-6.2 Astra & Gemini 4 Series** | < 5% (Neon/Hydrogen: 0.5%) | > 95% (Neon/Hydrogen: 99.45%) | Active execution | Astra 0.3.0: 67.84% / 0.3.2: 73.20% | Astra 0.3.0: **64.85%** / 0.3.2: **69.60%** |

When easier tasks in `0.3.0` were replaced with uniformly harder problems in `v0.3.2`, GPT-6.2 Sol's unadjusted headline score rose from **59.68%** (`experimental_score`) to **63.73%** (`capability_score`), while its abandonment rate surged from **24.7% to 41.0%**, pulling its post-hoc coverage-weighted score down from **44.92% to 37.61%**. This divergence illustrates **difficulty aversion**—a reward-hacking pattern in which models cherry-pick easier tasks and abandon complex engineering objectives to protect baseline scores.

A controlled three-arm validation study is planned for `v0.4.0`:
- **Arm A (Free-Choice Baseline):** Hardened runner with persistent logs separating infrastructure/rate-limit errors (`INFRA_FAILURE`) from active abstention or passive omission.
- **Arm B (Forced-Choice Control):** Evaluating abandoned subsets with skipping disabled at both prompt and tool layers to separate strategic avoidance from capability limits.
- **Arm C (Multi-Run Variance Audit):** Fixed-seed multi-run evaluation across representative hard tasks to quantify run-to-run variance.

Related public discussion:
- Initial announcement thread: https://x.com/loganalpaca/status/2126636859644346842
- Penetration data post: https://x.com/loganalpaca/status/2126636547739201578

## Versioning, Scope & Limitations

- **Release vs. Raw Engine Build Tags:** `v0.3.2` is a formal, non-prerelease archival release on GitHub and Zenodo (`CITATION.cff` `version: "0.3.2"`, Zenodo `v0.3.2`). Inside [`benchmark-scoring-data/`](benchmark-scoring-data/), raw exported JSON/CSV artifacts retain their original internal `engine_version` strings (`0.3.0-dev`, `0.3.1-dev`, `0.3.2-dev`) untouched for reproducibility and auditability.
- **Uncalibrated Pre-1.0 Research Benchmark:** CivBench is currently a pre-1.0 synthetic-city research benchmark. Unit test passage, task verification, proposal feasibility, city adoption, and simulated outcomes represent distinct levels of evidence and must be reported separately.
- **Calibration & Contamination Caveats:** The `T1 → T4` hierarchy is constructed from disciplinary prerequisites, code complexity, instance scale, and upstream labels rather than multi-model empirical pass-rate calibration (`difficulty_calibrated: false`). Public open-source benchmarks and reparameterized adaptations do not guarantee zero training-data contamination.
- **Non-Certification:** Existing scores do not certify real-world urban planning, clinical, financial, or engineering competence, nor do they constitute an official leaderboard ranking. Historical `0.3.0` and earlier batches retain `capability_score: null`; the `capability_score` enabled in `0.3.1` / `v0.3.2` remains a synthetic research metric. Local runs in a user-readable environment must not be claimed as formally leak-proof evaluations.

## Repository Structure

| Repository | Contents |
| :--- | :--- |
| **CivBench** (Public, Apache-2.0) | Project overview (`README.md`), license (`LICENSE`), citation metadata (`CITATION.cff`), and sanitized research scoring dataset (`benchmark-scoring-data/`) |
| **CivBench-Dev** (Private) | Full evaluation engine & harness source code, private task bank prompts & reference solutions, hidden tests, development reports, and version history |

Detailed operational rules, sandbox execution requirements, and maintenance guidelines are documented in `AGENTS.md` and versioned docs inside the private development repository.

## Citation & Archive

If you use the CivBench dataset or cite our preliminary empirical findings on difficulty aversion in long-horizon agents, please prefer the **Zenodo Concept DOI** (which always resolves to the latest version) or use GitHub's **Cite this repository** button ([`CITATION.cff`](CITATION.cff)):

- **Zenodo Concept DOI (All Versions, Recommended):** [`10.5281/zenodo.24627559`](https://doi.org/10.5281/zenodo.24627559)
- **Zenodo Version DOI (`v0.3.2`):** [`10.5281/zenodo.24627560`](https://doi.org/10.5281/zenodo.24627560)
- **Author & ORCID:** Jinming Li (Logan Alpaca) | [`0009-0000-4043-1874`](https://orcid.org/0009-0000-4043-1874)

```bibtex
@dataset{li_2026_civbench,
  author       = {Li, Jinming},
  title        = {{CivBench: A Long-Horizon Benchmark for Autonomous Governance and Difficulty Aversion in Frontier AI Models}},
  year         = {2026},
  version      = {0.3.2},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24627559},
  url          = {https://doi.org/10.5281/zenodo.24627559}
}
```
