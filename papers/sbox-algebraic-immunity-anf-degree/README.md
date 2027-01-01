# Exact Algebraic Profiles of Five Deployed S-Boxes: Graph Algebraic Immunity, the Courtois–Pieprzyk Quadratic Count r₂, and Component ANF Degree

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.24984107](https://doi.org/10.5281/zenodo.24984107) · [All versions: 10.5281/zenodo.24869012](https://doi.org/10.5281/zenodo.24869012) · [Zenodo record](https://zenodo.org/records/24984107) · [한국어](README_KO.md)

**Keywords:** S-box invariants, algebraic normal form, Boolean functions, binary matrix rank, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For five deployed S-boxes — PRESENT, MIDORI-Sb_0, SKINNY-4, GIFT-4 (all n=4) and AES (n=8) — we recompute, over F_2 and with integer arithmetic only, three exact algebraic invariants: the minimum and maximum algebraic degree of the nonzero component functions λ· S, the number r_1 of linearly independent affine equations satisfied by the graph {(x,S(x))}, and the number r_2 of linearly independent equations of degree ≤2 in the 2n input–output variables. Writing m_d=_(i≤ d)C(2n,i) for the number of monomials of degree ≤ d and E_d for the evaluation matrix on the graph, r_d=m_d-rankE_d, so r_2≥ m_2-2^n always. All four 4-bit boxes attain the bound with equality, r_1=0 and r_2=21=37-16, i.e. rankE_2=16; AES has r_1=0 and r_2=39=137-98. In every case r_1=0<r_2, hence graph algebraic immunity 2. All 255 nonzero components of the AES S-box reach the maximal degree 7; the four 4-bit boxes have component degrees in [2,3]. The counts are established twice: by rank subtraction in two independent implementations (different field construction, different elimination pivot, different monomial enumeration), and checked by extracting a kernel basis from the column elimination and re-evaluating each polynomial on the whole graph.
Version note. The title-page author block now uses the standard affiliation line (B2AGI · TRANSOPERABILITY) and a linked ORCID, as in our other records. The text, proofs and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_sbox-algebraic-immunity-anf-degree.pdf](Jung_2026_sbox-algebraic-immunity-anf-degree.pdf) | 80,050 | `md5:5ce6f94bd9e8c9d867625c28673bd78d` | [Zenodo](https://zenodo.org/records/24984107/files/Jung_2026_sbox-algebraic-immunity-anf-degree.pdf?download=1) |
| sbox-algebraic-immunity-anf-degree-1.0.1.zip | 90,796 | `md5:d1c056a3d81af618f5c57ed4b6a10a9a` | [Zenodo](https://zenodo.org/records/24984107/files/sbox-algebraic-immunity-anf-degree-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984107](https://doi.org/10.5281/zenodo.24984107) |
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24869015](https://doi.org/10.5281/zenodo.24869015) |

## Cite

```bibtex
@misc{jung24869012,
  author = {Jung, Henry Chan},
  title = {Exact Algebraic Profiles of Five Deployed S-Boxes: Graph Algebraic Immunity, the Courtois–Pieprzyk Quadratic Count r₂, and Component ANF Degree},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24984107}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
