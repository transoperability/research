# Excluding the 20-25 Split in Mixed Covering Code K(1,5)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-30 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25766692](https://doi.org/10.5281/zenodo.25766692) · [All versions: 10.5281/zenodo.24705568](https://doi.org/10.5281/zenodo.24705568) · [Zenodo record](https://zenodo.org/records/25766692) · [한국어](README_KO.md)

**Keywords:** covering codes, ternary packings, Delsarte bound, Hamming spaces, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the radius-one covering problem with one binary and five ternary coordinates tabulated by Bertolo, Östergård and Weakley and by Kolev, a covering of size 45 cannot have 20 words in one binary half and 25 in the other. A spanning forest of nearby centers forces at least four repeated ball incidences in the smaller half, where the covering allows at most two. The argument uses the ternary packing upper bound A₃(5, 3) ≤ 18, which we prove self-containedly via a Delsarte-polynomial dual certificate (forcing average distance distribution (10, 5, 2) at equality), while the matching lower bound A₃(5, 3) ≥ 18 is given by an explicit distance-three packing; an optional DRAT certificate is archived in version 1.0.3. Brouwer’s table gives the same packing value, and the tabulated covering bounds are 45 and 54. We separate the exact input and certificate dependencies of A₃(5, 3) = 18 from those of the (20, 25) split exclusion and auxiliary LP/MILP bounds, and give simple preprocessing reductions that reuse the existing CNF/DRAT and packing-bound certificates across candidate sets and covering sizes M ∈ {41, …, 46}. At size 45, the splits (21, 24) and (22, 23) remain open, as does the existence of a covering of size at most 53.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_informatica-k15-mixed-covering.pdf |  | `316c10585b6fcdbbe1357ab183a700bd2724ffaf6a84d9ff0a83beb9d9718c0c` | [Zenodo](https://zenodo.org/records/25766692/files/Jung_2026_informatica-k15-mixed-covering.pdf?download=1) |
| informatica-k15-mixed-covering-reproduction-1.0.7.zip |  | `2b89a19d1b83f6825f82f17e2cddbc151bd348d4bd84b5de1152d361b753422e` | [Zenodo](https://zenodo.org/records/25766692/files/informatica-k15-mixed-covering-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_k15_dependency_v2.py` (-IB, -IBO): `K15_DEP_V2_PARTIAL checks=9 fails=0 pairs=153 a353=18_delsarte cnf_vars=54675 cnf_checked=0 drat=ABSENT drat_checked=0 d`
- `verify_k15_v1.py` (-IB, -IBO): `K15_PARTIAL a353=ge18_witness_only m54=54 split2025_killed=conditional_on_a353_le_18 vanwee_ceil=44 haas_lb=44 z3shift=5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25766692](https://doi.org/10.5281/zenodo.25766692) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25753336](https://doi.org/10.5281/zenodo.25753336) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25613942](https://doi.org/10.5281/zenodo.25613942) |

## Cite

```bibtex
@misc{jung24705568,
  author = {Jung, Henry Chan},
  title = {Excluding the 20-25 Split in Mixed Covering Code K(1,5)},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25766692}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
