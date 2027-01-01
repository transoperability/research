# Exact 1D shifted-balance reduction, corner exclusion, and upward-detuned hybrid dominance for generalized amplitude-damping channels

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-16 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25288490](https://doi.org/10.5281/zenodo.25288490) · [All versions: 10.5281/zenodo.25288488](https://doi.org/10.5281/zenodo.25288488) · [Zenodo record](https://zenodo.org/records/25288490)

**Keywords:** generalized amplitude damping, two-way assisted capacity, shifted balance line, upward detuning, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When bounding the two-way assisted capacities (Q₂ = D₂ ≤ P₂ = K₂) of a qubit generalized amplitude-damping (GAD) channel 𝒢_(γ, q) via convex mixtures 𝒢_(γ, q) = w₁𝒜_(γ₁) + w_(P)𝒫 + w_(E)ℰ of an amplitude-damping channel, a Pauli channel, and an entanglement-breaking (EB) channel, can the two-dimensional Pauli parameter optimization over (p, t) be reduced analytically to a one-dimensional curve without corner exceptions, and how does optimal detuning behave in the intermediate-damping regime γ ≤ γ_(c)? Extending the Choi-polytope converse of doi:10.5281/zenodo.24736977 (v1.0.1: doi:10.5281/zenodo.24980961), we establish three exact results. First, we prove an exact 1D shifted-balance reduction for all w₁ ≥ 0: below the shifted balance line p − t = Δ₁:= 1 − γ − w₁(1 − γ₁), we derive the exact partial derivative U_cvx/ p = (1)/(2)log_2(4λ(1-λ)) < 0, and prove the boundary identity p_(max) − t_(max) = Δ₁ across both γ(1 − 2q) ≥ w₁γ₁ and γ(1 − 2q) < w₁γ₁ regimes; consequently, every nontrivial minimizer over (p, t) lies on the 1D shifted balance line with zero corner exceptions. Second, for pure Pauli+EB mixtures (w₁ = 0, 0 < q < 1/2), we prove infinite-slope corner exclusion (U_(bal)^(′)(t) → +∞ as t → (γq)⁻) and apply the 1D reduction (N = 256 rational subintervals) to sharpen the certified lower bounds on U_(w₁ = 0, min)(γ, q) at (7/10, 3/20), (18/25, 3/20), and (3/4, 1/5), widening the certified hybrid separation at (3/4, 1/5) by more than 300× (from 6.3 × 10⁻⁵ to 0.019670 bits/use). Third, we prove upward-detuned hybrid dominance in the intermediate-damping regime γ < γ_c = 2(√(2)-1): in contrast to Pauli-free high damping where γ₁ < γ is optimal, hybrid mixtures with γ₁ > γ on the shifted balance line strictly beat both U_(⋆)(γ, q) and U_(w₁ = 0, min)(γ, q) at five rational test points, including (1/2, 1/5) where w₁ = 0 is infeasible. All theorems and witnesses are verified by a pure-stdlib exact rational interval-arithmetic program with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-1d-shifted-balance-reduction-corner.pdf](Jung_2026_exact-1d-shifted-balance-reduction-corner.pdf) | 101,996 | `3d39ea85f90be5ddea573a9e50e5cf064db79eceab1da160c19cc103a38fd337` | [Zenodo](https://zenodo.org/records/25288490/files/Jung_2026_exact-1d-shifted-balance-reduction-corner.pdf?download=1) |
| exact-1d-shifted-balance-reduction-corner-reproduction-1.0.0.zip | 111,939 | `d26622c4d733a7a0f55cee2aa69a086a93d1c8727c12cf5ff22a4ca6bab073d7` | [Zenodo](https://zenodo.org/records/25288490/files/exact-1d-shifted-balance-reduction-corner-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFY_REPORT_SHA256=4e7871f7c74a61e6616a3501e07e4e224ee6d8af17432d98193b977ac8313dc8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25288490](https://doi.org/10.5281/zenodo.25288490) |

## Cite

```bibtex
@misc{jung25288488,
  author = {Jung, Henry Chan},
  title = {Exact 1D shifted-balance reduction, corner exclusion, and upward-detuned hybrid dominance for generalized amplitude-damping channels},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25288490}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
