# Exact Polylogarithmic Exponent for Multi-Outlier Modular Knapsack Phase Diagrams via Totally Real Unit Lattices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25505534](https://doi.org/10.5281/zenodo.25505534) · [All versions: 10.5281/zenodo.25445822](https://doi.org/10.5281/zenodo.25445822) · [Zenodo record](https://zenodo.org/records/25505534)

**Keywords:** modular knapsack phase diagrams, totally real number fields, Klein sails, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve the general-m chamber-complexity open problem of for multi-outlier modular knapsack phase diagrams on the Lorentz cut-cone boundary of two-plane gravitational lensing, establishing the exact polylogarithmic growth exponent limsup_d → ∞ log K_max(m, d, d)log log d = m - 1 for every fixed outlier multiplicity m ≥ 2. While prior Chinese Remainder pairing yielded only K_(max)(m, d, d) = Ω((log d)^(⌊m/2⌋))—providing no improvement over m = 2 at m = 3—we construct explicit cyclic m-dimensional sublattices Λ_(p) = T_(p)ℤ^(m) ⊂ ℤ^(m) (ℤ^(m)/Λ_(p) ≅ ℤ/d_(p)ℤ, d_(p) = (det Φ + o(1))p^(m)) approximating the totally positive Vandermonde Minkowski embedding Φ of a degree-m totally real number field K = ℚ(α) (with increasingly ordered positive conjugates 0 < σ₁(α) < … < σ_(m)(α)) via an elementary Möbius-perturbation cyclicity induction (). Using the rank-(m − 1) group of totally positive units 𝒪_(K)^(×, +) inside the log-box |log σ_i()| ≤ (1)/(4m)log p together with the uniform integer trace gap Tr_(K/ℚ)(ξ/ξ₀) ≥ m + 1 for every totally positive algebraic integer ξ ∈ 𝒪_(K) {ξ₀}, every unit in the box maps to a strict extreme point of conv (𝒰_(d_(p))(E, d_(p))) + ℝ_(≥ 0)^(m), proving K_(max)(m, d_(p), d_(p)) ≥ c_(m)(log d_(p))^(m − 1) (). Conversely, Hermite Normal Form reduction of Λ(E, d) combined with the Cook–Hartmann–Kannan–McDiarmid integer-hull bound yields K_(max)(m, d, U) ≤ C_(m)(log max (d, U))^(m − 1) for all d ≥ 2 and U ≥ 1 (), pinning down the exact exponent m − 1 for every m ≥ 2. Finally, we certify explicit cyclic three-outlier benchmarks from K = ℚ(2cos (2π/7)) and small-modulus super-Fibonacci instances (d = 9, 14, 83,183,436,845, reaching K = 16 at d = 845 versus the two-outlier Fibonacci ceiling 7), together with full-rank cut-cone realizations across all 13 chambers of d = 9 and d = 14, via a standalone zero-dependency exact rational verifier executing 72 exact checks (48 unit trace-gap checks, 13 full-rank Bareiss determinants, and 3 negative controls).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-polylogarithmic-exponent-multi-outlier-modular-reproduction-1.0.1.zip | 211,623 | `e2c7e1257d2ee0afeecb234a4cff8c3010a7e57c6791c2b01de2fc41cade6d06` | [Zenodo](https://zenodo.org/records/25505534/files/exact-polylogarithmic-exponent-multi-outlier-modular-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-polylogarithmic-exponent-multi-outlier-modular.pdf](Jung_2026_exact-polylogarithmic-exponent-multi-outlier-modular.pdf) | 169,891 | `8a4fcbc9b6197728af7ffa7b3123e2c7951f92499a0ccc639bc156a9138ed6d0` | [Zenodo](https://zenodo.org/records/25505534/files/Jung_2026_exact-polylogarithmic-exponent-multi-outlier-modular.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_polylog_phase.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_polylog_phase.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: total_checks=72, trace_gap_units=48, full_rank_dets=13, negative_controls=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25505534](https://doi.org/10.5281/zenodo.25505534) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445823](https://doi.org/10.5281/zenodo.25445823) |

## Cite

```bibtex
@misc{jung25445822,
  author = {Jung, Henry Chan},
  title = {Exact Polylogarithmic Exponent for Multi-Outlier Modular Knapsack Phase Diagrams via Totally Real Unit Lattices},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25505534}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
