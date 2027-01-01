# Optimality of the θ + 1/2 Exponent for Balanced Planted-Null Rank-One Quadratic Reductions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25609967](https://doi.org/10.5281/zenodo.25609967) · [All versions: 10.5281/zenodo.25596744](https://doi.org/10.5281/zenodo.25596744) · [Zenodo record](https://zenodo.org/records/25609967)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, optimality, θ + 1/2 exponent, balanced planted-null rank-one quadratic reductions

## Abstract

Assos, Brahmbhatt, and Hazan (arXiv:2610.20416v1, 2026) ask how to close the gap between their computational lower bound and the Õ(kd) polynomial-time upper bound for tracking a small set of m experts (k switches) in d-dimensional online convex optimization (OCO). This note does not close that gap; instead, we prove that for the regime θ = log_(d)k > 1/2, the exponent θ + 1/2 (i.e., regret O(k√(d)) up to polylog (d) and d^(o(1)) factors) is optimal within their own family of balanced planted-null rank-one quadratic reductions. Starting from a deterministic completion-of-the-square bound in terms of two block statistics—diagonal self-energy D_(max) and positive off-diagonal correlation C_(max)⁺—we show that for any κ-balanced block design with known common reference Gram matrix H ≻ 0, fixed blocks, block-aligned comparators, K = poly (d), and i.i.d. Rademacher null labels Y_(t) ∈ {±1}, any advantage Δ with Δ/((md + k√(d(K/δ)) + (m+k)(K/δ))) → ∞ enables an explicit polynomial-time quadratic threshold test distinguishing the planted distribution from the null (when K, T = poly (d) and H, c₁, c₂, δ are given), where k bounds the number of active blocks k_(act). Both the 4-hypergraph-planted-clique scaling (Lemma 5.4) and the general r-HPC scaling (Lemma A.1, in the regime p > s) of Assos–Brahmbhatt–Hazan lie strictly below θ + 1/2 for β < 1/2 and approach it as β → 1/2⁻, establishing optimality of θ + 1/2 within this reduction family up to o(1) in the exponent. Exact rational checkers verify the matrix-level deterministic bounds and null moments; the Lean 4 file covers scalar identities only.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_optimality-1-2-exponent-balanced-planted.pdf |  | `255217dc0df0afb20786e6512748848a57cfb64e2a36b806a637e68739ef2d1c` | [Zenodo](https://zenodo.org/records/25609967/files/Jung_2026_optimality-1-2-exponent-balanced-planted.pdf?download=1) |
| optimality-1-2-exponent-balanced-planted-reproduction-1.0.1.zip |  | `74e53b2499aca56da3cfd5ff6363c56240db08bcd768aa5454d3aee680c8fccd` | [Zenodo](https://zenodo.org/records/25609967/files/optimality-1-2-exponent-balanced-planted-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `HazanTrackingOcoReductionBarrier.lean`: ` Quot.sound]`
- `verify_tracking_oco_bound.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_tracking_barrier.py` (-ISB, -ISBO): `RESULT OK`
- `verify_tracking_oco_bound.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609967](https://doi.org/10.5281/zenodo.25609967) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25596745](https://doi.org/10.5281/zenodo.25596745) |

## Cite

```bibtex
@misc{jung25596744,
  author = {Jung, Henry Chan},
  title = {Optimality of the θ + 1/2 Exponent for Balanced Planted-Null Rank-One Quadratic Reductions},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25609967}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
