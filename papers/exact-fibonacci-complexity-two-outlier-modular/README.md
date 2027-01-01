# Exact Fibonacci Complexity of Two-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25852496](https://doi.org/10.5281/zenodo.25852496) · [All versions: 10.5281/zenodo.25445472](https://doi.org/10.5281/zenodo.25445472) · [Zenodo record](https://zenodo.org/records/25852496)

**Keywords:** Lorentz cut cone, two-plane gravitational lensing, Fibonacci numbers, Klein sail, modular knapsack phase diagram, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact minimum modulus d_(min)(K) and weight cap U_(min)(K) required to realize K full-dimensional two-outlier phase chambers for bounded-weight extremal heights H_(U)^(*)(p, q) on the Lorentz cut-cone boundary of two-plane gravitational lensing, answering the growth part of the m = 2 case of the chamber-complexity question posed in. Reformulating the two-outlier modular knapsack congruence E₁u₁ + E₂u₂ ≡ 0 (mod d) (1 ≤ u₁, u₂ ≤ U) as the positive-quadrant Klein sail of a two-dimensional sublattice Λ ⊂ ℤ² of determinant d^(′) ∣ d, Pick’s theorem and primitive unimodular basis transitions force every interior extreme point u^((j)) to have integer area c_(j) ≥ 3 (v₋ + v₊ = c_(j)u^((j))). Immediate induction yields the coordinate bounds u₁^((j)) ≥ F_(2j + 1) and u₂^((j)) ≥ F_(2(K − 1 − j) + 1), forcing d ≥ F_(2K) and U ≥ F_(2K − 1) for every K ≥ 2 (). This rules out polynomial O(d^(2/3)) lattice-polygon growth and establishes the logarithmic ceiling K_(max)(2, d, U) ≤ max {K: F_(2K) ≤ d, F_(2K − 1) ≤ U}. Conversely, for every K ≥ 2, the Fibonacci family d = F_(2K), (E₁, E₂) ≡ (1, F_(2K − 2)) (mod F_(2K)), and arbitrary U ≥ F_(2K − 1) realizes exactly K chambers with extreme points u^((j)) = (F_(2j + 1), F_(2(K − j) − 1)), unimodular edges, and strictly decreasing critical slopes ρ_(j) = F_(2(K − j) − 2)/F_(2j + 2) (), establishing d_(min)(K) = F_(2K) and U_(min)(K) = F_(2K − 1) for all K ≥ 2 (with d_(min)(1) = 2 and U_(min)(1) = 1 under d ≥ 2) while revealing non-monotonicity of d ↦ K_(max)(2, d, d) (e.g., K_(max)(2, 8, 8) = 3 > K_(max)(2, 9, 9) = 2). Under the multi-outlier framework of, every Fibonacci chamber admits an asymptotic full-rank cut-cone realization, and for every fixed m ≥ 4 an infinite sequence of composite moduli d = _i=1^⌊ m/2 ⌋ F_2p_i → ∞ (with distinct odd primes p_(i)) achieves K_(max)(m, d, d) = Ω((log d)^(⌊m/2⌋)) (). A standalone zero-float Python verifier checks 90 finite instances in exact rational arithmetic (exhaustive 2 ≤ d ≤ 60, Fibonacci families K ≤ 8, 12 explicit full-rank Bareiss determinants across d = 8, 21, 55, and 75 negative controls); the general theorems are proved in the text.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-fibonacci-complexity-two-outlier-modular-reproduction-1.0.2.zip | 199,627 | `7152d4839dea3020b78c9d8a241757661def1febc62ed951fbf0c16e4bf3063e` | [Zenodo](https://zenodo.org/records/25852496/files/exact-fibonacci-complexity-two-outlier-modular-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_exact-fibonacci-complexity-two-outlier-modular.pdf](Jung_2026_exact-fibonacci-complexity-two-outlier-modular.pdf) | 160,864 | `605f7be2a0b2473894df72b6afa2eecf04211a4ad5b5503f141f1e6b728ffe70` | [Zenodo](https://zenodo.org/records/25852496/files/Jung_2026_exact-fibonacci-complexity-two-outlier-modular.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_fibonacci_chamber.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_fibonacci_chamber.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: total_checks=90, full_rank_dets=12, fib_families=8, negative_controls=75`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25852496](https://doi.org/10.5281/zenodo.25852496) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25849299](https://doi.org/10.5281/zenodo.25849299) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445473](https://doi.org/10.5281/zenodo.25445473) |

## Cite

```bibtex
@misc{jung25445472,
  author = {Jung, Henry Chan},
  title = {Exact Fibonacci Complexity of Two-Outlier Modular Knapsack Phase Diagrams on the Lorentz Cut-Cone Boundary},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25852496}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
