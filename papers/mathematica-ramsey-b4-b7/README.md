# Sixteen neighborhood cases for the book Ramsey number R(B4,B7)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2027-01-01 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25847696](https://doi.org/10.5281/zenodo.25847696) · [All versions: 10.5281/zenodo.24706790](https://doi.org/10.5281/zenodo.24706790) · [Zenodo record](https://zenodo.org/records/25847696) · [한국어](README_KO.md)

**Keywords:** book Ramsey numbers, Goodman's identity, SAT, DRAT, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the four-page and seven-page books in Rousseau and Sheehan’s Ramsey problem, every red–blue coloring on 22 vertices avoiding a red four-page book and a blue seven-page book has a vertex whose red degree and two same-color neighborhood edge counts form one of sixteen triples. We derive the triples by retaining the slack in the book constraints in Goodman’s triangle identity. The archive contains SAT encodings whose unsatisfiability would restrict the maximum red degree to 9, 10 or 11 and exclude four specified symmetry actions; the 22 CNF/DRAT certificates themselves are not bundled in this archive, so those exclusions are conditional on the external DRAT replay described in verification/SAT_REPLAY.md. Direct common-neighbor counts and exhaustive pure-Python branch-and-bound verify that neither the published 21-vertex coloring nor a separately constructed 21-vertex coloring admits a one-vertex extension to 22 vertices, and the global slack inequality restricts any Δ_(R) = 9 coloring on 22 vertices to five degree distributions with n₅ = n₆ = 0 and n₉ ≥ 18. We further prove that any (4, 7)-avoiding coloring of K₂₂ has at least 6 vertices (and at least 11 when Δ_(R) = 9, with equality forcing 9-regularity), leaving exactly 2,541 admissible degree distributions across Δ_(R) ∈ {9, 10, 11}, that the red neighborhoods realizing (9, 13, 35), (9, 13, 36), (11, 16, 29), or (11, 16, 30) have no blue B₇ spine inside the neighborhood, that the seven extremal blue neighborhoods at degrees 10 and 11 automatically avoid both books internally, and that the 22-vertex near-witness C_BEST_ERR2_n22 admits no (4, 7)-avoiding repair within 4 edge-color changes (13,380 states) without a satisfiability solver. Lidický, McKinley, Pfender and Van Overberghe give the bounds 22 and 23 in Table 1. Two preprints posted after the literature comparison of December 1, 2026 claim the value 22 by computer-assisted case exclusion; neither has undergone peer review, and the present paper neither uses nor checks those claims. The interval 22 ≤ R(B₄, B₇) ≤ 23 is therefore the last peer-reviewed state, with the value 22 claimed but not yet independently confirmed in the literature.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-ramsey-b4-b7-reproduction-1.0.9.zip | 176,620 | `8358e95b481345643fb7860edd88a6d2c8495acf23ea97b28ba8ed13b699d98c` | [Zenodo](https://zenodo.org/records/25847696/files/mathematica-ramsey-b4-b7-reproduction-1.0.9.zip?download=1) |
| [Jung_2026_mathematica-ramsey-b4-b7.pdf](Jung_2026_mathematica-ramsey-b4-b7.pdf) | 141,794 | `07bee8a8b78020df88e4b56c764e5ee90c2770a01e120b99d11ea7cdb3ef52db` | [Zenodo](https://zenodo.org/records/25847696/files/Jung_2026_mathematica-ramsey-b4-b7.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_ramsey_104.py` (-ISB, -ISBO): `RAMSEY_104_VERIFIED ext_lmpv=0 ext_ind=0 delta9_dists=5 neg_ctrl=2/2`
- `verify_ramsey_105.py` (-ISB, -ISBO): `RAMSEY_105_VERIFIED dists=2541 k_min_all=6 k_min_d9=11 c_best_table1=14 neg_ctrl=2/2`
- `verify_ramsey_106.py` (-ISB, -ISBO): `RAMSEY_106_VERIFIED repair4_states=13380 repair4_found=False blue_local=7 neg_ctrl=2/2`
- `verify_ramsey_b4_b7_v1.py` (-ISB, -ISBO): `PURE-PYTHON READ-ONLY VERIFICATIONS PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2027-01-01 | [10.5281/zenodo.25847696](https://doi.org/10.5281/zenodo.25847696) |
| 1.0.8 | 2027-01-01 | [10.5281/zenodo.25842537](https://doi.org/10.5281/zenodo.25842537) |
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25829446](https://doi.org/10.5281/zenodo.25829446) |
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25821105](https://doi.org/10.5281/zenodo.25821105) |
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24978702](https://doi.org/10.5281/zenodo.24978702) |

## Cite

```bibtex
@misc{jung24706790,
  author = {Jung, Henry Chan},
  title = {Sixteen neighborhood cases for the book Ramsey number R(B4,B7)},
  year = {2027},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25847696}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
