# The symmetrized path/cycle relaxation for MR grid codes stops at Km = ⌊(m+3)/2⌋

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25626342](https://doi.org/10.5281/zenodo.25626342) · [All versions: 10.5281/zenodo.25626341](https://doi.org/10.5281/zenodo.25626341) · [Zenodo record](https://zenodo.org/records/25626342)

**Keywords:** maximally recoverable grid codes, symmetric relaxation, Catalan numbers, linear system, characteristic gap, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We prove Kurz’s conjecture (arXiv:2612.39280v1, Remark 4.2) that the S_(m)-symmetrized linear system (3) has an integral solution at cutoff K_(m) = ⌊(m + 3)/2⌋ for every m ≥ 3, by an explicit Catalan-type closed form; hence that relaxation cannot yield K_(m) + 1. We show that m! b̄(S) ∈ ℤ for every edge set S, so the rescaled solution β = m! b̄ solves the symmetrized system in ℤ/p^(s)ℤ for every prime p and every s ≥ 1. We also determine the exact uniqueness structure: after fixing all shapes with at most r − 1 edges (r = ⌈m/2⌉) to (−1)^(j_(σ)), the solution is unique at the level of (j, c)-aggregates x_(j, c) for both even and odd m, whereas at the shape level it forms an affine space of dimension ∑(p(j, c) − 1). Finally, we record the exact residuals of the zero extension from m = 2r to m = 2r + 1. This is a statement about one proof method, not a bound on the field size q_(p)(m, n, 1, 1, 1); Kurz’s Open Problem 1 remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_symmetrized-path-cycle-relaxation-mr-grid.pdf |  | `a7e9c510a637f7b2eda3e939f6532ddbc6300b83f9af8ff58c2cb7229e3cc83c` | [Zenodo](https://zenodo.org/records/25626342/files/Jung_2026_symmetrized-path-cycle-relaxation-mr-grid.pdf?download=1) |
| symmetrized-path-cycle-relaxation-mr-grid-reproduction-1.0.0.zip |  | `917c972338a0edcede97feffe25183e1ec49d45464634def1c29a97b28acc6c6` | [Zenodo](https://zenodo.org/records/25626342/files/symmetrized-path-cycle-relaxation-mr-grid-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `code`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `kurz_2612_39280_km_barrier.lean`: `'KurzKmBarrier.T16_catalan_ceiling_jump_values' does not depend on any axioms`
- `verify_kurz_2612_39280_km_barrier.c` (-O0, -O3): `SUMMARY|PASS_ALL|60/60|FNV1A_64=cbda6a023fce0f41|MUT=NONE`
- `check_independent_kmbarrier.py` (-ISB, -ISBO): `SUMMARY ALL PASS | failures 0 | 6.0 s`
- `verify_kurz_2612_39280_km_barrier.py` (-ISB, -ISBO): `SUMMARY|PASS_ALL|60/60|FNV1A_64=cbda6a023fce0f41|MUT=NONE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25626342](https://doi.org/10.5281/zenodo.25626342) |

## Cite

```bibtex
@misc{jung25626341,
  author = {Jung, Henry Chan},
  title = {The symmetrized path/cycle relaxation for MR grid codes stops at Km = ⌊(m+3)/2⌋},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626342}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
