# Straight and two-leg paths for scalar-map localisation with constant measurement bias

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25638302](https://doi.org/10.5281/zenodo.25638302) · [All versions: 10.5281/zenodo.24748759](https://doi.org/10.5281/zenodo.24748759) · [Zenodo record](https://zenodo.org/records/25638302) · [한국어](README_KO.md)

**Keywords:** scalar-map localisation, Fisher information, constant measurement bias, path covariance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the scalar-map localisation problem with constant measurement bias posed by O’Leary et al. in Section VI of their cubic-law preprint, one straight-path example at length 1/100,000 has centred information whose determinant-to-trace ratio agrees with its quintic benchmark to relative error less than 10⁻⁴. Three rational two-leg paths have least Hessian-weighted covariance eigenvalues 12/25,300/169 and 300/289. For isotropic Hessian weighting (|λ₁| = |λ₂| = 1), we further prove that symmetric four-leg piecewise-linear unit-length paths strictly surpass the two-leg benchmark 1/60: three rational Pythagorean four-leg paths attain least covariance eigenvalues 1,533,603/89,888,000, 27,941/1,620,000 and 344,644/19,921,875 (≈ 0.017300 > 1/60). Centring reduces all of these evaluations to polynomial integrals, which the accompanying program checks over the rationals. O’Leary et al. establish the unbiased cubic law in Theorem 1 and identify generic quintic scaling for biased straight paths in Section V. We further prove a universal Fourier–Wirtinger upper bound λ_(min)(H₀C[γ̃]H₀) ≤ λ₂²/[π²(1 + 4ρ²)] for every rectifiable unit-length path, which reduces the isotropic ceiling from 1/24 to 1/(5π²) < 1/49 (≈ 0.020264) and matches the 1 + 4ρ² denominator of the two-leg family up to the constant factor 12/π², while a symmetric rational six-leg path lifts the isotropic lower bound to 78,067/4,439,040 (≈ 0.017586), narrowing the open isotropic window ninefold to [78,067/4,439,040, 1/(5π²)].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_gaia-biased-short-path-localization.pdf](Jung_2026_gaia-biased-short-path-localization.pdf) | 117,874 | `e474d1d27b31441b88f6026acf66c78ef56f1e7fac0137b4e038393a49acb959` | [Zenodo](https://zenodo.org/records/25638302/files/Jung_2026_gaia-biased-short-path-localization.pdf?download=1) |
| gaia-biased-short-path-localization-reproduction-1.0.3.zip | 133,296 | `e6e70f903ffa0bcc4214b345ca30cb5ea0fe1e30e9cb96d9ded6556e16dd76d4` | [Zenodo](https://zenodo.org/records/25638302/files/gaia-biased-short-path-localization-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_biased_localization_20261202.py` (-ISB, -ISBO): `GAIA_BIASED_PASS checks=32 fails=0 straight_order=L5_1_720 isotropic_v=1/60 isotropic_4leg=344644/19921875 isotropic_6le`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25638302](https://doi.org/10.5281/zenodo.25638302) |

## Cite

```bibtex
@misc{jung24748759,
  author = {Jung, Henry Chan},
  title = {Straight and two-leg paths for scalar-map localisation with constant measurement bias},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25638302}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
