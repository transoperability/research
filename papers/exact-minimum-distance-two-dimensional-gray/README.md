# Exact Minimum Distance of the Two-Dimensional Gray-Code Sobol' Sequence

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25820530](https://doi.org/10.5281/zenodo.25820530) · [All versions: 10.5281/zenodo.25820529](https://doi.org/10.5281/zenodo.25820529) · [Zenodo record](https://zenodo.org/records/25820530)

**Keywords:** Sobol sequence, Gray code, minimum distance, separation radius, low-discrepancy sequence, quasi-Monte Carlo, B2AGI, Transoperability, Theory of Transoperability, ToT, Sobol' sequence

## Abstract

Tianyu Huang (arXiv:2612.40175v1) recently determined the exact ℓ_(∞) minimum distance d_(rad)(N) of the two-dimensional Sobol’ sequence in radical-inverse order for all N ≥ 2, resolving Kosuke Suzuki’s drop-pair conjecture while leaving the widely implemented binary-reflected Gray-code ordering x_(n)^(G):= x_(γ(n)) (γ(n) = n ⊕ ⌊n/2⌋) untreated beyond the example N = 10. We establish the complete exact theory of d_(Gray)(N) for all N ≥ 2: (1) an exact if-and-only-if classification of all drop pairs (p, q) with q ≥ 4 into four explicit infinite families (with small N ∈ [2, 11] tabulated exhaustively); (2) a complete partition of ℤ_(≥ 2) determining d_(Gray)(N) explicitly and proving the pointwise trichotomy d_(Gray)(N)/d_(rad)(N) ∈ {2, 1, 2^(−V/2)} (V = 2^(v)), with every dyadic size N = 2^(m) in the equality regime; (3) the global lower bound d_Gray(N) ≥ (5)/(8) N^-1 (unique equality at N = 5), global upper bound d_Gray(N) ≤ 15^3/48 N^-3/4 (unique equality at N = 3840), and strictly separated asymptotic constants liminf_N→∞ N d_Gray(N) = (2)/(3) and limsup_(N → ∞)N^(3/4)d_(Gray)(N) = 2 ⋅ 3^(−3/4) (strict outside the exact 403 finite exceptions [34, 36] ∪ [3441, 3840]); and (4) the exact drop-count identity D_Gray(2^2V+1+13) = (1)/(2)(v^2+5v-2) (V = 2^(v)) with uniform deviation |D_(Gray)(N) − D_(rad)(N)| ≤ 1. Machine verification is supplied across pure Python, ISO C99, and pure-Init Lean 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-minimum-distance-two-dimensional-gray.pdf |  | `5ee4d173f9c23e7a8faef4784fa0f7f39b85bb2cd5e82815d2fd13b1f4baa2d1` | [Zenodo](https://zenodo.org/records/25820530/files/Jung_2026_exact-minimum-distance-two-dimensional-gray.pdf?download=1) |
| exact-minimum-distance-two-dimensional-gray-reproduction-1.0.0.zip |  | `e97c422f491d773e423150cb10ee407296dc6a95447078024052559676ac537d` | [Zenodo](https://zenodo.org/records/25820530/files/exact-minimum-distance-two-dimensional-gray-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_gray_sobol_min_dist.c` (-O0, -O3): `GRAY_SOBOL_ALL_PASS`
- `verify_gray_sobol_min_dist.lean`: `'GraySobol.t16_drop_count_formula_exact' depends on axioms: [propext, Quot.sound]`
- `verify_gray_sobol_min_dist.py` (-ISB, -ISBO): `GRAY_SOBOL_ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820530](https://doi.org/10.5281/zenodo.25820530) |

## Cite

```bibtex
@misc{jung25820529,
  author = {Jung, Henry Chan},
  title = {Exact Minimum Distance of the Two-Dimensional Gray-Code Sobol' Sequence},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820530}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
