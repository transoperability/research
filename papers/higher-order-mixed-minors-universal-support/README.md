# Higher-Order Mixed Minors and Universal Support Collapse in Signed Cycles of Stone's Conjecture

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25485590](https://doi.org/10.5281/zenodo.25485590) · [All versions: 10.5281/zenodo.25397563](https://doi.org/10.5281/zenodo.25397563) · [Zenodo record](https://zenodo.org/records/25485590)

**Keywords:** linear complementarity, principal pivot transform, Stone's conjecture, signed cycles, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier 2 × 2 mixed-minor analyses of Sen Cao’s signed-cycle normal form for R. E. Stone’s linear complementarity conjecture (doi:10.5281/zenodo.24807311) relied on Cao’s Jacobi support restriction and left adjacent negative pairs unexcluded in the all-positive four-cycle (k₊ = 4) while leaving the alternating-sign four-cycle (k₊ = 2 opposite) completely unconstrained even when all four cycle positions are negative. Lifting the local hypothesis from 2 × 2 minors to d_(kk)-free mixed principal minors of orders 2, …, m in M and its principal pivot transform M^(α), we prove via Tucker’s complementary minor identity det M^(α)[S^(c) ∪ {k}] = −det M[S ∪ {k}] that for every signed m-cycle B with det (B) = −1 (m ≥ 4) and without using Jacobi support, nonnegativity of order ≤ m − 1 mixed minors already kills N_(k) = ℤ₄ in k₊ = 2 opposite (15/15 → 14/15) and, for every m ≥ 4 and every i with r_(k, i) ≠ 0, kills the m − 3 column coordinates c_(j, k), j ∈ {i + 1, …, i + m − 3}; adding order-m mixed-minor nonnegativity forces c_(j, k)r_(k, i) = 0 for all j ≢ i − 1 (mod m). Consequently, across all four signed four-cycle classes (k₊ ∈ {4, 0, 2 adj, 2 opp}), every outside row with |supp (r_(k, •))| ≥ 2 (all 11/15 non-singleton negative sets N_(k)) forces c_(•, k) = 0, leaving only singletons N_(k) = {i} with supp (c_(•, k)) ⊆ {i − 1}. An exact pure-integer Python 3 script verifies all 4 sign classes across 15 subsets and 80 nonzero sign vectors, 39 complementary arc-minor identities for m ∈ {4, 5, 6}, and a negative scope control separating order ≤ 3 from order 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_higher-order-mixed-minors-universal-support.pdf](Jung_2026_higher-order-mixed-minors-universal-support.pdf) | 74,848 | `3d6bb87981cd7593034f8ee7adc6831d6dd1d60e928be5f1e01f0b9a94eebe55` | [Zenodo](https://zenodo.org/records/25485590/files/Jung_2026_higher-order-mixed-minors-universal-support.pdf?download=1) |
| higher-order-mixed-minors-universal-support-reproduction-1.0.1.zip | 81,486 | `1cdcc9138eb4273637ed0d4e4f5bc00ac98915f0cdfcc680f8091012f160941f` | [Zenodo](https://zenodo.org/records/25485590/files/higher-order-mixed-minors-universal-support-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SIGNED_CYCLE_HIGHER_MINORS_PASS m4_classes=4 arc_minor_checks=39 neg_ctrl=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25485590](https://doi.org/10.5281/zenodo.25485590) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397564](https://doi.org/10.5281/zenodo.25397564) |

## Cite

```bibtex
@misc{jung25397563,
  author = {Jung, Henry Chan},
  title = {Higher-Order Mixed Minors and Universal Support Collapse in Signed Cycles of Stone's Conjecture},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25485590}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
