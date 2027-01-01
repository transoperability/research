# Resolving boards for three complete graphs textnormalResearch note

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25628118](https://doi.org/10.5281/zenodo.25628118) · [All versions: 10.5281/zenodo.24706300](https://doi.org/10.5281/zenodo.24706300) · [Zenodo record](https://zenodo.org/records/25628118) · [한국어](README_KO.md)

**Keywords:** metric dimension, Cartesian products, resolving sets, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the Cartesian products of three complete graphs in Gledel and Jäger’s conjecture, the metric dimension equals half the sum of the factor orders when the sum is even and three times the smallest order exceeds the sum of the other two. Wu and Peng proved this first: their Theorem 1.1 gives the lower bound by global colour-count analysis and colour-class exchanges, and Gledel and Jäger’s Theorem 14 gives the matching upper bound. This note records a distinct, projection-based route to the lower bound, written as a proof sketch. Gledel and Jäger had bounded the answer between two consecutive integers and checked the conjecture by computer through sum 21. The two-peg route uses singleton counts, occurrence vectors, and a local-to-global lifting analysis. In this revision we resolve the smallest open case in lifting local collisions to the full board—identifying an explicit 8-row obstruction to naive lifting in the 4-row E = 0 path branch and closing it via a two-way singleton-forcing split—and check, across all 41 leaves of the 9 provisional M = 2 configurations, that 39 leaves admit a local collision avoiding every open fresh-path leaf and unassigned r-row, while the remaining 2 close by the singleton-forcing split; certifying colour exhaustion for the 39 direct leaves is a remaining step. Exhausting the starting configurations up to symmetry and writing out the M = 0, 1, 3 closures in full remain open steps.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-gj-even-sum-reproduction-1.0.4.zip |  | `f22447d8e5c51034c9de3808645a5eebed314292236baa693ac853a95387d0e3` | [Zenodo](https://zenodo.org/records/25628118/files/mathematica-gj-even-sum-reproduction-1.0.4.zip?download=1) |
| Jung_2026_mathematica-gj-even-sum.pdf |  | `0f02610c7365d50d7d693897cc864138ad4bf512af51ba49ac4016f106770906` | [Zenodo](https://zenodo.org/records/25628118/files/Jung_2026_mathematica-gj-even-sum.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `check_boundary_v02.py` (-ISB, -ISBO): `}`
- `check_exception_v01.py` (-ISB, -ISBO): `]`
- `check_one_missing_v02.py` (-ISB, -ISBO): `}`
- `check_projection_v01.py` (-ISB, -ISBO): `}`
- `check_review_scope_20261130.py` (-ISB, -ISBO): `All three witness-persistence controls passed`
- `check_three_missing_replay_v02.py` (-ISB, -ISBO): `}`
- `check_triple_v01.py` (-ISB, -ISBO): `]`
- `check_v07_table_scores.py` (-ISB, -ISBO): `]`
- `verify_local_certificates_v01.py` (-ISB, -ISBO): `}`
- `verify_local_to_global_v1.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25628118](https://doi.org/10.5281/zenodo.25628118) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25535122](https://doi.org/10.5281/zenodo.25535122) |

## Cite

```bibtex
@misc{jung24706300,
  author = {Jung, Henry Chan},
  title = {Resolving boards for three complete graphs textnormalResearch note},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628118}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
