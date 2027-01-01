# A DRAT certificate for (A3(5,3)=18) and exclusion of the ((20,25)) split in (K(1,5))

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25613942](https://doi.org/10.5281/zenodo.25613942) · [All versions: 10.5281/zenodo.24705568](https://doi.org/10.5281/zenodo.24705568) · [Zenodo record](https://zenodo.org/records/25613942) · [한국어](README_KO.md)

**Keywords:** covering codes, ternary packings, Hamming spaces, DRAT certificates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the radius-one covering problem with one binary and five ternary coordinates tabulated by Bertolo, Östergård and Weakley and by Kolev, a covering of size 45 cannot have 20 words in one binary half and 25 in the other. A spanning forest of nearby centers forces at least four repeated ball incidences in the smaller half, where the covering allows at most two. The argument uses the ternary packing upper bound A₃(5, 3) ≤ 18, whose proof rests on a DRAT certificate verified by drat-trim, while the matching lower bound A₃(5, 3) ≥ 18 is given by an explicit distance-three packing. Brouwer’s table gives the same packing value, and the tabulated covering bounds are 45 and 54. We separate the exact input and certificate dependencies of A₃(5, 3) = 18 from those of the (20, 25) split exclusion and auxiliary LP/MILP bounds, and give simple preprocessing reductions that reuse the existing CNF/DRAT and packing-bound certificates across candidate sets and smaller covering sizes M ∈ {43, 44, 45}. At size 45, the splits (21, 24) and (22, 23) remain open, as does the existence of a covering of size at most 53.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_informatica-k15-mixed-covering.pdf](Jung_2026_informatica-k15-mixed-covering.pdf) | 128,665 | `40c6c3735baa71ed494f322b0663c1eefaf676d08581e3aa47b1617463991baf` | [Zenodo](https://zenodo.org/records/25613942/files/Jung_2026_informatica-k15-mixed-covering.pdf?download=1) |
| informatica-k15-mixed-covering-reproduction-1.0.4.zip | 148,893 | `b4ec70f75faaa584c291416550b40f7b238811239f45e2feed082ad513b72111` | [Zenodo](https://zenodo.org/records/25613942/files/informatica-k15-mixed-covering-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_k15_dependency_v2.py` (-IB, -IBO): `K15_DEP_V2_PASS checks=8 fails=0 pairs=153 cnf_vars=54675 drat_adds=156057 drat_dels=127610 ast=0/0/0/0/0`
- `verify_k15_v1.py` (-IB, -IBO): `K15_VERIFIED a353=18 m54=54 split2025_killed=True vanwee_ceil=44 haas_lb=44 z3shift=54`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25613942](https://doi.org/10.5281/zenodo.25613942) |
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25245310](https://doi.org/10.5281/zenodo.25245310) |

## Cite

```bibtex
@misc{jung24705568,
  author = {Jung, Henry Chan},
  title = {A DRAT certificate for (A3(5,3)=18) and exclusion of the ((20,25)) split in (K(1,5))},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25613942}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
