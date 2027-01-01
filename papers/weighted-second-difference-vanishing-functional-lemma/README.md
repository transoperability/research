# The Weighted Second-Difference Vanishing-Functional Lemma and Two-Block Strict-Floor Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25467555](https://doi.org/10.5281/zenodo.25467555) · [All versions: 10.5281/zenodo.25467554](https://doi.org/10.5281/zenodo.25467554) · [Zenodo record](https://zenodo.org/records/25467555)

**Keywords:** cut cone, Lorentz metric, weight height, diagonal partitions, weighted second difference, two-block strict floor, full-rank realizability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The Exact Modular-Coset Weight-Cushion Theorem guarantees that every diagonal partition p = (d, d) (d ≥ 4) with s ≥ 2 negative blocks, Q:= ∑_j=1^s q_j > 2d, and gcd (Q, d) = 1 admits a balanced weight vector v ∈ {1, …, d}^(s) with normalized positive sum S(v):= (1)/(d)∑_j=1^s q_j v_j ≤ Q - 3 (and S(v) ≤ Q − 4 in the all-composite Case B), while its Single-Lift Strict-Floor Theorem closes full-rank realizability at height ≤ ⌊Q/2⌋ for multi-block partitions (s ≥ 3) via the unit-weight Second-Difference Lemma. Open Question 1 of asked how to certify full rank when s = 2 or in Case B, where no two negative coordinates share unit weight. We resolve this obstruction by proving the Weighted Second-Difference Vanishing-Functional Lemma (): for any (r, s)-block partition (p; q) and any two negative coordinates (j, k) carrying arbitrary unequal weights (v_(j), v_(k)) with g_(jk):= gcd (v_(j), v_(k)) and reduced weights (ṽ_(j), ṽ_(k)):= (v_(j)/g_(jk), v_(k)/g_(jk)), any balanced orbit satisfying b_(j) ≤ q_(j) − 2ṽ_(k) and b_(k) ≥ 2ṽ_(j) admits the three-point shift (b_(j) + tṽ_(k), b_(k) − tṽ_(j)) (t = 0, 1, 2), forcing ṽ_(k)²β_(j) + ṽ_(j)²β_(k) = 0 and ((v_(j)q_(j) + v_(k)q_(k)) − 2(v_(j)b_(j) + v_(k)b_(k)))β_(j) = 0, with exact cancellation of the quadratic shift terms. Applying to two-block diagonal partitions (s = 2) establishes the Two-Block Weighted-Difference Strict-Floor Theorem (): (a) in the single-lift regime gcd (q₂, d) = 1 with q₁ ≥ 2c, the unshifted realization u = (⌊S/2⌋, ⌈S/2⌉), v = (1, c) attains full rank 4 and H^(*)(d, d; q₁, q₂) ≤ ⌊Q/2⌋ unconditionally; and (b) in the all-composite Case-B regime (v = (v₁, v₂) ∈ 𝒞(q, d), q₁ ≥ 2ṽ₂, q₂ ≥ 2ṽ₁), every instance with a non-midpoint orbit and representable u₁, u₂ attains full rank 4 at height ≤ ⌊Q/2⌋. A pure-rational standard-library verifier independently audits 36 weighted second-difference identities, 385 two-block single-lift certificates (d ∈ [4, 10]; 200 with q₁ ≥ 2c and 185 complementary with q₁ < 2c), and 16 all-composite Case-B certificates (d ∈ {6, 10, 12, 14, 15}) with zero exceptions, alongside an even-weight parity-collapse falsification control at q₁ = 2 < 2c.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_weighted-second-difference-vanishing-functional-lemma.pdf |  | `d9c2d489c7c8e3063a2222faf103458618a56de714b641751c8b552705db60dd` | [Zenodo](https://zenodo.org/records/25467555/files/Jung_2026_weighted-second-difference-vanishing-functional-lemma.pdf?download=1) |
| weighted-second-difference-vanishing-functional-lemma-reproduction-1.0.0.zip |  | `665dd67de946b6d9ebf8d185c233f099fa038b672ffb325641bacc6c69206c85` | [Zenodo](https://zenodo.org/records/25467555/files/weighted-second-difference-vanishing-functional-lemma-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_weighted_diff.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_weighted_diff.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467555](https://doi.org/10.5281/zenodo.25467555) |

## Cite

```bibtex
@misc{jung25467554,
  author = {Jung, Henry Chan},
  title = {The Weighted Second-Difference Vanishing-Functional Lemma and Two-Block Strict-Floor Bounds for Diagonal Partitions on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25467555}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
