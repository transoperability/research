# Complete Exact Classification of nmin(c) for 3 ≤ c ≤ 31 and Exact Optimal-Order Thresholds for Uniform Blow-Up Defect Ratios of C4-Free Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25753181](https://doi.org/10.5281/zenodo.25753181) · [All versions: 10.5281/zenodo.25445406](https://doi.org/10.5281/zenodo.25445406) · [Zenodo record](https://zenodo.org/records/25753181)

**Keywords:** C4-free graphs, uniform blow-ups, defect ratio unimodality, pair-packing bound, star-tree window, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs

## Abstract

We complete the exact classification of the minimum base order n_(min)(c) of connected C₄-free graphs whose uniform blow-up weight assignment k ∈ {1, c}^(V) yields a globally strictly U-shaped defect ratio R(a) on ℤ_(≥ 2) with unique minimum â = 3, covering every integer 3 ≤ c ≤ 31, proving n_(min)(c) ≥ 11 for all c ≥ 32, and isolating a general star-tree window law that extends the classification through c ≤ 96. First, we close the intermediate gap 6 ≤ c ≤ 9 by proving n_(min)(6) = n_(min)(7) = n_(min)(8) = n_(min)(9) = 10 via the explicit witness G₁₀⁽⁶⁾ (10 edges) and the 10-vertex, 9-edge trees T₁₀⁽⁷⁾, T₁₀⁽⁸⁾, T₁₀⁽⁹⁾. Second, we prove the exact equivalence n_(min)(c) = 9 ⇔ 10 ≤ c ≤ 19 over all integers c ≥ 3, establishing that n_(min)(c) ≥ 10 unconditionally for every c ≥ 20. Third, we prove n_(min)(c) = 10 for every integer 20 ≤ c ≤ 31 via the star-trees T_(10, 7)^((c)) (certified by strictly positive shifted forward-difference polynomials Δ(u + 3) of degrees 2c − 2, from 38 to 60) and prove n_(min)(c) ≥ 11 unconditionally for every c ≥ 32. Finally, applying the same two-case lower-bound argument together with certified star-trees T_(m + 3, m)^((c)) for m = 8, 9, 10, 11 extends the exact table to n_(min)(c) = 11 (32 ≤ c ≤ 45), 12 (46 ≤ c ≤ 60), 13 (61 ≤ c ≤ 77), and 14 (78 ≤ c ≤ 96).

Open question. For every m ≥ 8, are all coefficients of the shifted forward-difference polynomial Δ(u + 3) of the star-tree T_(m + 3, m)^((c)) strictly positive throughout its quadratic window c² − (m² − m − 1)c + m²(m − 1) < 0? (Settled above for m ≤ 11, c ≤ 96; a general proof would simultaneously close the exact classification and establish n_min(c) = (√(c)).)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| complete-exact-classification-n-min-c-reproduction-1.0.2.zip |  | `8531302576447a578fb132e437f5c9bef186a974a34fa854fc3a1fe3c5d6c397` | [Zenodo](https://zenodo.org/records/25753181/files/complete-exact-classification-n-min-c-reproduction-1.0.2.zip?download=1) |
| Jung_2026_complete-exact-classification-n-min-c.pdf |  | `2087941bbab12839fe69b31710f42fc5eb3ce1e2aefc1dbbd2dbb6b90ab0aa97` | [Zenodo](https://zenodo.org/records/25753181/files/Jung_2026_complete-exact-classification-n-min-c.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h114.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h114.py` (-ISB, -ISBO): `N_MIN_C6=10 N_MIN_C7=10 N_MIN_C8=10 N_MIN_C9=10 N_MIN_EQ_9_IFF=10..19 N_MIN_20_31=10 N_MIN_32_96=11..14 N_MIN_C32_GE=11 `

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25753181](https://doi.org/10.5281/zenodo.25753181) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25494155](https://doi.org/10.5281/zenodo.25494155) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25445407](https://doi.org/10.5281/zenodo.25445407) |

## Cite

```bibtex
@misc{jung25445406,
  author = {Jung, Henry Chan},
  title = {Complete Exact Classification of nmin(c) for 3 ≤ c ≤ 31 and Exact Optimal-Order Thresholds for Uniform Blow-Up Defect Ratios of C4-Free Graphs},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25753181}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
