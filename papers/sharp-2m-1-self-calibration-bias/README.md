# Sharp 2m+1 Self-Calibration, Bias-Free Mode Counting, and Common-Offset Blackout Separation for Rational Stieltjes Responses

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25332258](https://doi.org/10.5281/zenodo.25332258) · [All versions: 10.5281/zenodo.25332257](https://doi.org/10.5281/zenodo.25332257) · [Zenodo record](https://zenodo.org/records/25332258)

**Keywords:** Stieltjes transform, atomic measure recovery, self-calibration, Hankel moment matrices, common offset bias, exact rational certificates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We consider recovering a positive atomic measure μ = ∑_i=1^r w_i δ_r_i supported on [L, U] with r ≤ m distinct atoms and total mass ∑_(i)w_(i) ≤ C < H, together with an unknown common additive command bias b^(*), from rational Stieltjes responses W_(μ)(z_(j) + b^(*)) = (H − (z_(j) + b^(*))S_(μ)(z_(j) + b^(*)))/(A + z_(j) + b^(*)) where S_(μ)(x) = ∑_(i)w_(i)/(x + r_(i)) and 0 < A < L < U. First, we prove that any 2m + 1 distinct admissible commands globally identify (b^(*), μ) for every m ≥ 0, closing the gap to the 2m lower bound under interior assumptions via alternating pole residues and a squared rational test with a global supporting line. Second, we turn this uniqueness theorem into a direct exact algorithm requiring no prior knowledge of the true mode count r: the rank of a transformed signed Hankel matrix yields r = rank H_(m)(T(−y)) − 1 before calibration, and a single nonzero polynomial D(b) of exact degree 2r + 1 isolates all candidate biases. Third, under mixed measurement noise (a, ρ) on the standard benchmark (A = 3, H = 30, C = 20, L = 5, U = 10, ρ = 1/100, a = 2633/178920), we certify strictly distinct global blackout ceilings for independent command shifts (d₁ ∈ (78.60412354253484, 78.60412354253485]) versus a shared additive bias (d₂ ∈ (14463181/125000, 115705449/1000000] = (115.705448,115.705449]), a +47.2% higher ceiling (d₂ − d₁ > 37.1). All discrete and rational certificates are independently checked by a pure standard-library Python exact-arithmetic verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharp-2m-1-self-calibration-bias.pdf](Jung_2026_sharp-2m-1-self-calibration-bias.pdf) | 136,978 | `3286b1420ea8844aed7ebcf38de31bdccfa9374651d28a3f3a966136959cca38` | [Zenodo](https://zenodo.org/records/25332258/files/Jung_2026_sharp-2m-1-self-calibration-bias.pdf?download=1) |
| sharp-2m-1-self-calibration-bias-reproduction-1.0.0.zip | 268,823 | `5859586ec6e5b022d202da9dbbe82d871657b1142f348355f2c8fef913e22680` | [Zenodo](https://zenodo.org/records/25332258/files/sharp-2m-1-self-calibration-bias-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_flag05_vita.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_flag05_vita.py` (-ISB, -ISBO): `PASS [4/4] ALL_PASS (common-bias-self-calibration PURE STDLIB)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25332258](https://doi.org/10.5281/zenodo.25332258) |

## Cite

```bibtex
@misc{jung25332257,
  author = {Jung, Henry Chan},
  title = {Sharp 2m+1 Self-Calibration, Bias-Free Mode Counting, and Common-Offset Blackout Separation for Rational Stieltjes Responses},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25332258}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
