# Tightening Closed-Form Varshamov–Tenengolts Bounds Past the Positivity Wall

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25863959](https://doi.org/10.5281/zenodo.25863959) · [All versions: 10.5281/zenodo.25863958](https://doi.org/10.5281/zenodo.25863958) · [Zenodo record](https://zenodo.org/records/25863959)

**Keywords:** Varshamov-Tenengolts codes, single-deletion codes, exponential decay, positivity barrier, LP duality, B2AGI, Transoperability, Theory of Transoperability, ToT, Varshamov--Tenengolts codes

## Abstract

Chee, Vu, and Vu (Varshamov–Tenengolts Codes Are Optimal up to an Exponentially Small Factor, arXiv:2612.50189v1, December 31, 2026) prove a closed-form exponential upper bound ν^(*)(n)/V_(n) − 1 ≤ n(17/20)^(n) (Theorem 1.1) on binary single-deletion codes via positivity of history polynomials at t = 3/10 and, using a large polytope grid and third-moment bounds, O(n(0.74104)^(n)) (Theorem 1.2), hence A(n) − V_(n) = O(1.48208^(n)) (Corollary 1.5(i)). We establish five results extending this framework. First, using exact parity orthogonality of the second-moment correlation matrix E(a, b) = 𝔼[T_(a)T_(b)], a one-parameter geometric L² super-solution, and a p = 2 negative-part repair inequality, Theorem 1 proves the closed-form bound ν^(*)(n)/V_(n) − 1 ≤ 3n(79/100)^(n) + 5n(n + 1)(484/625)^(n) for every n ≥ 1 and A(n) − V_(n) = O((79/50)^(n)) = O(1.58^(n)), whose ratio bound strictly improves their computation-free Theorem 1.1 for all n ≥ 63 (their computer-assisted bounds remain stronger) and beating Cullina–Kiyavash’s 26/(n(n − 1)) bound for all n ≥ 57 without grid search or third-moment computations. Second, Theorem 2 gives an infinite-dimensional symmetric Toeplitz system whose nonnegative solutions bound the L² growth rate ρ₂(t) from above, and proves the linear scaling law ρ₂(𝒱(2s)⁻¹) = c_(𝒱) ⋅ s, extending the analytic convergence radius of ‖𝒱⁻¹‖_(2, z) from sz < 1/2 to sz < arccosh((1+√(3))/2) ≈ 0.83144 (certified rationally at 83/100); truncated numerical evaluations (R = 15, M = 40) give ρ₂(4/5) ≈ 0.7869482247 and c_(𝒱) ≈ 1.0511003872. Third, Theorem 3 derives the closed-form generating function for alternating words and proves the necessary positivity wall t_(crit) = 0.326387970817… (ceiling 1 − t_(crit)/2 ≈ 0.836806 for Chee–Vu–Vu’s positivity method), with an exact witness P₀₁₀₁₀₁₀₁₀₁(7/20) < 0. Fourth, Theorem 4 completes a four-corner LP duality square and certifies strict separation β₇ = 31/768 < d₆⁺ = 11/256 < γ₇ = 37/320 < ν^(*)(6)/L₆ − 1 = 31/256 at n = 6 via exact integer primal and dual vectors (while d_(n)⁺ = β_(n + 1) for 7 ≤ n ≤ 11 is finite-length LP solver evidence, leaving asymptotic equality open). Fifth, Theorem 5 records the p = 2 repair compression and finite-length (m = 16) numerical evidence of ratio 0.740978 at t = 695/1000 (not an asymptotic lower bound). In a limited search, no prior proof of these five tightenings was found.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| tightening-closed-form-varshamov-tenengolts-bounds-reproduction-1.0.0.zip | 158,833 | `b51da664ee0ba67326b70fde4d310fccc168c98d0c15f7ea8d4b505201780899` | [Zenodo](https://zenodo.org/records/25863959/files/tightening-closed-form-varshamov-tenengolts-bounds-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_tightening-closed-form-varshamov-tenengolts-bounds.pdf](Jung_2026_tightening-closed-form-varshamov-tenengolts-bounds.pdf) | 130,907 | `dfb1be4e8c8b21e068d1e8326a6a653bb3764e0c6c43c3d02075fa18eb8288d8` | [Zenodo](https://zenodo.org/records/25863959/files/Jung_2026_tightening-closed-form-varshamov-tenengolts-bounds.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verify_chee_vu_vu_2612_50189_vt.c`, `verify_chee_vu_vu_2612_50189_vt.lean`, `verify_chee_vu_vu_2612_50189_vt.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_chee_vu_vu_2612_50189_vt.c` (-O0, -O3): `ALL_5_CHECKS_PASS`
- `verify_chee_vu_vu_2612_50189_vt.lean`: `'VTOptimalityBounds.thm_24_exponential_gain_over_closed' does not depend on any axioms`
- `verify_chee_vu_vu_2612_50189_vt.py` (-ISB, -ISBO): `ALL_5_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25863959](https://doi.org/10.5281/zenodo.25863959) |

## Cite

```bibtex
@misc{jung25863958,
  author = {Jung, Henry Chan},
  title = {Tightening Closed-Form Varshamov–Tenengolts Bounds Past the Positivity Wall},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25863959}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
