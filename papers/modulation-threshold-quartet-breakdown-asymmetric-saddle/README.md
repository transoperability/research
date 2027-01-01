# Modulation Thresholds for Quartet Breakdown on Twisted Torus Grids

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25821610](https://doi.org/10.5281/zenodo.25821610) · [All versions: 10.5281/zenodo.25510495](https://doi.org/10.5281/zenodo.25510495) · [Zenodo record](https://zenodo.org/records/25821610)

**Keywords:** discrete Morse theory, twisted torus, graph Laplacian, saddle creation, exact integer verification, Davis-Kahan bound, cubical lower-star link, B2AGI, Transoperability, Theory of Transoperability, ToT, Davis--Kahan bound

## Abstract

Previous versions of this note recorded a four-mode perfect C₂₄ quartet at shifted indices {idx₀, idx₀ + 1, idx₀ + 2, idx₀ + 3} (idx_0=(1)/(2)mk, with eigenvalues of L indexed from 0 in increasing order) in the fiber-dominated limit w_(z, base) = 10⁸. Here we probe the breakdown boundary of this quartet by scaling the deterministic in-plane weight-modulation amplitude μ ≥ 1 while holding w_(h, base) = w_(v, base) = 10000 and w_(z, base) = 10⁸. In the exploratory sweep, pure base anisotropy (w_(v, base) → 0 at μ = 1) never breaks the quartet on (4, 3), whereas increasing μ triggers a staged collapse: even-offset modes (idx₀ + 2 first, then idx₀) fail via cancelling (c₁, c₂) saddle-pair births while odd-offset partners (idx₀ + 1, idx₀ + 3) stay doubly perfect (1, 3, 3, 1) up to μ = 5000 in the exploratory sweep of Table 3 (certified witnesses are those of Table 1). Moreover, on (4, 3) the cubical lower-star link exhibits asymmetric sign-flip breaking: (1, 5, 5, 1)/(1, 4, 4, 1) at μ = 2500 (idx = 8) and one-sided perfection (1, 4, 4, 1)/(1, 3, 3, 1) at μ = 4000 (idx = 6). A pure-stdlib, zero-float integer verifier certifies all 8 bracketing witnesses on (4, 3) and (4, 4) via scaled LDL^(T) inertia (S = 2¹²⁰) with an exact integer Neumann-series bound on the inverse of the triangular factor in LDL^(T), exact rational Rayleigh residuals, 3D cubical lower-star link Morse counts, and self-dual Freudenthal-triangulation lower-link counts. The counts are those of the exact eigenmodes: with ∥v∥₂ ≈ 10¹², residual ∥Lv − λ_(R)v∥₂/∥v∥₂ ≤ 9.5 × 10⁻⁴ (certified strictly below 10⁻³) and spectral gap at least min (λ_(R) − lo, hi − λ_(R)) ≥ 5562 from the brackets, Davis–Kahan gives sin θ ≤ 1.7 × 10⁻⁷, so every cube-neighbour difference of the exact eigenvector differs from that of v/∥v∥₂ by at most 2√(2)θ≤ 4.8× 10^-7 < d_min/|v|_2 (minimum margin factor 2.88×); hence all lower-star sign patterns, and therefore both cubical and Freudenthal Morse counts, coincide.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| modulation-threshold-quartet-breakdown-asymmetric-saddle-reproduction-1.0.8.zip |  | `fe82b8f5f87b8fdd3372de60e2e3aa915a907c64a2f86a795daa4e429d3c38ef` | [Zenodo](https://zenodo.org/records/25821610/files/modulation-threshold-quartet-breakdown-asymmetric-saddle-reproduction-1.0.8.zip?download=1) |
| Jung_2026_modulation-threshold-quartet-breakdown-asymmetric-saddle.pdf |  | `4e518e36da6af3972b0376f06cf5e389384f1a32d5a7c35f2fafc3c59d404894` | [Zenodo](https://zenodo.org/records/25821610/files/Jung_2026_modulation-threshold-quartet-breakdown-asymmetric-saddle.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-quartet-threshold-1.0.1.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `explore_sweep.py` (-IB, -IBO): `(4,4) idx0=8 max_dist_J=3.301e-04 max_Ey_Ex=1.439e-07 shifts=[-0.335, -0.103, -0.188, -0.058]`
- `verify.py` (-IB, -IBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-31 | [10.5281/zenodo.25821610](https://doi.org/10.5281/zenodo.25821610) |
| 1.0.7 | 2026-12-31 | [10.5281/zenodo.25816242](https://doi.org/10.5281/zenodo.25816242) |
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25804741](https://doi.org/10.5281/zenodo.25804741) |
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25798528](https://doi.org/10.5281/zenodo.25798528) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25768597](https://doi.org/10.5281/zenodo.25768597) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25754369](https://doi.org/10.5281/zenodo.25754369) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25707936](https://doi.org/10.5281/zenodo.25707936) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25641058](https://doi.org/10.5281/zenodo.25641058) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510496](https://doi.org/10.5281/zenodo.25510496) |

## Cite

```bibtex
@misc{jung25510495,
  author = {Jung, Henry Chan},
  title = {Modulation Thresholds for Quartet Breakdown on Twisted Torus Grids},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821610}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
