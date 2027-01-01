# Exact Polylogarithmic Exponent for Modular Knapsack Phase Diagrams via Unit Lattices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25721547](https://doi.org/10.5281/zenodo.25721547) · [All versions: 10.5281/zenodo.25445822](https://doi.org/10.5281/zenodo.25445822) · [Zenodo record](https://zenodo.org/records/25721547)

**Keywords:** modular knapsack phase diagrams, totally real number fields, Klein sails, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve the general-m chamber-complexity open problem of for multi-outlier modular knapsack phase diagrams on the Lorentz cut-cone boundary of two-plane gravitational lensing, establishing the exact polylogarithmic growth exponent limsup_d → ∞ log K_max(m, d, d)log log d = m - 1 for every fixed outlier multiplicity m ≥ 2. While prior Chinese Remainder pairing yielded only K_(max)(m, d, d) = Ω((log d)^(⌊m/2⌋))—providing no improvement over m = 2 at m = 3—we transfer the totally real unit-lattice construction of Bárány–Howe–Lovász into the cyclic modular knapsack setting by constructing explicit cyclic m-dimensional sublattices Λ_(p) = T_(p)ℤ^(m) ⊂ ℤ^(m) (ℤ^(m)/Λ_(p) ≅ ℤ/d_(p)ℤ, d_(p) = (det Φ + O(p^(ϵ − 1)))p^(m)) approximating the totally positive Vandermonde Minkowski embedding Φ of a degree-m totally real number field K = ℚ(α) (with increasingly ordered positive conjugates 0 < σ₁(α) < … < σ_(m)(α)) via an elementary Möbius-perturbation cyclicity induction of arbitrary exponent ϵ ∈ (0, 1) (). Using the rank-(m − 1) group of totally positive units ℰ⁺ ⊆ ℤ[α]^(×, +) inside any fixed log-box |log σ_(i)(ξ)| ≤ Alog p with A ∈ (0, 1/m) and ϵ ∈ (0, 1 − mA)—enlarging the certified unit-box constant by a factor approaching 4^(m − 1) over A = 1/(4m)—together with the uniform integer trace gap Tr_(K/ℚ)(ξ/ξ₀) ≥ m + 1 for every totally positive unit ξ₀ in the box and every totally positive algebraic integer ξ ∈ ℤ[α] {ξ₀}, every unit in the box maps to a strict extreme point of conv (𝒰_(d_(p))(E, d_(p))) + ℝ_(≥ 0)^(m), proving K_(max)(m, d_(p), d_(p)) ≥ c_(m)(A)(log d_(p))^(m − 1) (). Conversely, Hermite Normal Form reduction of Λ(E, d) combined with the Cook–Hartmann–Kannan–McDiarmid integer-hull bound yields K_(max)(m, d, U) ≤ C_(m)(log max (d, U))^(m − 1) for all d ≥ 2 and U ≥ 1 (), pinning down the exact exponent m − 1 for every m ≥ 2. Finally, we certify exact chamber counts for six explicit cyclic three-outlier benchmarks from K = ℚ(2cos (2π/7)) and small-modulus super-Fibonacci instances (d = 9, 14, 83,183,436,845, reaching K = 16 at d = 845 versus the two-outlier Fibonacci ceiling 7), together with full-rank cut-cone realizations across all 6 + 7 = 13 chambers of d = 9 and d = 14, via a standalone zero-dependency exact rational verifier executing 127 exact checks (48 unit trace-gap checks, 54 exact convex-combination dominance certificates proving exhaustiveness of every tabulated K(E, d, d), 13 full-rank Bareiss determinants, and 3 negative controls).

Open question. Exact leading constant for m = 3. While Theorems (in the paper) and (in the paper) pin down the exact exponent 2 (limsup_(d → ∞)log K_(max)(3, d, d)/log log d = 2, with Ω((log d_(p))²) along d_(p) and O((log d)²) for all d; a uniform Θ((log d)²) bound is Open Problem 2), determining the sharp constant limsup_(d → ∞)K_(max)(3, d, d)/(log d)² (analogous to (2log φ)⁻¹ for m = 2) and its relation to the minimal regulator among totally real cubic fields (specifically K = ℚ(2cos (2π/7)) of discriminant 49) remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-polylogarithmic-exponent-multi-outlier-modular-reproduction-1.0.3.zip |  | `f13783ce7a23d979a2a96421e5f526d4f02e5a66c9b112f8afc861954c1ee697` | [Zenodo](https://zenodo.org/records/25721547/files/exact-polylogarithmic-exponent-multi-outlier-modular-reproduction-1.0.3.zip?download=1) |
| Jung_2026_exact-polylogarithmic-exponent-multi-outlier-modular.pdf |  | `ebc0290fc35a9db87c4856c350b637b742c071487f4f27a23ace040ea162e184` | [Zenodo](https://zenodo.org/records/25721547/files/Jung_2026_exact-polylogarithmic-exponent-multi-outlier-modular.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_polylog_phase.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_polylog_phase.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: total_checks=127, trace_gap_units=48, dominance_certs=54, full_rank_dets=13, negative_controls=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25721547](https://doi.org/10.5281/zenodo.25721547) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678058](https://doi.org/10.5281/zenodo.25678058) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25505534](https://doi.org/10.5281/zenodo.25505534) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445823](https://doi.org/10.5281/zenodo.25445823) |

## Cite

```bibtex
@misc{jung25445822,
  author = {Jung, Henry Chan},
  title = {Exact Polylogarithmic Exponent for Modular Knapsack Phase Diagrams via Unit Lattices},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25721547}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
