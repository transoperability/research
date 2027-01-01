# When Does a Panel HAC Variance Estimate Turn Negative, and How Do You Repair It?

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-18 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25342429](https://doi.org/10.5281/zenodo.25342429) · [All versions: 10.5281/zenodo.25342428](https://doi.org/10.5281/zenodo.25342428) · [Zenodo record](https://zenodo.org/records/25342429)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, Panel HAC variance, Grouped heterogeneity, Fej\'er sum-of-squares, Positive semidefiniteness, Incidental-parameter bias, ToT.\par}

## Abstract

Hahn, Liao, Menzel, Vuong, and Zhou (arXiv:2612.22043v1, 2026) introduce a Bartlett-kernel heteroskedasticity and autocorrelation consistent (HAC) variance estimator for panel models with grouped heterogeneity that replaces Newey–West’s uniform T⁻¹ lag scaling with the unbiased autocovariance divisor (T − |j|)⁻¹ alongside regularized centering (T + L)^-1∑_t=1^T u_t. We prove that this (T − |j|)⁻¹ scaling breaks positive semidefiniteness (PSD) at intermediate bandwidths 1 ≤ k ≤ T − 2, illustrated by exact witnesses at (T, k) = (3, 1) (uncentered: u = (5, −7, 5) yields −2 < 0), (4, 2) (zero-sum: u = (1, −1, −1, 1) yields −1/9 < 0 for all L ≥ 0), and (6, 4) (zero-sum: u = (2, 1, −1, −2, −1, 1) yields −1/50 < 0 for all L ≥ 0). While full-lag k = T − 1 masks the defect via an exact algebraic cancellation that collapses the weight matrix to (1/T)11^(⊤), intermediate bandwidths in Algorithm A Step 3 (analytical bias correction, which has no eigenvalue floor) can directly inject negative variance estimates. Replacing (T − |j|)⁻¹ by T⁻¹ restores a universal sliding-window Fejér sum-of-squares identity for all T, k, L, u and strictly dominates the (T − |j|)⁻¹ white-noise attenuation factor by (T + 2L)k(k + 2)/(3T(T + L)²) ≥ 0. On the US Traffic Fatalities panel (n = 48, T = 7, k = 4), the (T − |j|)⁻¹ estimator turns negative in 4/48 states for nuisance scores and 2/48 to 6/48 states for orthogonalized scores, versus 0/48 under the repaired T⁻¹ Fejér estimator. All theorems are machine-checked in pure-init Lean 4 and independently verified in float-free ISO C99 and exact-rational Python.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_when-does-panel-hac-variance-estimate.pdf](Jung_2026_when-does-panel-hac-variance-estimate.pdf) | 109,773 | `c0ce2140e8e4f29ff8ddb2cf925e2666c1ec3c618e609f2e491b9137560188cd` | [Zenodo](https://zenodo.org/records/25342429/files/Jung_2026_when-does-panel-hac-variance-estimate.pdf?download=1) |
| when-does-panel-hac-variance-estimate-reproduction-1.0.0.zip | 133,112 | `cdcb971bf5e47a6fc9de10360b512cd2fd1129fdcaa2f20e556db309f7ccb19e` | [Zenodo](https://zenodo.org/records/25342429/files/when-does-panel-hac-variance-estimate-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `Oikos15GroupedPanelHac.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `fatalities_panel_1982_1988.tsv`, `paper`, `verify_flag10_oikos15.py`, `verify_oikos15_c99.c`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Oikos15GroupedPanelHac.lean`: `'Oikos15GroupedPanelHac.fatalities_wyoming_ortho_score_split' does not depend on any axioms`
- `verify_oikos15_c99.c` (-O0, -O3): `C_VERIFY_STATUS=PASS checks=14 fails=0 float_ops=0`
- `verify_flag10_oikos15.py` (-ISB, -ISBO): `PY_VERIFY_STATUS=PASS checks=14 fails=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-18 | [10.5281/zenodo.25342429](https://doi.org/10.5281/zenodo.25342429) |

## Cite

```bibtex
@misc{jung25342428,
  author = {Jung, Henry Chan},
  title = {When Does a Panel HAC Variance Estimate Turn Negative, and How Do You Repair It?},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25342429}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
