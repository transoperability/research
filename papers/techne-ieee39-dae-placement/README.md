# Phasor placement bounds for joint prolongation of non-Kron power system models

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-08 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.24976776](https://doi.org/10.5281/zenodo.24976776) · [All versions: 10.5281/zenodo.24706056](https://doi.org/10.5281/zenodo.24706056) · [Zenodo record](https://zenodo.org/records/24976776) · [한국어](README_KO.md)

**Keywords:** phasor measurement placement, algebraic observability, differential-algebraic equations, IEEE 39-bus, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Kandivalasa and Netto's IEEE 39-bus model requires at least five phasor measurement units for full column rank under joint prolongation to depth three, and at least nine when measurements are confined to non-generator buses. Counting unknowns and equations gives a necessary placement inequality at every depth that is independent of the number of buses. The Lean 4 kernel checks the counting identity and both exclusions, and elimination over two prime fields verifies 72 five-generator placements and one nine-unit non-generator placement in the implemented Jacobian family. Kandivalasa and Netto obtain rank 257 with all ten generator buses measured using stator-only prolongation. The corresponding calculation reproduces that rank. In the implemented joint-rank test, five PMUs suffice where the reported Case 3 placement uses ten; the specializations assign phasor derivatives independently of the differentiated circle equations. Whether five PMUs attain full column rank on admissible constant-input trajectories, the classification of mixed placements and the characterization of rank loss on such trajectories remain open here.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_techne-ieee39-dae-placement.pdf](Jung_2026_techne-ieee39-dae-placement.pdf) | 143,308 | `md5:15dedf1806fc061d21ea211ad8461698` | [Zenodo](https://zenodo.org/records/24976776/files/Jung_2026_techne-ieee39-dae-placement.pdf?download=1) |
| techne-ieee39-dae-placement-1.0.1.zip | 173,418 | `md5:02abcceb574d7358934b873a3c43f723` | [Zenodo](https://zenodo.org/records/24976776/files/techne-ieee39-dae-placement-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-08 | [10.5281/zenodo.24976776](https://doi.org/10.5281/zenodo.24976776) |
| 1.0.0 | 2026-12-01 | [10.5281/zenodo.24706057](https://doi.org/10.5281/zenodo.24706057) |

## Cite

```bibtex
@misc{jung24706056,
  author = {Jung, Henry Chan},
  title = {Phasor placement bounds for joint prolongation of non-Kron power system models},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24976776}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
