# Joint prolongation and PMU placement ranks on the WSCC 9-bus system

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-08 · Preprint · 14 pages

[Version DOI: 10.5281/zenodo.24976512](https://doi.org/10.5281/zenodo.24976512) · [All versions: 10.5281/zenodo.24704905](https://doi.org/10.5281/zenodo.24704905) · [Zenodo record](https://zenodo.org/records/24976512) · [한국어](README_KO.md)

**Keywords:** algebraic observability, differential-algebraic equations, WSCC 9-bus system, phasor measurement placement, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Kandivalasa and Netto's WSCC 9-bus Case 2B, with phasor measurement units at buses 1 and 2, has rank 147 in 147 columns at order three in two finite-field evaluations of the jointly prolonged Jacobian. The joint construction differentiates the network power balances and unmeasured terminal angle constraints along with the stator equations. Exact elimination gives full column rank for 481 of the 512 placements under joint prolongation, including 18 pairs and all 382 placements of size at least four. The stator-only evaluation gives 64 placements and reproduces Kandivalasa and Netto's Case 2B rank of 82 in 93 columns. The Lean 4 kernel checks the dimension inequalities and the counts for the Boolean placement rules. The rank classification on regular feasible trajectories with constant inputs, the equilibrium rank-drop locus, and the minimum placement for the IEEE 39-bus system remain open.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_techne-power-dae-observability.pdf](Jung_2026_techne-power-dae-observability.pdf) | 148,993 | `md5:8168775694f555011c47d5a8a9c8bf5d` | [Zenodo](https://zenodo.org/records/24976512/files/Jung_2026_techne-power-dae-observability.pdf?download=1) |
| techne-power-dae-observability-1.0.2.zip | 183,604 | `md5:fa8788f9e5a1571d6867c92166879105` | [Zenodo](https://zenodo.org/records/24976512/files/techne-power-dae-observability-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `inputs`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-08 | [10.5281/zenodo.24976512](https://doi.org/10.5281/zenodo.24976512) |
| 1.0.1 | 2026-12-08 | [10.5281/zenodo.24942501](https://doi.org/10.5281/zenodo.24942501) |
| 1.0.0 | 2026-12-01 | [10.5281/zenodo.24704906](https://doi.org/10.5281/zenodo.24704906) |

## Cite

```bibtex
@misc{jung24704905,
  author = {Jung, Henry Chan},
  title = {Joint prolongation and PMU placement ranks on the WSCC 9-bus system},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24976512}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
