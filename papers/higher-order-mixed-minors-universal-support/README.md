# Higher-Order Mixed Minors and Universal Support Collapse in Signed Cycles of Stone's Conjecture

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25780529](https://doi.org/10.5281/zenodo.25780529) · [All versions: 10.5281/zenodo.25397563](https://doi.org/10.5281/zenodo.25397563) · [Zenodo record](https://zenodo.org/records/25780529)

**Keywords:** linear complementarity, principal pivot transform, Stone's conjecture, signed cycles, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier 2 × 2 mixed-minor analyses of Sen Cao’s signed-cycle normal form for R. E. Stone’s linear complementarity conjecture (doi:10.5281/zenodo.24807311) left adjacent negative pairs unexcluded in the all-positive four-cycle (k₊ = 4) and left the alternating-sign four-cycle (k₊ = 2 opposite) unconstrained even when all four cycle positions are negative. Cao’s order- < m support restriction leaves the three boundary coordinates {i, i − 1, i − 2} alive for each i with r_(k, i) ≠ 0. We give the complete monomial classification of all d_(kk)-free mixed principal minors (nonzero precisely on contiguous arcs), the exact signed arc-minor formula behind Cao’s argument, the two boundary inequalities, sharpness families showing neither boundary coordinate can be removed at order < m for any m ≥ 4, and the conditional collapse obtained by adding order-m mixed-minor nonnegativity: c_(j, k)r_(k, i) = 0 for all j ≢ i − 1 (mod m), so every outside row with |supp (r_(k, •))| ≥ 2 forces c_(•, k) = 0. Consequently, across all four signed four-cycle classes (k₊ ∈ {4, 0, 2 adj, 2 opp}), the order-by-order surviving subset counts (14/15 → 8/15 → 4/15 for k₊ ∈ {4, 0}, 15/15 → 11/15 → 4/15 for k₊ = 2 adj, and 15/15 → 14/15 → 4/15 for k₊ = 2 opp) hold for arbitrary real columns c_(•, k) and every row with r_(k, i) < 0 on N_(k) and r_(k, i) = 0 off N_(k). A self-contained pure-integer Python 3 script verifies the exhaustive four-cycle table, the monomial classification across m ∈ {4, 5, 6}, all starting-index arc-minor identities, both boundary sharpness families, and a negative scope control separating order ≤ 3 from order 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_higher-order-mixed-minors-universal-support.pdf |  | `c1d30bd1fbc07210e615e25ce00ac62de143a0016b9d4eee56abf8570f989939` | [Zenodo](https://zenodo.org/records/25780529/files/Jung_2026_higher-order-mixed-minors-universal-support.pdf?download=1) |
| higher-order-mixed-minors-universal-support-reproduction-1.0.2.zip |  | `425f35d095be17780e9c5d8cdb6e314d0edd043fe65f2a9eab0a663153b78014` | [Zenodo](https://zenodo.org/records/25780529/files/higher-order-mixed-minors-universal-support-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SIGNED_CYCLE_HIGHER_MINORS_PASS m4_classes=4 monomial_subsets=106 arc_minor_checks=198 sharpness_gates=6 neg_ctrl=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25780529](https://doi.org/10.5281/zenodo.25780529) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25485590](https://doi.org/10.5281/zenodo.25485590) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397564](https://doi.org/10.5281/zenodo.25397564) |

## Cite

```bibtex
@misc{jung25397563,
  author = {Jung, Henry Chan},
  title = {Higher-Order Mixed Minors and Universal Support Collapse in Signed Cycles of Stone's Conjecture},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25780529}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
