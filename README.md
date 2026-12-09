# Robustness of Responsibility Displacement under Algorithmic Control

**Project 16 · Version 3.0.0 · Reproducible secondary analysis**

Target journal: *Journal of Business Ethics*.

This project reanalyzes two randomized hotel customer-service simulations reported by Jolly, Dunlop, Parker, and Kanse (2026). It asks whether autonomy-restricting instructions increase customer-disadvantaging choices, alter perceived responsibility, and support the proposed mechanism of responsibility displacement.

The assignment effect on customer-disadvantaging choices remains positive across all 30 specifications in the released samples. Study 2 participants assigned to restricting instructions rated themselves less responsible and external actors more responsible. The corrected mediation estimates are smaller and assumption-sensitive. The mediator differs between studies, and Study 2 alone records responsibility separately for four actors.

[Source article](https://doi.org/10.1007/s10551-025-06034-5) · [Source data](https://osf.io/phg82/) · [Executed notebook](notebooks/Project16_Robustness_Kaggle.ipynb) · [Result index](results/v3.0.0/README.md)

## Research questions

| Question | Analysis |
| --- | --- |
| **RQ1. Who is held responsible?** | Joint ordinal contrasts across self, management, software, and designers, alongside maximum-score and co-attribution checks. |
| **RQ2. Are behavioral effects specification-sensitive?** | Published path reproduction and five outcome models under three adjustment or screening choices in each study. |
| **RQ3. Do effects vary across dilemmas or studies?** | Dilemma-level effects, direct heterogeneity tests, and leave-one-out analyses. |
| **RQ4. Do restricting instructions increase recommendation-following more in dilemmas?** | Within-participant comparison of dilemma adherence and common distractor adherence. Two altered Study 2 recommendations are examined separately. |
| **RQ5. How assumption-sensitive is mediation?** | Study-specific ordinal mediator distributions constrained to the observed rating support, plus a separate linear sensitivity analysis for residual confounding. |

See [methods and interpretation](docs/methods.md) for estimands, sample limits, and reproduction details.

## Reproduce

Use Python 3.12. To reproduce using your authorized copies, place the two verified SPSS files in [data/raw](data/README.md), or pass their directory with `--data-dir`. Set up the recorded environment and run:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/verify_release.py
python scripts/reproduce.py
python scripts/verify_release.py --compare runs/v3.0.0/Project16_Figures_and_Tables.zip
```

With Internet access, use `python scripts/reproduce.py --download` to let the notebook obtain and verify the source files directly from OSF. The runner writes an executed notebook and a results archive under `runs/v3.0.0/`. To use Kaggle, import the [same notebook](notebooks/Project16_Robustness_Kaggle.ipynb) into a Python CPU session and follow its opening cell. The notebook runs with direct OSF access or authorized private inputs.

The checked-in [result manifest](results/v3.0.0/manifest.json) records hashes for the executed notebook, source manifest, and release outputs. The comparison command checks numeric table agreement and the regenerated artwork formats. GitHub Actions verifies the release files independently of participant-data access.

## Repository map

| Path | Contents |
| --- | --- |
| [notebooks/](notebooks/) | Executed, portable Jupyter and Kaggle notebook |
| [data/](data/README.md) | Source routes, checksums, variable dictionary, and local raw and derived data folders |
| [results/v3.0.0/](results/v3.0.0/README.md) | 10 PDF figures, 10 CSV tables, EPS alternatives, and the result manifest |
| [scripts/](scripts/) | Headless execution and release verification |
| [CHANGELOG.md](CHANGELOG.md) · [VERSION](VERSION) · [CITATION.cff](CITATION.cff) | Version history and citation metadata |
| [NOTICE.md](NOTICE.md) | License scope, data rights, attribution, and AI-use disclosure |

## Cite and reuse

Cite this software release using [CITATION.cff](CITATION.cff) and cite the source study when using its experimental data or this reanalysis.

> Jolly, A. A., Dunlop, P. D., Parker, S. K., & Kanse, L. (2026). It’s Not My Responsibility: Working with Autonomy-Restricting Algorithms Facilitates Unethical Behavior and Displacement of Responsibility. *Journal of Business Ethics, 203*, 405–424. https://doi.org/10.1007/s10551-025-06034-5

Original code is available under MIT. Original documentation and presentation of aggregate results use CC BY 4.0 to the extent rights are held by the contributors. See [NOTICE.md](NOTICE.md) and [data access and provenance](data/README.md) for the licensing boundary and source terms.
