# textbfThe Excess-2 Monotonicity Law and Global Minimum Blown-Up Order Nmin=8 for Defect Ratios of C4-Free Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25437486](https://doi.org/10.5281/zenodo.25437486) · [All versions: 10.5281/zenodo.25437485](https://doi.org/10.5281/zenodo.25437485) · [Zenodo record](https://zenodo.org/records/25437486)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, neighborhood-supported weightings, $C_4$-free graphs, unbalanced graph blow-up, defect ratio, total positivity, monotonicity

## Abstract

For an unbalanced blow-up G(k) of a finite simple loopless connected C₄-free graph G = (V, E) with minimum degree δ(G) ≥ 1 and weight vector k ∈ ℤ_(≥ 1)^(V), the upper-bound defect decomposes into twin-duplication and shared-block components, D(G(k), â) = D_(twin)(â) + D_(block)(â). Previously, K₃(1, 2, 5) established the minimum base-graph order n_(min) = 3 for non-monotonicity of the ratio R_(G, k)(â) = D_(twin)(â)/D_(block)(â), with total blown-up order N = ∑_(v ∈ V)k_(v) = 8. We prove that N_(min) = 8 is globally sharp across all connected C₄-free graphs of any base-graph order n. Introducing the excess E = N − n = ∑_(v ∈ V)(k_(v) − 1), we first prove a Binary-Weight Monotonicity Law: whenever k ∈ {1, 2}^(V) and D_(block) > 0, R_(G, k)(â) is globally non-decreasing on ℤ_(≥ 2) by strict total positivity of order 2 (STP₂). As an immediate consequence, we establish the Excess-2 Monotonicity Law: every blow-up with E ≤ 2 (for any n) has a globally monotone or constant defect ratio on ℤ_(≥ 2). Thus any non-monotone instance satisfies E ≥ 3. For N ≤ 7, this eliminates all base graphs with n ≥ 5 without case checking, leaving only four non-star graph–order pairs: (K₃, 6), (K₃, 7), (P₄, 7), and (K₃⁺, 7). Exact shifted polynomial certification verifies that all 27 distinct defect-split signatures across these four pairs have globally sign-constant forward differences on all of ℤ_(≥ 2) (3 constant, 7 non-increasing, 17 non-decreasing).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| excess-2-monotonicity-law-global-minimum-reproduction-1.0.0.zip |  | `2f5dcc6c931fb6e30f78aeb14df0744175d5be51af71a89d1e0370ef303a247c` | [Zenodo](https://zenodo.org/records/25437486/files/excess-2-monotonicity-law-global-minimum-reproduction-1.0.0.zip?download=1) |
| Jung_2026_excess-2-monotonicity-law-global-minimum.pdf |  | `b4628fd2b8a9c2433c4a014df8648662b588792e4c92a48fc65b120210b97b89` | [Zenodo](https://zenodo.org/records/25437486/files/Jung_2026_excess-2-monotonicity-law-global-minimum.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h108.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h108.py` (-ISB, -ISBO): `N_MIN_GLOBAL=8 DISTINCT_E3_CERT=27 CONST=3 DEC=7 INC=17 E2_TESTED=49 WITNESS_N8=K3(1,2,5) MIN_TOTAL_N_CHECKS=92 STATUS=P`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25437486](https://doi.org/10.5281/zenodo.25437486) |

## Cite

```bibtex
@misc{jung25437485,
  author = {Jung, Henry Chan},
  title = {textbfThe Excess-2 Monotonicity Law and Global Minimum Blown-Up Order Nmin=8 for Defect Ratios of C4-Free Graphs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25437486}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
