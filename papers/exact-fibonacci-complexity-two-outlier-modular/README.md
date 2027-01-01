# Exact Fibonacci Complexity of Two-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25445473](https://doi.org/10.5281/zenodo.25445473) · [All versions: 10.5281/zenodo.25445472](https://doi.org/10.5281/zenodo.25445472) · [Zenodo record](https://zenodo.org/records/25445473)

**Keywords:** Lorentz cut cone, two-plane gravitational lensing, Fibonacci numbers, Klein sail, modular knapsack phase diagram, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve the two-outlier chamber-complexity open problem of for bounded-weight extremal heights H_(U)^(*)(p, q) on the Lorentz cut-cone boundary of two-plane gravitational lensing, determining the exact minimum modulus d_(min)(K) and weight cap U_(min)(K) required to realize K full-dimensional phase chambers with zero slack. By reformulating the two-outlier modular knapsack congruence E₁u₁ + E₂u₂ ≡ 0 (mod d) (1 ≤ u₁, u₂ ≤ U) as the positive-quadrant Klein sail of a two-dimensional sublattice Λ ⊂ ℤ² of determinant d^(′) ∣ d, Pick’s theorem and primitive unimodular basis transitions force every interior extreme point u^((j)) to satisfy v₋ + v₊ = c_(j)u^((j)) with integer c_(j) ≥ 3. Immediate induction yields the exact coordinate bounds u₁^((j)) ≥ F_(2j + 1) and u₂^((j)) ≥ F_(2(K − 1 − j) + 1), forcing d ≥ F_(2K) and U ≥ F_(2K − 1) for every K ≥ 1 (). This refutes any polynomial O(d^(2/3)) lattice-polygon growth and establishes the exact logarithmic ceiling K_(max)(2, d, U) ≤ max {K: F_(2K) ≤ d, F_(2K − 1) ≤ U}. Conversely, for every K ≥ 1, the Fibonacci family d = F_(2K), (E₁, E₂) ≡ (1, F_(2K − 2)) (mod F_(2K)), U ≥ F_(2K − 1) realizes exactly K chambers with extreme points u^((j)) = (F_(2j + 1), F_(2(K − j) − 1)), unimodular edges, and critical slopes ρ_(j) = F_(2(K − j) − 2)/F_(2j + 2) (), proving d_(min)(K) = F_(2K) and U_(min)(K) = F_(2K − 1) identically while revealing non-monotonicity of d ↦ K_(max)(2, d, d) (e.g., K_(max)(2, 8, 8) = 3 > K_(max)(2, 9, 9) = 2). Finally, we establish full-rank cut-cone realizations across all chambers of d = 8, 21, 55 and prove a Chinese-Remainder polylogarithmic lower bound K_(max)(m, d, d) = Ω((log d)^(⌊m/2⌋)) for m ≥ 4 (). All results are certified in exact rational arithmetic via a standalone zero-dependency Python verifier executing 85 exact checks (12 full-rank Bareiss determinants, 8 Fibonacci families up to F₁₆ = 987, and 75 negative controls).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-fibonacci-complexity-two-outlier-modular-reproduction-1.0.0.zip | 171,916 | `5d00da876d3cfe7706a92b708a41ea8b50aca1f9464ad6e5d16e658c86ac3588` | [Zenodo](https://zenodo.org/records/25445473/files/exact-fibonacci-complexity-two-outlier-modular-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-fibonacci-complexity-two-outlier-modular.pdf](Jung_2026_exact-fibonacci-complexity-two-outlier-modular.pdf) | 138,371 | `8b3cf52aec2fa84127b04614fd0d2994eea9cd3a14e2164aa54ced73ee783e4d` | [Zenodo](https://zenodo.org/records/25445473/files/Jung_2026_exact-fibonacci-complexity-two-outlier-modular.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_fibonacci_chamber.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fibonacci_chamber.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: total_checks=85, full_rank_dets=12, fib_families=8, negative_controls=75`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445473](https://doi.org/10.5281/zenodo.25445473) |

## Cite

```bibtex
@misc{jung25445472,
  author = {Jung, Henry Chan},
  title = {Exact Fibonacci Complexity of Two-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25445473}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
