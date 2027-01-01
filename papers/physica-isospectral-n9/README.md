# Isospectral equilateral quantum graphs on nine vertices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-19 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25395047](https://doi.org/10.5281/zenodo.25395047) · [All versions: 10.5281/zenodo.24704570](https://doi.org/10.5281/zenodo.24704570) · [Zenodo record](https://zenodo.org/records/25395047) · [한국어](README_KO.md)

**Keywords:** quantum graphs, isospectrality, bond scattering, normalized adjacency, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For equilateral quantum graphs at a fixed common edge length, we give three nine-vertex graphs with the same exact vertex-scattering characteristic polynomial (z⁴ − 1)⁵(z⁴ + 1) and distinct degree products 1920, 3072, and 3456, showing that screening by equality of the raw determinant det (xT − A) separates isospectral graphs. We prove why this occurs for an entire infinite family of subdivided star-multigraphs G(r₁, …, r_(t)): the two-step random walk on the hubs has rank-two shifted generator with characteristic polynomial μ^(t − 1)(μ² − 1) independent of the branch partition (r₁, …, r_(t)), whereas T=2^s s_j=1^t r_j varies with the partition. Auditing all 316 archived nine-vertex spectral classes (644 graphs matching Pistol’s checked companion notebook bijectively: 305 pairs, ten triples, and one quadruple, versus 304 pairs in Pistol’s printed Table 1) shows that 111 of 316 classes—including all ten triples, the unique quadruple containing our three examples, and three of the 59 degree-two-free classes—have unequal degree products. Finally, we contrast four edge-length assumptions and show by exact arithmetic how dissolving degree-two vertices breaks equilateralness on G(2, 4) (producing a self-loop of length 4ℓ) and how lengthening a single path from 2ℓ to 3ℓ splits G(1, 5) and G(3, 3) into three distinct characteristic polynomials. An exact census of all connected nine-vertex graphs remains open here.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_physica-isospectral-n9.pdf](Jung_2026_physica-isospectral-n9.pdf) | 138,306 | `3a61e3d8bbfe7fa38d80bf6dd4d38c3d997e398be53fe9ea38dda83625630c66` | [Zenodo](https://zenodo.org/records/25395047/files/Jung_2026_physica-isospectral-n9.pdf?download=1) |
| physica-isospectral-n9-reproduction-1.0.3.zip | 161,306 | `9699af5e76c5ce033f1f6935e266a7be70b74c12400d570d84c14753ea6b7a3b` | [Zenodo](https://zenodo.org/records/25395047/files/physica-isospectral-n9-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `check_n9_groups_v2.py` (-ISB, -ISBO): `PHYSICA_CHECK_OK groups=316 pairs=305 triplets=10 quads=1 mismatch=0`
- `replay_n9_recount_20261201.py` (-ISB, -ISBO): `N9_EXACT_CONTROLS matching=3 in_archived_export=True`
- `verify_detT_and_length_assumptions.py` (-ISB, -ISBO): `ALL DET(T) AND EDGE-LENGTH BOUNDARY CHECKS PASS (0 FAIL)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-19 | [10.5281/zenodo.25395047](https://doi.org/10.5281/zenodo.25395047) |

## Cite

```bibtex
@misc{jung24704570,
  author = {Jung, Henry Chan},
  title = {Isospectral equilateral quantum graphs on nine vertices},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25395047}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
