# A Short Proof of the Lóczi–Ketcheson Dispersion Bound and Its Extremal Measures

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-30 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25764797](https://doi.org/10.5281/zenodo.25764797) · [All versions: 10.5281/zenodo.25636344](https://doi.org/10.5281/zenodo.25636344) · [Zenodo record](https://zenodo.org/records/25764797)

**Keywords:** periodic wave equation, effective medium dispersion, Hill operator, extremal measures, Kolmogorov inequality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In their study of arbitrary-order effective medium equations for the one-dimensional periodic linear wave equation, Lóczi and Ketcheson (arXiv:2612.25594v1) conjectured that the first two dispersion coefficients satisfy r_2 ≤ (2)/(5)r_1^2 for all positive 1-periodic coefficients L and ρ. Ma and Zhang (doi:10.5281/zenodo.25617247, 25 December 2026) proved this conjecture first, deriving the integral identities r₁ = −A and r₂ = 2A² − 3B − C, establishing the sharp multiplier for bounded densities d ≤ w ≤ M, and proving the sum rule and the case N ≤ 5. Extending the inequality to arbitrary probability measures w on the circle ℝ/ℤ (with r₁ and r₂ defined by those two identities), we classify all extremal measures: equality r_2 = (2)/(5)r_1^2 holds if and only if w is either the uniform measure w = 1 or an equal-spacing comb of m point masses of weight 1/m (m ≥ 1). In particular, among positive integrable densities, only w = 1 attains equality. We obtain this classification from a short change-of-variable proof of A² ≤ 5B on each monotone component of the mean-zero potential v solving −v^(″) = w − 1. Exact rational arithmetic checks on 3,000 random media (including point masses and large contrasts) produce no violations, with maximum observed ratio r₂/r₁² ≈ 0.399966.

Open question. Open: (1) Writing R(s)^(−1/2) = 1 + g₁s + g₂s² + ⋯ for the series L = sR(s), is g_3 ≥ (31)/(560)|r_1|^3 for every periodic medium? The mass–spring chain (m = 1 comb) gives equality, and in 3,000 random media the smallest observed ratio was 0.055361 against 31/560 ≈ 0.055357. A proof would remove the safeguard for N = 6, 7 in [cited in the paper]. (2) Similarly, is g_4 ≥ (381)/(22400)r_1^4? (3) Under a density floor w ≥ d, is d + (1 − d)(equal comb) the only extremal family? These are numerical … Start here: Consider two layers of equal travel time with impedance ratio χ > 1 and prove g₃/|r₁|³ ≥ 31/560 for all χ > 1. Run: python3 -I code/independent_check.py 3000

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_short-proof-l-czi-ketcheson-dispersion.pdf |  | `011ec5e372947725f9b660c44051bdaebe61425259267323d887cd44dd7ff23b` | [Zenodo](https://zenodo.org/records/25764797/files/Jung_2026_short-proof-l-czi-ketcheson-dispersion.pdf?download=1) |
| short-proof-l-czi-ketcheson-dispersion-reproduction-1.0.1.zip |  | `b59f831e0f7003d1f32219a32f19eb84eabdb76df0ac8405a2d9a5672b433d2a` | [Zenodo](https://zenodo.org/records/25764797/files/short-proof-l-czi-ketcheson-dispersion-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_r2_bound.c` (-O0, -O3): `FNV1A_64=19605b42b0219852`
- `LocziKetchesonAlgebra.lean`: `'LocziKetchesonAlgebra.T10_discrete_step_hamilton_jacobi' depends on axioms: [propext, Quot.sound]`
- `independent_check.py` (-ISB, -ISBO): `FAILURES: none`
- `verify_r2_bound.py` (-ISB, -ISBO): `FNV1A_64=19605b42b0219852`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-30 | [10.5281/zenodo.25764797](https://doi.org/10.5281/zenodo.25764797) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25636345](https://doi.org/10.5281/zenodo.25636345) |

## Cite

```bibtex
@misc{jung25636344,
  author = {Jung, Henry Chan},
  title = {A Short Proof of the Lóczi–Ketcheson Dispersion Bound and Its Extremal Measures},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25764797}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
