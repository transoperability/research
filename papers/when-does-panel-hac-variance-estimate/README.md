# When Does a Panel HAC Variance Estimate Turn Negative, and How Do You Repair It?

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-28 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25707135](https://doi.org/10.5281/zenodo.25707135) · [All versions: 10.5281/zenodo.25342428](https://doi.org/10.5281/zenodo.25342428) · [Zenodo record](https://zenodo.org/records/25707135)

**Keywords:** Panel HAC variance, Grouped heterogeneity, Fejer sum-of-squares, Positive semidefiniteness, Incidental-parameter bias, B2AGI, Transoperability, Theory of Transoperability, ToT, Fej\'er sum-of-squares

## Abstract

Hahn, Liao, Menzel, Vuong, and Zhou (arXiv:2612.22043v1, 2026) introduce a Bartlett-kernel heteroskedasticity and autocorrelation consistent (HAC) variance estimator for panel models with grouped heterogeneity that replaces Newey–West’s uniform T⁻¹ lag scaling with the unbiased autocovariance divisor (T − |j|)⁻¹ alongside regularized centering (T + L)^-1∑_t=1^T u_t. At T = 4 and k = 2 the score (1, −1, −1, 1) sums to zero, so every centering shift leaves it unchanged; its estimated variance is −1/9. This scaling breaks positive semidefiniteness (PSD): we give exact negative witnesses at (T, k) = (3, 1) (uncentered: u = (5, −7, 5) yields −2 < 0, whereas centered scores at (T, k, L) = (3, 1, 0) remain nonnegative), (4, 2) (zero-sum: u = (1, −1, −1, 1) yields −1/9 < 0 for all L ≥ 0), and (6, 4) (zero-sum: u = (2, 1, −1, −2, −1, 1) yields −1/50 < 0 for all L ≥ 0); we prove indefiniteness for k = 1 at every T ≥ 3; and an exact inertia computation shows the weight matrix is indefinite at every intermediate bandwidth 1 ≤ k ≤ T − 2 for all 2 ≤ T ≤ 16. While full-lag k = T − 1 masks the defect via an exact algebraic cancellation that collapses the weight matrix to (1/T)11^(⊤), intermediate bandwidths in Algorithm A Step 3 (analytical bias correction, which has no eigenvalue floor) can directly inject negative variance estimates. Replacing (T − |j|)⁻¹ by T⁻¹ restores a universal sliding-window Fejér sum-of-squares identity for all T, k, L, u and for integer 0 ≤ k ≤ T − 1 and L ≥ 0, the difference in the white-noise factors is (T + 2L)k(k + 2)/[3T(T + L)²], which vanishes for k = 0 and is positive for k ≥ 1 in this range. On the US Traffic Fatalities panel (n = 48, T = 7, k = 4), the (T − |j|)⁻¹ estimator turns negative in 4/48 states for nuisance scores and 2/48 to 6/48 states for orthogonalized scores, versus 0/48 under the repaired T⁻¹ Fejér estimator. The algebraic identities and sign witnesses are formally proved at the algebraic level in pure-init Lean 4 (over integer score vectors and integer clearing denominators D ≥ 1, with exact scope detailed in Section 5), and the expectation computations, theorems, and empirical counts are verified in float-free ISO C99 and exact-rational Python.

Open question. Extending the universal Fejér sum-of-squares identity and attenuation dominance law to multivariate score vectors U_(i, t) ∈ ℝ^(d_(θ)) and higher-order flat-top kernels.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_when-does-panel-hac-variance-estimate.pdf |  | `935347852707f9ba59b879fe43fafaba0b1c6c0edc472def290bd3fb726a9d53` | [Zenodo](https://zenodo.org/records/25707135/files/Jung_2026_when-does-panel-hac-variance-estimate.pdf?download=1) |
| when-does-panel-hac-variance-estimate-reproduction-1.0.1.zip |  | `f20a172d83196b87df7a49428a142bfc5ec04f1fd8d335a02ebffff2f6351501` | [Zenodo](https://zenodo.org/records/25707135/files/when-does-panel-hac-variance-estimate-reproduction-1.0.1.zip?download=1) |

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
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25707135](https://doi.org/10.5281/zenodo.25707135) |

## Cite

```bibtex
@misc{jung25342428,
  author = {Jung, Henry Chan},
  title = {When Does a Panel HAC Variance Estimate Turn Negative, and How Do You Repair It?},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25707135}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
