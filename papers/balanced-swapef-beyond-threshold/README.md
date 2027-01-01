# Swap-Envy Extremals for Balanced Fair Division Beyond the Threshold

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25686073](https://doi.org/10.5281/zenodo.25686073) · [All versions: 10.5281/zenodo.25616875](https://doi.org/10.5281/zenodo.25616875) · [Zenodo record](https://zenodo.org/records/25686073)

**Keywords:** swap-envy-freeness, balanced fair division, cross-intersecting families, Lovasz local lemma, Johnson graph, B2AGI, Transoperability, Theory of Transoperability, ToT, Lov\'asz local lemma

## Abstract

Cookson, de Raaij, Dupré la Tour, and Shah (arXiv:2612.29275v1, 2026, Theorem 4) established that balanced t-swap-envy-free (t-swapEF) allocations of indivisible items under arbitrary valuations exist for every number of agents n when q ≤ 2t, whereas universal existence fails for all sufficiently large n starting at the threshold q = 2t + 1 (and hence for q ≥ 2t + 2). In the supercritical regime q ≥ 2t + 2, this raises the extremal question of how many ordered (q, q)-splits of a 2q-item pool can be t-swap-blocked for a single valuation—denoted M(q, t)—and for which finite agent counts n balanced t-swapEF allocations still necessarily exist. We resolve the boundary supercritical layer q = 2t + 2 completely by proving the exact formula M(2t + 2, t) = 2t + 3 for every integer t ≥ 1, together with uniqueness of the two dual (2t + 3)-cliques 𝒞₁, 𝒞₂ among all optimal left-shifted families. The proof reduces the problem to cross-(t + 1)-intersecting families (ℱ, 𝒢) in C([2q], q) with |G| ≥ (1)/(2)C(2q,q), applies left-shifting, and eliminates all non-clique shifted families through two exact closed-form binomial identities: a complement-pairing deficit 2C(2t, t)² − C(2t, t + 1)² > 0 outside 𝒞₁ ∪ 𝒞₂, and a half-space gain–loss identity inside 𝒞₁ ∪ 𝒞₂. Combining M(2t + 2, t) = 2t + 3 with the Lopsided Lovász Local Lemma yields balanced t-swapEF existence at q = 2t + 2 up to n = Θ(16^(t)/t^(3/2)) agents—squaring the exponential base (from 4^(t) to 16^(t)) relative to the union-bound scaling Θ(4^(t)/t^(3/4))—certifying n ≤ 4, 13,133, 1,546, 19,132 for t = 1, 2, 3, 4, 5. At the next layer q = 2t + 3, we show that naive clique/star optimality breaks down for every t ≥ 1: an odd-segment majority ball of Frankl/Ahlswede–Khachatrian type achieves (2t + 3)² + 1 blocked splits, strictly exceeding the (2t + 1)-star size C(2t + 5, 2) by 2t² + 3t > 0. Exact branch-and-bound shifted-family search certifies both M(5, 1) = 26 (against star size 21, unique optimal left-shifted family ℱ₂, giving 1-swapEF existence for all n ≤ 3) and M(7, 2) = 50 (against star size 36, unique optimal left-shifted family ℱ₃, giving 2-swapEF existence for all n ≤ 8). Finally, we establish two general upper bounds across the entire supercritical regime q ≥ 2t + 2: a pointwise antipodal Katona circle bound M(q,t) ≤ ⌊ (q-2t)/(2q)C(2q,q)⌋ and a Haemers spectral ratio bound (sharper in every tabulated case) on the distance-[1, t] Johnson graph using exact integer Eberlein polynomial eigenvalues (which already yields finite-n existence at q = 2t + 3, such as n ≤ 3, 3, 4, 4, 5, 5 for t = 3, …, 8). The finite instances of the exact identities, the shifted-family certifications at (4, 1), (5, 1), and (7, 2), and the tabulated thresholds are verified by a self-contained, zero-float Python 3.9+ script (lists the exact ranges); the general-t statements rest on the proofs in the text.

Open question. Exact formula at q = 2t + 3 for t ≥ 3: Does M(2t + 3, t) = (2t + 3)² + 1 hold for all t ≥ 3 (the formula is now proved exact at t = 1 giving 26 and t = 2 giving 50)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| balanced-swapef-beyond-threshold-reproduction-1.0.3.zip |  | `8c4e43fe047e90e5b8538d579c42a0f1d8f1560a0ceba81d47b9567a0d1fa9cc` | [Zenodo](https://zenodo.org/records/25686073/files/balanced-swapef-beyond-threshold-reproduction-1.0.3.zip?download=1) |
| Jung_2026_balanced-swapef-beyond-threshold.pdf |  | `2ad1029ee10e83d7fd29f6e7313f52ab4d02149bdd1aa2537e5aa8afe3402304` | [Zenodo](https://zenodo.org/records/25686073/files/Jung_2026_balanced-swapef-beyond-threshold.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_swapef_beyond_threshold.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED: 9/9`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25686073](https://doi.org/10.5281/zenodo.25686073) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25671939](https://doi.org/10.5281/zenodo.25671939) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25655334](https://doi.org/10.5281/zenodo.25655334) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25616876](https://doi.org/10.5281/zenodo.25616876) |

## Cite

```bibtex
@misc{jung25616875,
  author = {Jung, Henry Chan},
  title = {Swap-Envy Extremals for Balanced Fair Division Beyond the Threshold},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25686073}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
