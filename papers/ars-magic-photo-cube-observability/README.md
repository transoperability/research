# Distinguishing all twenty-four poses of the magic photo cube under rigid-motion and orthographic observation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25308899](https://doi.org/10.5281/zenodo.25308899) · [All versions: 10.5281/zenodo.25308898](https://doi.org/10.5281/zenodo.25308898) · [Zenodo record](https://zenodo.org/records/25308899)

**Keywords:** magic photo cube, pose observability, orthographic projection, face coloring, polycube assembly, pose distinguishability, rigid motion, orthographic observation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under the sampled quarter-turn rule modulo proper lattice rigid motions SE(3, ℤ), Ergun Akleman’s eight-cube magic photo cube reaches 24 distinct labeled poses from its initial 2 × 2 × 2 block S₀. When the assembly is observed physically from outside without knowing the internal cube labels, these 24 poses collapse unless the material faces carry distinguishing markings. We establish exact necessary and sufficient observation conditions across all 24 poses. Unlabeled geometry alone yields only 8 congruence classes modulo SE(3, ℤ). Partitioning the 48 material faces into the 24 faces exposed at S₀ and the 24 complementary faces exposed at the inverted compact pose S_(inv) yields only 18 distinct 6-cardinal orthographic observations, leaving 6 colliding pairs. Marking any single face while leaving the other 47 blank achieves at most 23 distinct observations. By contrast, marking just two faces suffices: out of 482=1,128 unordered face pairs, 208 same-color pairs (such as the two adjacent faces (000, −x) and (000, −y)) and 640 distinct-color pairs separate all 24 poses under 6-cardinal orthographic projection modulo SE(3, ℤ), even though 6 poses hide 4 exterior faces inside pockets. Akleman’s 12-photo gallery also separates all 24 poses, as does the unpositioned exposed material-face set E(S) alone, which satisfies min_(S ≠ S^(′))|E(S)△E(S^(′))| = 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| ars-magic-photo-cube-observability-reproduction-1.0.0.zip | 116,860 | `e78d4acab0949300e1253f74ace4690ab3e6ff810f5cf353ea8e5ce6c610a375` | [Zenodo](https://zenodo.org/records/25308899/files/ars-magic-photo-cube-observability-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_ars-magic-photo-cube-observability.pdf](Jung_2026_ars-magic-photo-cube-observability.pdf) | 109,092 | `74de38a6dbe6371b442e58763d8080498cf3a1cd5ab71955fbac5c812ec508e2` | [Zenodo](https://zenodo.org/records/25308899/files/Jung_2026_ars-magic-photo-cube-observability.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_pose_observability_20261216.py` (-ISB, -ISBO): `OBS_CUBE_PASS checks=17 fails=0 poses=24 shapes_se3z=8 half2_distinct=18 max1face=23 pairs2same=208 pairs2diff=640 galle`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25308899](https://doi.org/10.5281/zenodo.25308899) |

## Cite

```bibtex
@misc{jung25308898,
  author = {Jung, Henry Chan},
  title = {Distinguishing all twenty-four poses of the magic photo cube under rigid-motion and orthographic observation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25308899}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
