# Minimum Base Order for Uniform Blow-Ups of C4-Free Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.11 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25779158](https://doi.org/10.5281/zenodo.25779158) · [All versions: 10.5281/zenodo.25441681](https://doi.org/10.5281/zenodo.25441681) · [Zenodo record](https://zenodo.org/records/25779158)

**Keywords:** C4-free graphs, unbalanced graph blow-up, defect ratio, uniform weights, unimodality, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs

## Abstract

For an unbalanced blow-up G(k) (the blow-up with integer weights k_(v) studied in, whose two upper-bound defects are given by the formulas below) of a finite simple loopless connected C₄-free graph G = (V, E) with minimum degree δ(G) ≥ 1, the defect ratio R_(G, k)(â) = D_(twin)(â)/D_(block)(â) under uniform weights k ∈ {1, c}^(V) can be non-monotone already at c = 3 (whereas at c = 2 every ratio W(d_(v)(k), â)/W(2, â) in equation (2) is 0, 1, or strictly increasing, so R_(G, k) is universally non-decreasing by the ratio monotonicity proved in Section 1, and non-monotonicity first becomes possible at c = 3). Two structural questions are settled here: the exact minimum base order n_(min)(c = 3), and whether any uniform weight vector k ∈ {1, c}^(V) can exhibit a globally inverted-U (rising then falling) profile. We resolve both questions completely. First, we prove an exact subdivision–independent-set obstruction showing that any non-monotone connected C₄-free graph with k ∈ {1, 3}^(V) satisfies n ≥ 14. Second, we show this bound is doubly sharp by constructing two explicit 14-vertex graphs, namely the support-minimal graph G₁₄^((a)) (|A| = 8, |B| = 6, 18 edges), which reproduces R(a)=(1)/(5)φ_7(a) with R(2) = 13/15 > R(3) = 6/7 < R(4) = 13/15 and exact crossing R(8) = 1, and the B-minimal graph G₁₄^((b)) (edge-minimal as well, by the companion record) (|A| = 9, |B| = 5, 16 edges), which satisfies R(a)=(1)/(4)(1+φ_7(a)) with R(2) = 4/3 > R(3) = 37/28 < R(4) = 4/3. Third, we prove that for every uniform weight vector k ∈ {1, c}^(V) (c ≥ 2), R_(G, k)(â) is either globally non-increasing (if max_(v ∈ A)d_(v)(k) ≤ c) or diverges to +∞ (if max_(v ∈ A)d_(v)(k) > c), ruling out global inverted-U profiles unconditionally. Moreover R_(G, k) is discretely convex for every c ≥ 2, so no local peak-then-dip (N-shaped) profile occurs either, and the minimum base order satisfies √(c-3)<n_min(c)≤⌈√(c) ⌉+5 for c ≥ 16, so n_min(c)=√(c)+O(1) tends to infinity.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-minimum-base-order-nmin-3.pdf |  | `8f1d14882fe4046bad39e9469deb4ec7a330659f9e6b9bb3c81d7dfa0fc7cfba` | [Zenodo](https://zenodo.org/records/25779158/files/Jung_2026_exact-minimum-base-order-nmin-3.pdf?download=1) |
| exact-minimum-base-order-nmin-3-reproduction-1.0.11.zip |  | `3a8f318222e473a5c0bac83e399edc342825e41f634a93710002cd614b6b4689` | [Zenodo](https://zenodo.org/records/25779158/files/exact-minimum-base-order-nmin-3-reproduction-1.0.11.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h111.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h111.py` (-ISB, -ISBO): `N_MIN_C3=14 GA_E=18 GA_A=8 GA_R3=6/7 GB_E=16 GB_A=9 GB_R3=37/28 NO_GLOBAL_INVU=TRUE PD_NONNEG_MAX_D=300 CHECKS_H111=58 S`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.11 | 2026-12-30 | [10.5281/zenodo.25779158](https://doi.org/10.5281/zenodo.25779158) |
| 1.0.10 | 2026-12-30 | [10.5281/zenodo.25775604](https://doi.org/10.5281/zenodo.25775604) |
| 1.0.9 | 2026-12-30 | [10.5281/zenodo.25772021](https://doi.org/10.5281/zenodo.25772021) |
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25743589](https://doi.org/10.5281/zenodo.25743589) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25737903](https://doi.org/10.5281/zenodo.25737903) |
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25732496](https://doi.org/10.5281/zenodo.25732496) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25728482](https://doi.org/10.5281/zenodo.25728482) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25723387](https://doi.org/10.5281/zenodo.25723387) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25509224](https://doi.org/10.5281/zenodo.25509224) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25445289](https://doi.org/10.5281/zenodo.25445289) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25441682](https://doi.org/10.5281/zenodo.25441682) |

## Cite

```bibtex
@misc{jung25441681,
  author = {Jung, Henry Chan},
  title = {Minimum Base Order for Uniform Blow-Ups of C4-Free Graphs},
  year = {2026},
  version = {1.0.11},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25779158}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
