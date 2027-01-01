# textbfThe Universal Excess-3 Monotonicity Law and Exact Global Minimum Excess Emin=4 for Defect Ratios of C4-Free Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25437552](https://doi.org/10.5281/zenodo.25437552) · [All versions: 10.5281/zenodo.25437551](https://doi.org/10.5281/zenodo.25437551) · [Zenodo record](https://zenodo.org/records/25437552)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, neighborhood-supported weightings, $C_4$-free graphs, unbalanced graph blow-up, defect ratio, excess, unimodality, total positivity

## Abstract

For an unbalanced blow-up G(k) of a finite simple loopless connected C₄-free graph G = (V, E) with minimum degree δ(G) ≥ 1, weight vector k ∈ ℤ_(≥ 1)^(V), and excess E(k) = ∑_(v ∈ V)(k_(v) − 1) = N − n, the upper-bound defect decomposes as D_(twin)(â) + D_(block)(â). Previously, E(k) ≤ 2 was shown to enforce global monotonicity of the defect ratio R_(G, k)(â) = D_(twin)(â)/D_(block)(â) on ℤ_(≥ 2), while the smallest-order non-monotone witnesses K₃(1, 2, 5) and P₄(1, 2, 5, 1) have excess E = 5, leaving open whether E_(min) ∈ {3, 4, 5}. We resolve this question completely by proving E_(min) = 4. First, combining a reciprocal-sum lemma with a Pascal-telescoping domination bound, we prove the Universal Excess-3 Monotonicity Law: every blow-up of any connected C₄-free graph of any order n with E(k) ≤ 3 and D_(block) > 0 has a globally monotone or constant defect ratio on ℤ_(≥ 2). Second, we construct an explicit 8-vertex tree T₈ with excess E = 4 (N = 12) whose defect ratio collapses to R_(T₈, k)(â) = 1 + â/(â² + 7â + 22). Its forward difference numerator is 22 − â(â + 1), proving an inverted-U unimodal profile that rises strictly to a unique global maximum 87/82 at â = 5 and falls strictly to 1⁺ for all â ≥ 5.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-excess-3-monotonicity-law-exact.pdf |  | `6f4a800ebbcbbd86251b20165001868e4a78c4d810d3b87bf1d5407e7fd23f2d` | [Zenodo](https://zenodo.org/records/25437552/files/Jung_2026_universal-excess-3-monotonicity-law-exact.pdf?download=1) |
| universal-excess-3-monotonicity-law-exact-reproduction-1.0.0.zip |  | `614064ed3ca691985717b38485c98893539b30d13f837feaf5d5b6911e57ea2f` | [Zenodo](https://zenodo.org/records/25437552/files/universal-excess-3-monotonicity-law-exact-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h109.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h109.py` (-ISB, -ISBO): `E_MIN_GLOBAL=4 E3_CERT_PAIRS=91 E3_GRID=900 WITNESS=T8(4,2,1^6) N_WITNESS=12 PEAK_A=5 PEAK_VAL=87/82 EXCESS_CHECKS=236 S`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25437552](https://doi.org/10.5281/zenodo.25437552) |

## Cite

```bibtex
@misc{jung25437551,
  author = {Jung, Henry Chan},
  title = {textbfThe Universal Excess-3 Monotonicity Law and Exact Global Minimum Excess Emin=4 for Defect Ratios of C4-Free Graphs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25437552}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
