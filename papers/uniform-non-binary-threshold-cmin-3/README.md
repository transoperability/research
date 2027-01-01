# The Uniform Non-Binary Threshold cmin=3, the t <= 6s Monotonicity Law, and Exact Minimum Support |A|min=8 for Defect Ratios of C4-Free Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25443662](https://doi.org/10.5281/zenodo.25443662) · [All versions: 10.5281/zenodo.25441249](https://doi.org/10.5281/zenodo.25441249) · [Zenodo record](https://zenodo.org/records/25443662)

**Keywords:** neighborhood-supported weightings, C4-free graphs, unbalanced graph blow-up, defect ratio, uniform weights, unimodality, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs, total positivity

## Abstract

For an unbalanced blow-up G(k) of a finite simple loopless connected C₄-free graph G = (V, E) with minimum degree δ(G) ≥ 1, the upper-bound defect of the neighborhood-supported weighting count decomposes as D_(twin)(â) + D_(block)(â). Previously, binary blow-up weights k ∈ {1, 2}^(V) were shown to force global monotonicity of the defect ratio R_(G, k)(â) = D_(twin)(â)/D_(block)(â) on ℤ_(≥ 2), while the global minimum-excess witness T₈(4, 2, 1⁶) (E_(min) = 4) required two distinct inflated weights (4, 2), leaving open the smallest uniform non-binary weight c ≥ 3 admitting non-monotonicity under k ∈ {1, c}^(V). We resolve this question completely by proving c_(min) = 3 and deriving the exact structural threshold. Writing A = {v ∈ V: k_(v) = 3}, t = |{v ∈ A: d_(v)(k) = 2}|, and s = |{v ∈ A: d_(v)(k) ≥ 4}|, we establish the Universal t ≤ 6s Monotonicity Law: whenever t ≤ 6s (or s = 0), R_(G, k)(â) is globally monotone or constant on ℤ_(≥ 2) for every connected C₄-free graph G of arbitrary order n. Consequently, any non-monotone instance with k ∈ {1, 3}^(V) must satisfy s ≥ 1 and t ≥ 6s + 1 ≥ 7, forcing |A| ≥ 8. We prove this bound is doubly sharp by constructing a 19-vertex tree T₁₉ with k ∈ {1, 3}¹⁹, s = 1, t = 7, and |A| = 8 whose defect ratio collapses to R_T_19,k(a)=(1)/(5)(a+33+16a+4). It drops strictly from R(2) = 13/15 to a unique global minimum R(3) = 6/7, recovers symmetrically to R(4) = 13/15, crosses 1 exactly at â = 8, and diverges to +∞.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| uniform-non-binary-threshold-cmin-3-reproduction-1.0.1.zip |  | `6abc004735e1e86db9c4ff589f5e043c331633108466f37b6b6ce1022d7b2a69` | [Zenodo](https://zenodo.org/records/25443662/files/uniform-non-binary-threshold-cmin-3-reproduction-1.0.1.zip?download=1) |
| Jung_2026_uniform-non-binary-threshold-cmin-3.pdf |  | `7db9c07295d76289cdaaa36a80c1fbd886ce72eeee10a3cb3ec4598aef20b73b` | [Zenodo](https://zenodo.org/records/25443662/files/Jung_2026_uniform-non-binary-threshold-cmin-3.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h110.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h110.py` (-ISB, -ISBO): `C_MIN=3 A_MIN=8 THRESHOLD_LAW=t<=6s T19_N=19 R2=13/15 R3=6/7 R4=13/15 EXACT_ONE_A=8 UNIFORM_CHECKS=935 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25443662](https://doi.org/10.5281/zenodo.25443662) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25441250](https://doi.org/10.5281/zenodo.25441250) |

## Cite

```bibtex
@misc{jung25441249,
  author = {Jung, Henry Chan},
  title = {The Uniform Non-Binary Threshold cmin=3, the t <= 6s Monotonicity Law, and Exact Minimum Support |A|min=8 for Defect Ratios of C4-Free Graphs},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25443662}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
