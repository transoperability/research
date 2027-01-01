# Modulation-Threshold Quartet Breakdown and Asymmetric Saddle Creation in C12 Half-Twisted Grids at wz=1e8

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25641058](https://doi.org/10.5281/zenodo.25641058) · [All versions: 10.5281/zenodo.25510495](https://doi.org/10.5281/zenodo.25510495) · [Zenodo record](https://zenodo.org/records/25641058)

**Keywords:** discrete Morse theory, twisted torus, graph Laplacian, saddle creation, exact integer verification, Davis-Kahan bound, cubical lower-star link, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work on even-width C₁₂ half-twisted toroidal grids examined a four-mode perfect C₂₄ quartet at shifted indices {idx₀, idx₀ + 1, idx₀ + 2, idx₀ + 3} (idx_0=(1)/(2)mk) in the fiber-dominated limit w_(z, base) = 10⁸. Here we probe the breakdown boundary of this quartet by scaling the deterministic in-plane weight-modulation amplitude μ ≥ 1 while holding w_(h, base) = w_(v, base) = 10000 and w_(z, base) = 10⁸. In the exploratory sweep, pure base anisotropy (w_(v, base) → 0 at μ = 1) never breaks the quartet on (4, 3), whereas increasing μ triggers a staged collapse: even-offset modes (idx₀ + 2 first, then idx₀) fail via cancelling (c₁, c₂) saddle-pair births while odd-offset partners (idx₀ + 1, idx₀ + 3) stay doubly perfect (1, 3, 3, 1) up to μ = 5000 in the exploratory sweep of Table 3 (certified witnesses are those of Table 1). Moreover, on (4, 3) the cubical lower-star link exhibits asymmetric sign-flip breaking: (1, 5, 5, 1)/(1, 4, 4, 1) at μ = 2500 (idx = 8) and one-sided perfection (1, 4, 4, 1)/(1, 3, 3, 1) at μ = 4000 (idx = 6). A pure-stdlib, zero-float integer verifier certifies all 8 bracketing witnesses on (4, 3) and (4, 4) via scaled LDL^(T) inertia (S = 2¹²⁰), exact rational Rayleigh residuals, and 3D cubical lower-star link Morse counts. The counts are those of the exact eigenmodes: with ∥v∥₂ ≈ 10¹², residual ∥Lv − λ_(R)v∥₂/∥v∥₂ ≤ 9.5 × 10⁻⁴ (certified strictly below 10⁻³) and spectral gap at least min (λ_(R) − lo, hi − λ_(R)) ≥ 5562 from the brackets, Davis–Kahan gives sin θ ≤ 1.7 × 10⁻⁷, so every cube-neighbour difference of the exact eigenvector differs from that of v/∥v∥₂ by at most 2√(2)θ≤ 4.8× 10^-7 < d_min/|v|_2 (minimum margin factor 2.88×); hence all lower-star sign patterns, and therefore the Morse counts, coincide.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| modulation-threshold-quartet-breakdown-asymmetric-saddle-reproduction-1.0.1.zip | 117,399 | `e33a812c744f91b9f2b0689fa1e69d84299f436319e11756466496bd9b8317a6` | [Zenodo](https://zenodo.org/records/25641058/files/modulation-threshold-quartet-breakdown-asymmetric-saddle-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_modulation-threshold-quartet-breakdown-asymmetric-saddle.pdf](Jung_2026_modulation-threshold-quartet-breakdown-asymmetric-saddle.pdf) | 96,750 | `6714279c392aaa1464ca7858012d8dca32a2dabdbb1e7c6148065a55663fc3ba` | [Zenodo](https://zenodo.org/records/25641058/files/Jung_2026_modulation-threshold-quartet-breakdown-asymmetric-saddle.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-quartet-threshold-1.0.1.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25641058](https://doi.org/10.5281/zenodo.25641058) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510496](https://doi.org/10.5281/zenodo.25510496) |

## Cite

```bibtex
@misc{jung25510495,
  author = {Jung, Henry Chan},
  title = {Modulation-Threshold Quartet Breakdown and Asymmetric Saddle Creation in C12 Half-Twisted Grids at wz=1e8},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25641058}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
