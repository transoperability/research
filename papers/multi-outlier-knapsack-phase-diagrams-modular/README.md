# Multi-Outlier Knapsack Phase Diagrams, Modular Complementarity, and Exact Piecewise-Linear Extremal Heights on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25445508](https://doi.org/10.5281/zenodo.25445508) · [All versions: 10.5281/zenodo.25445507](https://doi.org/10.5281/zenodo.25445507) · [Zenodo record](https://zenodo.org/records/25445508)

**Keywords:** Lorentz cut cone, two-plane gravitational lensing, multi-outlier modular knapsack, piecewise-linear phase diagram, modular complementarity, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve the multi-outlier open problem of for bounded-weight extremal heights H_(U)^(*)(p, q) on the Lorentz cut-cone boundary of two-plane gravitational lensing. When m ≥ 2 macroscopic outliers E₁, …, E_(m) carry independent mass fractions γ = (γ₁, …, γ_(m)) in the open simplex Δ_m^ = γ ∈ R_>0^m: ∑_=1^m γ_ < 1 under a shared composite negative modulus G = gcd (q₁, …, q_(s)) with trapped subgroup d = gcd (b₂, …, b_(t + 1), G) ≥ 2, we first construct a multi-outlier block-triangular orbit basis () whose m outlier pivot columns form a strictly diagonal nonsingular block across all of Δ_(m)^(∘). Consequently, whenever the thin components annihilate the quotient shift in dℤ/Gℤ, the asymptotic extremal height is given identically by the concave piecewise-linear modular knapsack functional lim_(P → ∞)H_(U)^(*)(p, q)/P = (1 + Ψ_(U)(γ; E, d))/Q (), whose full-dimensional phase chambers correspond bijectively to the extreme points of the integer-knapsack epigraph conv (ℱ_(U)(E, d)) + ℝ_(≥ 0)^(m). We establish four collective multi-outlier phenomena absent for m = 1 (): zero-excess modular complementarity restoring H₁^(*)/P → 1/Q among individually trapped outliers; strict sub-threshold joint unlocking below every single-outlier jump order; the separation between degenerate Pareto-minimal points and extreme-point chambers; and exact multi-chamber polyhedral junctions, including a four-chamber three-outlier decomposition at d = 7 with two exact triple-point rays (3: 1: 4 and 5: 4: 2). All results are certified in exact rational arithmetic via a standalone zero-dependency Python verifier executing 44 exact checks (14 full-rank Bareiss determinants across m = 2, 3 up to Γ = 0.88, 15 phase chambers, and 74 negative controls).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_multi-outlier-knapsack-phase-diagrams-modular.pdf](Jung_2026_multi-outlier-knapsack-phase-diagrams-modular.pdf) | 166,378 | `8127d04f13ef5cd10690a5a0027de2eaffde2b2c1e71aea409e000b1cf9aa182` | [Zenodo](https://zenodo.org/records/25445508/files/Jung_2026_multi-outlier-knapsack-phase-diagrams-modular.pdf?download=1) |
| multi-outlier-knapsack-phase-diagrams-modular-reproduction-1.0.0.zip | 223,305 | `c673fb23dd00d94f2a8e366450e4482c76a101522b65d55bed8dabfa91639a3d` | [Zenodo](https://zenodo.org/records/25445508/files/multi-outlier-knapsack-phase-diagrams-modular-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_multioutlier_phase.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multioutlier_phase.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: total_checks=44, full_rank_dets=14, phase_chambers=15, negative_controls=74`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445508](https://doi.org/10.5281/zenodo.25445508) |

## Cite

```bibtex
@misc{jung25445507,
  author = {Jung, Henry Chan},
  title = {Multi-Outlier Knapsack Phase Diagrams, Modular Complementarity, and Exact Piecewise-Linear Extremal Heights on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25445508}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
