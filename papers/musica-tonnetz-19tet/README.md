# The unanchored 32-edge optimum for the 12-TET Tonnetz in cyclic (19,3) configurations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25212274](https://doi.org/10.5281/zenodo.25212274) · [All versions: 10.5281/zenodo.24706041](https://doi.org/10.5281/zenodo.24706041) · [Zenodo record](https://zenodo.org/records/25212274) · [한국어](README_KO.md)

**Keywords:** Tonnetz, cyclic configurations, Levi graphs, maximum common edge subgraph, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Paweł Nurowski preserved 32 of the 36 edges of the 12-TET Tonnetz with 16 triad images prescribed in one target. We let all 24 images vary and allow every cyclic configuration of type (19,3). The maximum remains 32. The 126 normalized base triples fall into three affine classes of sizes 54, 54, and 18. Version 1.0.2 adds the affine reduction and short-cycle counts, and establishes an exact optimum of 29 for the class represented by {0,1,8} through an exhaustive cycle-transversal search. The class represented by {0,1,3} remains between 30 and 31 in this analysis. The archive includes the 32-edge injection, exact checkers and solver logs. Previous version: https://doi.org/10.5281/zenodo.24983042.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_musica-tonnetz-19tet.pdf](Jung_2026_musica-tonnetz-19tet.pdf) | 123,300 | `d005f866cb1e65f355dd5b784e1c3b3bf439b0207ac144f6f6a0c01df9d9c887` | [Zenodo](https://zenodo.org/records/25212274/files/Jung_2026_musica-tonnetz-19tet.pdf?download=1) |
| musica-tonnetz-19tet-reproduction-1.0.2.zip | 143,651 | `507b987d6b67a63756f1e2520dff81782f9725aa5feaf7cffe02cd855e202204` | [Zenodo](https://zenodo.org/records/25212274/files/musica-tonnetz-19tet-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verification/check_affine_orbits.py`: `compiled, no output`
- `verification/check_class3_optimum.py`: `compiled, no output`
- `verification/check_musica_classes.py`: `compiled, no output`
- `verification/check_musica_witness.py`: `compiled, no output`
- `verification/tonnetz_19tet_pilot.py`: `compiled, no output`
- `verification/tonnetz_all_19_3_check.py`: `compiled, no output`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25212274](https://doi.org/10.5281/zenodo.25212274) |

## Cite

```bibtex
@misc{jung24706041,
  author = {Jung, Henry Chan},
  title = {The unanchored 32-edge optimum for the 12-TET Tonnetz in cyclic (19,3) configurations},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25212274}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
