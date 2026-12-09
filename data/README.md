# Data access and provenance

The input consists of the two author-released SPSS analytic files linked by Jolly et al. (2026). See the [publisher article](https://doi.org/10.1007/s10551-025-06034-5) and the [authors’ OSF project](https://osf.io/phg82/). The per-file view-only download links and expected SHA-256 digests are recorded in [source_manifest.csv](source_manifest.csv).

| Study | Author filename | Accepted local alias | Analysis sample |
| --- | --- | --- | ---: |
| 1 | `Experiment 1 for OSF.sav` | `study1.sav` | 276 |
| 2 | `Experiment 2 for OSF.sav` | `study2.sav` | 256 |

- Place authorized local copies in `data/raw/`. Both inputs must match the manifest byte for byte. The runner and notebook both verify their digests.
- The notebook can fetch source files directly and holds such downloads in a temporary directory. The command-line runner requires `--download` for direct access when no local input is supplied.
- `data/processed/` is reserved for local derived files and is ignored by Git. This release publishes the aggregate results under [results/v3.0.0](../results/v3.0.0/).
- The deposit provides view-only download access. A project-level license granting redistribution of these SPSS files has not been verified. Obtain the files from the original deposit and check its reuse terms or contact the authors before redistributing source materials. The repository licenses apply to the deliverables listed in [NOTICE.md](../NOTICE.md).

## Scope

The release contains the screened analytic samples. It supports study and arm contrasts, dilemma choices, responsibility ratings, and the reported checks recorded for retained participants. It cannot characterize all excluded participants or reconstruct screening rules requiring their records. See [the data dictionary](dictionary.md) for variable roles and coding.
