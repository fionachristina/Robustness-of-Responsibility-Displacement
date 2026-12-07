# Robustness of Responsibility Displacement under Algorithmic Control

**Project 16 | Version 2 | Secondary analysis and reproducibility study**

**Status:** Executed research notebook; manuscript preparation and final statistical validation pending.  
**Target journal:** *Journal of Business Ethics* (not accepted or published).  
**Implementation:** Python / Jupyter / Kaggle.

[Executed Kaggle notebook](https://www.kaggle.com/code/fionachristina/robust-analysisv2?scriptVersionId=379337281) · [Original article](https://doi.org/10.1007/s10551-025-06034-5) · [Original OSF project](https://osf.io/phg82/)

## Overview

This project reconstructs published regression paths and examines the robustness of responsibility attribution and unethical behaviour under autonomy-restricting versus autonomy-affording algorithms. It uses the released analytic samples from two experiments reported by Jolly, Dunlop, Parker and Kanse in *It’s Not My Responsibility: Working with Autonomy-Restricting Algorithms Facilitates Unethical Behavior and Displacement of Responsibility*.

The secondary analyses investigate whether conclusions depend on statistical specification, the operationalization of external responsibility, the actor receiving responsibility, and the experimental dilemma or study. The notebook separates reconstruction of original findings (Part A) from new exploratory secondary analyses (Part B). The latter were not preregistered.

## Research questions and methods

| Research question | Implemented analysis |
| --- | --- |
| RQ1 — Statistical robustness | Negative-binomial and Poisson count regression, honesty–humility adjustment, participant-clustered logistic GEE with dilemma effects. |
| RQ2 — Responsibility measurement | T1/T2 actor-specific contrasts, paired actor comparisons, Gaussian GEE actor × condition tests, maximum versus mean external attribution, tie-aware maximum attribution and baseline-adjusted displacement regressions. |
| RQ3 — Consistency across dilemmas and studies | Choice proportions, Wilson intervals, risk differences, condition × dilemma and condition × study logistic GEE tests. |
| RQ4 — Indirect-path sensitivity | OLS mediator equations, negative-binomial outcome equations, participant-level bootstrap with convergence auditing and alternative external attribution measures. |

Part A reconstructs Study 1 and Study 2 regression paths and Study 2 baseline-adjusted Time 2 responsibility equations. These are equation-wise Python fits, not exact reproductions of the original Mplus joint SEM likelihood, residual structure or global fit statistics.

## Data and provenance

The source data are associated with the original study's [OSF project](https://osf.io/phg82/). Obtain the SPSS files from an authorized source and verify access, reuse and redistribution conditions before sharing them. Raw participant data are not included in this README deliverable.

| Sample audit | Study 1 | Study 2 |
| --- | ---: | ---: |
| Participants | 276 | 256 |
| Restricted autonomy | 136 | 132 |
| Affording autonomy | 140 | 124 |
| Missing key outcomes | 0 | 0 |
| Reconstructed count mismatches | 0 | 0 |

The outcome is the number of unethical choices across four dilemmas (0–4): booking fee, checkout, points and wrong room. Study 1 uses `Condition` 0 for restricted and 1 for affording; Study 2 uses 1 for restricted and 2 for affording. The notebook harmonizes these into `restricted` and `affording` indicators and checks reconstructed counts against `UnethicalCount`.

Study 1 uses the T1 broad responsibility composite. Study 2 uses self, managers/executives, algorithm and designer ratings at T1 and T2; external attribution is summarized using the maximum or mean of the three external ratings. Maximum ties are retained and fractional shares allocate equal weight among tied actors.

## Project files

```text
robust-analysisv2.ipynb        # Executed Version 2 notebook
README.md                     # Project documentation
project16_results.zip         # Generated output archive
data/raw/                     # Local working copies (not distributed here)
  study1.sav
  study2.sav
project16_results/            # Generated tables, figures and output guide
```

## Reproduce on Kaggle

1. Open or import `robust-analysisv2.ipynb` into Kaggle.
2. Attach the authorized dataset containing `Experiment 1 for OSF.sav` and `Experiment 2 for OSF.sav`.
3. The current notebook expects the following exact input directory:

   ```text
   /kaggle/input/datasets/fionachristina/responsibility-displacement-research-data/
   ```

   If Kaggle mounts your authorized copy elsewhere, update only `source_dir` in the copy cell. The notebook copies the two files into `data/raw/study1.sav` and `data/raw/study2.sav` relative to the working directory.
4. Run all cells in order in a fresh session. The notebook attempts to install `pyreadstat` if absent; internet access or a preinstalled package may be necessary.
5. For a smoke test, temporarily set `BOOT_TARGET = 100`. Restore the full settings before generating research results.
6. Download `/kaggle/working/project16_results.zip` and the executed notebook. Check the audit tables and warnings before interpreting results. Use a fresh output directory to avoid packaging stale files.

For local Jupyter execution, supply the two authorized files in `data/raw/` and skip the Kaggle discovery/copy cells. Install the dependencies in a compatible Python environment first.

## Environment

Versions recorded in the supplied executed run (`v2_environment.csv`):

| Package | Version |
| --- | --- |
| numpy | 2.1.3 |
| pandas | 2.3.3 |
| scipy | 1.16.3 |
| statsmodels | 0.15.0 |
| pyreadstat | 1.3.8 |
| matplotlib | 3.10.0 |

Jupyter and `tqdm` are also used. The recorded versions describe the executed environment, not a fully locked dependency specification; availability of the exact statsmodels build should be checked when recreating the environment.

## Bootstrap and reproducibility

```python
BOOT_TARGET = 10_000
BOOT_SECONDS_PER_MEDIATOR = 900
BOOT_SEED = 20261102
```

The bootstrap uses participant resampling and fallback optimizers. The primary reported intervals use converged draws; all-first-finite intervals are diagnostic sensitivity estimates. Bias-corrected intervals (not BCa) are also exported. Set the time cap to `None` if necessary to permit all requested draws.

The supplied Version 2 run attempted 40,000 draws across four specifications, with 39,998 converged (99.995%), 32 fallback convergence successes and no runtime cap reached. Total recorded bootstrap time was approximately 14.5 minutes; runtime depends on hardware and software. Optimizer-reported convergence does not establish global optimality or model adequacy.

SHA-256 data checksums and package versions are exported alongside results.

## Results and output dictionary

The supplied archive contains 31 files. Figures are exported as both PNG and PDF.

| Output | Contents |
| --- | --- |
| `data_audit.csv` | Sample sizes, condition counts, missing outcomes and count reconciliation |
| `replication_path_coefficients.csv` | Reconstructed regression paths |
| `replication_published_comparison.csv` | Selected published versus reconstructed coefficients |
| `replication_indirect_points.csv` | Reconstructed indirect-path point estimates |
| `replication_indirect_bootstrap_comparison.csv` | Bootstrap comparison with published intervals |
| `rq1_model_robustness.csv` | Alternative count and item-level models |
| `rq2_actor_responsibility.csv` | Actor-specific and maximum attribution contrasts |
| `rq2_paired_actor_comparisons.csv` | Within-participant actor comparisons |
| `rq2_actor_gee.csv` | Repeated-measures GEE coefficients |
| `rq2_actor_interactions.csv` | Actor × condition tests |
| `rq2_maximum_attribution.csv` | Maximum attribution shares and ties |
| `rq2_maximum_mean_comparison.csv` | Maximum versus mean condition contrasts |
| `rq2_baseline_adjusted_actor_models.csv` | T2 displacement regressions |
| `rq3_dilemma_effects.csv` | Dilemma-specific rates and risk differences |
| `rq3_interaction_coefficients.csv` | Interaction model coefficients |
| `rq3_interaction_tests.csv` | Formal interaction tests |
| `rq4_mediation_sensitivity.csv` | Indirect indices, intervals and convergence summaries |
| `rq4_bootstrap_draw_audit.csv` | Per-draw bootstrap diagnostics |
| `v2_data_checksums.csv` | Input file fingerprints |
| `v2_environment.csv` | Recorded package versions |
| `README.txt` | Automatically generated results guide |

Figure basenames:

- `figure1_rq1_robustness`
- `figure2_rq2_actor_attribution`
- `figure2b_maximum_attribution`
- `figure3_rq3_dilemma_effects`
- `figure4_rq4_mediation_sensitivity`

## Interpretation and limitations

The executed analyses support a robust directional behavioural effect across the tested specifications. The exploratory indirect-path results distinguish self-responsibility from external attribution: only the Study 2 self-responsibility index has a converged-only percentile interval excluding zero. These product-of-coefficients indices are assumption-dependent and are not established causal mediation effects.

IRRs and ORs represent different estimands. Nonsignificant interaction tests do not establish equivalence. A significant coefficient in one responsibility model and a nonsignificant coefficient in another does not establish a difference between coefficients. The Gaussian GEE treats responsibility ratings as approximately interval-scaled. Released samples do not permit sensitivity analyses of excluded participants.

## Remaining validation before submission

- Direct paired comparisons of baseline-adjusted displacement coefficients and indirect-path indices across measurement definitions.
- Complete multiplicity adjustment for secondary displacement tests.
- Model adequacy, influence and GEE convergence diagnostics.
- Verify original Mplus syntax and document differences in replication estimates and intervals.
- Fresh-session reproduction, dependency locking and confirmation of data reuse permissions.

These are planned validation tasks, not features already implemented in Version 2. Publication readiness and acceptance have not been established.

## Citation and reuse

Original research: Jolly, Dunlop, Parker & Kanse. *It’s Not My Responsibility: Working with Autonomy-Restricting Algorithms Facilitates Unethical Behavior and Displacement of Responsibility*. Journal of Business Ethics. https://doi.org/10.1007/s10551-025-06034-5

When referencing this secondary analysis, identify Project 16, Version 2 and the exact [Kaggle notebook version](https://www.kaggle.com/code/fionachristina/robust-analysisv2?scriptVersionId=379337281). A formal manuscript citation can be added when available.

No new code license is asserted here. Confirm the repository owner's chosen license and the original data's separate reuse terms before redistribution. This secondary analysis is distinct from the original study and does not imply endorsement by its authors or the target journal.
