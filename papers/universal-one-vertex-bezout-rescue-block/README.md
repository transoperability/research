# One-Vertex Bézout Rescue and Block-Size Asymmetry for Diagonally Scaled Cut Cones

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-30 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25768366](https://doi.org/10.5281/zenodo.25768366) · [All versions: 10.5281/zenodo.25404645](https://doi.org/10.5281/zenodo.25404645) · [Zenodo record](https://zenodo.org/records/25768366)

**Keywords:** cut cone, Lorentzian matrix, diagonal congruence, symmetry breaking, Bezout identity, balanced cuts, B2AGI, Transoperability, Theory of Transoperability, ToT, B\'ezout identity

## Abstract

Let M_(p, q)(a, b) (p > q ≥ 2, a, b > 0) be the S_(p) × S_(q)-invariant zero-diagonal symmetric matrix with intra-block entries a (on A, |A| = p) and b (on B, |B| = q) and unit cross-block entries, lying on the Lorentzian boundary ab = (pq)/((p-1)(q-1)). Whenever gcd (p, q) = 1, every S_(p) × S_(q)-symmetric positive diagonal scaling fails to realize M_(p, q)(a, b) inside the diagonally scaled cut cone DCUT_(p + q) = {DCD: D ≻ 0, C ∈ CUT_(p + q)}. Does the minimum number of distinct diagonal weights required to rescue M_(p, q)(a, b) grow with (p, q)? We prove that three distinct weights always suffice: breaking the symmetry of a single vertex in the smaller block B rescues every coprime pair p > q ≥ 2 on the entire Lorentzian boundary using at most two balanced cut orbits. Two weights are impossible for S_(p) × S_(q)-symmetric scalings (Corollary); in the one-vertex B-split the three weights d_(A), d_(B₁), d_(v₀) are pairwise distinct except at the two distinct special points a = (qm)/((p-1)k) (where d_(A) = d_(B₁)) and a = (qy)/(p-1) (where d_(A) = d_(v₀)), with y = p − (q − 1)m/k (so y = (m + ε)/k for q ≥ 3, and for q = 2, (m, k) = (1, 1), y = p − 1, i.e., a = 2); d_(B₁) ≠ d_(v₀) always, and at those two points the scaling uses only two distinct weights. The proof rests on two elementary principles. First, for any nonzero boundary Lorentzian matrix M ∈ ∂Lor_(n)⁺ with null vector v realized as M = DCD (C = ∑_(S)λ_(S)δ(S) ∈ CUT_(n)), Cauchy–Schwarz forces w = Dv to satisfy both global balance ∑_(i)w_(i) = 0 and exact cut balance ∑_(i ∈ S)w_(i) = 0 on every active cut S. Second, under one-vertex B-splitting, the S_(p) × S_(q − 1) × S₁-invariant balanced subspace has dimension two for q ≥ 3 (dimension one for q = 2), reducing realizability to the single rational double inequality 2(p − Jm) ≤ q(p − (q − 1)m/k) ≤ 2(p − m) with J = ⌊(q − 1)/k⌋. For every coprime p > q ≥ 3, the unique minimal-denominator Bézout pair pk − qm = ε ∈ {±1} (1 ≤ k ≤ ⌊(q − 1)/2⌋) satisfies this inequality identically, yielding explicit closed-form rational weights on at most two cut orbits, with λ₁ > 0 strictly and single-orbit collapse (λ_(J) = 0) precisely for the two infinite families p = q + 1 (q ≥ 3) and p = 2(q − 1) (q ≥ 5 odd). In sharp contrast, splitting a single vertex off the larger block A fails for every consecutive pair (q + 1, q) and every coprime pair with q ∈ {2, 3, 4}, first succeeding at (p, q) = (8, 5) (minimal by both q and total vertex count p + q = 13). All identities and exhaustions are independently certified in pure rational arithmetic.

Open question. Two-weight asymmetric scalings away from the collapse points. Theorem (in the paper) establishes an upper bound of three distinct diagonal weights for every coprime pair (collapsing to two at a = (qm)/((p-1)k) and a = (qy)/(p-1)), while Corollary (in the paper) rules out S_(p) × S_(q)-symmetric two-weight scalings. Away from those two collapse points, can any non-S_(p) × S_(q)-symmetric scaling with only two distinct weights rescue a coprime boundary matrix M_(p, q)(a, b), or is the minimum …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-one-vertex-bezout-rescue-block-reproduction-1.0.5.zip |  | `ae224c5f6c2f888fcaba9d8be70892f242f87151fdc03eba8a0cf120464950d9` | [Zenodo](https://zenodo.org/records/25768366/files/universal-one-vertex-bezout-rescue-block-reproduction-1.0.5.zip?download=1) |
| Jung_2026_universal-one-vertex-bezout-rescue-block.pdf |  | `1a45cacfd7a7ec18b28d1843ba7fa5ecc2ea50a96ee384e0d7f41cee7ae100c4` | [Zenodo](https://zenodo.org/records/25768366/files/Jung_2026_universal-one-vertex-bezout-rescue-block.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `one-vertex-bezout-rescue.tex`, `verify_one_vertex_rescue.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_one_vertex_rescue.py` (-ISB, -ISBO): `VERIFICATION_SHA256=9d70e7966a2c017ed18f4fc077a1d672f420a54377b2a199eff3ba61e66f548a`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25768366](https://doi.org/10.5281/zenodo.25768366) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25648762](https://doi.org/10.5281/zenodo.25648762) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25554618](https://doi.org/10.5281/zenodo.25554618) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25527195](https://doi.org/10.5281/zenodo.25527195) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25496849](https://doi.org/10.5281/zenodo.25496849) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404646](https://doi.org/10.5281/zenodo.25404646) |

## Cite

```bibtex
@misc{jung25404645,
  author = {Jung, Henry Chan},
  title = {One-Vertex Bézout Rescue and Block-Size Asymmetry for Diagonally Scaled Cut Cones},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25768366}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
