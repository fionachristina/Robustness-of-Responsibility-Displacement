# Project 16 v3.0.0

This release is the reproducibility package for the revised, five-question secondary analysis targeting the *Journal of Business Ethics*.

## Release contents

- Executed Kaggle and Jupyter notebook
- Ten aggregate CSV tables and ten vector figures with EPS alternatives
- Source manifest with SHA-256 digests and local data folder structure
- Pinned Python 3.12 environment, headless runner, and artifact verification
- Citation metadata, change history, and licenses with third-party exclusions

## Versioning

The release branch is `release/v3.0.0` and the annotated tag is `v3.0.0`. It builds on the original GitHub `main` commit `5ba323ba84f4ad4e91caa0acbb6cc65a229951ef`. Earlier Git history and the original `v1.0.0` tag are retained in the upstream repository.

Major versions identify changes to research questions, analytical definitions, or output structure. Minor versions add compatible methods or outputs. Patch versions document corrections and packaging changes. Update `VERSION`, `CITATION.cff`, the result manifest, and the changelog together before tagging a release.

## Verification

The executed notebook was verified under Python 3.12 with the recorded package versions. The author also reported a successful Kaggle run. The release’s headless runner was exercised against the verified source files, and all ten regenerated tables matched the release within numerical tolerance. Use the root README commands to verify the archive contents or rerun the analysis.

The source ZIP is the complete release tree. The accompanying Git bundle is incremental and applies to an existing checkout of this repository. Verify and import it from an up-to-date clone:

```bash
git bundle verify /path/to/Project16_v3.0.0.bundle
git fetch /path/to/Project16_v3.0.0.bundle \
  refs/heads/release/v3.0.0:refs/heads/release/v3.0.0 \
  refs/tags/v3.0.0:refs/tags/v3.0.0
git switch release/v3.0.0
```
