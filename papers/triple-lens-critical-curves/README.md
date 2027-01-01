# Nesting bounds and configurations of triple-lens critical curves

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25236549](https://doi.org/10.5281/zenodo.25236549) · [All versions: 10.5281/zenodo.24729917](https://doi.org/10.5281/zenodo.24729917) · [Zenodo record](https://zenodo.org/records/25236549)

**Keywords:** gravitational microlensing, triple point-mass lenses, critical curves, nesting trees, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For three point masses, winding inequalities bound the depth of the signed nesting tree by four. The 24 tags that satisfy these constraints include all eleven published types. The enumeration alone does not imply geometric realizability.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| triple-lens-critical-curves-reproduction-1.0.2.zip | 155,378 | `21a94edc6171f210c20d732cea5d4ef6ca9f6fee99bff42ef52cbf0eb606c22d` | [Zenodo](https://zenodo.org/records/25236549/files/triple-lens-critical-curves-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_triple-lens-critical-curves.pdf](Jung_2026_triple-lens-critical-curves.pdf) | 121,033 | `334b131e0aea34e12b7ba005b6c44d8ac76ead2661b366f43fc82350f833983a` | [Zenodo](https://zenodo.org/records/25236549/files/Jung_2026_triple-lens-critical-curves.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TripleLensSoundness.lean`: `'TripleLens.all_dh11_in_admissible24' does not depend on any axioms`
- `verify_triple_lens.py` (-ISB, -ISBO): `ASTRA TRIPLE LENS VERIFIED (-O IMMUNE): benchmarks=4/4 ref_witnesses=14/14 conquest_1_0p1_0p01=9/9 phase_witnesses=4/4 c`
- `check_tree_catalog.py` (-ISB, -ISBO): `TRIPLE_LENS_CATALOG_PASS tags=24 poles=3 finite_zeros=4`
- `verify_triple_lens_v3.py` (-ISB, -ISBO): `ASTRA TRIPLE LENS V3 VERIFIED (-O IMMUNE): catalog=24(max_depth=4,11+13) benchmarks=4/4 ref_witnesses=14/14 conquest_1_0`
- `verify_triple_lens_v2.py` (-ISB, -ISBO): `ASTRA TRIPLE LENS VERIFIED (-O IMMUNE): benchmarks=4/4 ref_witnesses=14/14 conquest_1_0p1_0p01=9/9 phase_witnesses=4/4 c`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25236549](https://doi.org/10.5281/zenodo.25236549) |

## Cite

```bibtex
@misc{jung24729917,
  author = {Jung, Henry Chan},
  title = {Nesting bounds and configurations of triple-lens critical curves},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25236549}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
