# Exact 1-3-5 maximal lotteries narrow the finite-candidate distortion gap

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25833411](https://doi.org/10.5281/zenodo.25833411) · [All versions: 10.5281/zenodo.25826267](https://doi.org/10.5281/zenodo.25826267) · [Zenodo record](https://zenodo.org/records/25833411)

**Keywords:** metric distortion, percentile distortion, maximal lotteries, uncovered set, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Fatih Erdem Kizilkaya, Yusuf Hakan Kalayci, David Kempe, and Evi Micha (The Percentile Distortion of Asymmetric Maximal Lotteries and the Surprising Equivalence to the Caccetta–Häggkvist Conjecture, arXiv:2612.20914v1, December 13, 2026) prove that ABC_(α)-Maximal Lotteries satisfy a finite-candidate distortion bound of 4 − 1/m for α ∈ [1/2, 1) (and for total-cost distortion via the majority graph G^(1/2)), leaving an explicit gap against the median lower bounds of 4 − 3/m (odd m) and 4 − 4/m (even m) and the Frank–Lederer (2024) tournament total-cost lower bound of 4 − 3/m. In this note we analyze the exact 1-3-5 minimax lottery restricted to the uncovered set U(G) of any oriented digraph G = (V, E) with |V| = m ≥ 1 and |U(G)| = k. We prove the universal matrix-value bound val_135(G)≤ 4-(3)/(k+2min(k,m-k))≤ 4-(2)/(m), sharpening to 4 − 3/m whenever U(G) = V. For odd m this halves the gap between the 4 − 1/m bound and the lower bound 4 − 3/m; for even m it reduces the gap to 4 − 4/m from 3/m to 2/m (for α ≥ 2/3 and m > 8 the bound of Theorem 6 of that paper is stronger). We certify exact sharpness of val₁₃₅ on clone-covered regular tournaments T_(k, c) (attaining 4 − 2/m at c = k, with T_(3, 3) = 11/3, T_(5, 5) = 19/5, T_(7, 7) = 27/7), strict 1-3-5 matrix-value separation from uniform ABC-Maximal Lotteries on T_(3, 1) (10/3 vs. 11/3) and T_(3, 2) (7/2 vs. 11/3), and exhaustive certification over all 27 oriented digraphs on m = 3 (≤ 3) and all 729 on m = 4 (≤ 10/3). Finally, on the ℤ₃² full-group election (N = 9, m = 9), we verify ordinal consistency, four-point metric realization, and preference-profile shift invariance, which gives, by a rotation argument, the lower bound 31/9 for every randomized rule on this profile at percentile ranks 5 and 6.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-1-3-5-maximal-lotteries-reproduction-1.0.2.zip |  | `229181f4631d8e9a593b95deec6afef2dd5e3ad48c880cee161ddbe6de99fb0f` | [Zenodo](https://zenodo.org/records/25833411/files/exact-1-3-5-maximal-lotteries-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-1-3-5-maximal-lotteries.pdf |  | `08bc8f5b1be7f4b9e099dc0053502045b94fa1a1fc0e2f56a5f1510bdad6060d` | [Zenodo](https://zenodo.org/records/25833411/files/Jung_2026_exact-1-3-5-maximal-lotteries.pdf?download=1) |

## Machine check before release

- `verify_kempe_micha_2612_20914_135_lotteries.c` (-O0, -O3): `ML135_KEMPE_MICHA_2612_20914_PASS_ALL`
- `verify_kempe_micha_2612_20914_135_lotteries.lean`: `'Kempe135Lotteries.thm16_z3_2_max_distortion_31_9' does not depend on any axioms`
- `verify_kempe_micha_2612_20914_135_lotteries.py` (-ISB, -ISBO): `ML135_KEMPE_MICHA_2612_20914_PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25833411](https://doi.org/10.5281/zenodo.25833411) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25830329](https://doi.org/10.5281/zenodo.25830329) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25826268](https://doi.org/10.5281/zenodo.25826268) |

## Cite

```bibtex
@misc{jung25826267,
  author = {Jung, Henry Chan},
  title = {Exact 1-3-5 maximal lotteries narrow the finite-candidate distortion gap},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833411}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
