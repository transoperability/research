# Triangle shape identities for planar six-body diagrams 5, 79, and 80

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25234031](https://doi.org/10.5281/zenodo.25234031) · [All versions: 10.5281/zenodo.24737570](https://doi.org/10.5281/zenodo.24737570) · [Zenodo record](https://zenodo.org/records/25234031)

**Keywords:** central configurations, singular sequences, triangle shape, Sylvester resultant, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the stored Type 2 orders of planar six-body diagrams 5, 80 and branch 0 of 79, subtraction along the bridges between two triangles identifies their leading shape ratios. We give the elimination and Sylvester row identities and separate the remaining branch from these cases.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| six-body-triangle-shapes-reproduction-1.0.2.zip | 138,312 | `20a78784e6cf28cb65748cd1893e6170047ac1ea2ef961c0afba96e67d349015` | [Zenodo](https://zenodo.org/records/25234031/files/six-body-triangle-shapes-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_six-body-triangle-shapes.pdf](Jung_2026_six-body-triangle-shapes.pdf) | 112,417 | `c8863fa25723663b753dbcd7c25658aaa5625f80fc1a11f812a661a76f64e75a` | [Zenodo](https://zenodo.org/records/25234031/files/Jung_2026_six-body-triangle-shapes.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Smale6TriangleCongruence.lean`: `'Smale6TriangleCongruence.sylvester12_row_annihilates' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_smale6_no5_no80.py` (-ISB, -ISBO): `SMALE6 NO5/NO80 VERIFIED (-O IMMUNE): full=(NO.5:1/1,NO.80:1/1) partial=(NO.79:1/2) phom_terms=30 positive_control=3 neg`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25234031](https://doi.org/10.5281/zenodo.25234031) |

## Cite

```bibtex
@misc{jung24737570,
  author = {Jung, Henry Chan},
  title = {Triangle shape identities for planar six-body diagrams 5, 79, and 80},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25234031}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
