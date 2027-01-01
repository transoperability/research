# The antisymmetric instability threshold in a two-block bounded-confidence media model

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-16 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25244272](https://doi.org/10.5281/zenodo.25244272) · [All versions: 10.5281/zenodo.24704782](https://doi.org/10.5281/zenodo.24704782) · [Zenodo record](https://zenodo.org/records/25244272)

**Keywords:** bounded confidence, opinion dynamics, stochastic block model, linear stability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A two-block bounded-confidence media model has a symmetric equilibrium whose antisymmetric eigenvalue changes sign at an explicit threshold. The argument concerns the reduced dynamics.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-block-media-instability.pdf](Jung_2026_two-block-media-instability.pdf) | 151,958 | `a0173ed67b92799890924ea2e1a8859eda8352d2611fe47226b918d33a6e1a10` | [Zenodo](https://zenodo.org/records/25244272/files/Jung_2026_two-block-media-instability.pdf?download=1) |
| two-block-media-instability-reproduction-1.0.3.zip | 175,772 | `124f273995014fd18218ce619911fa192e81d454dbf6eb3f12c62c7318bee469` | [Zenodo](https://zenodo.org/records/25244272/files/two-block-media-instability-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `proof_files`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `LinguaMediaDrift.lean`: `'LinguaMediaDrift.eq14_double_angle_cleared' depends on axioms: [propext]`
- `verify_lingua.py` (-ISB, -ISBO): `LINGUA_CERT_PASS: Eq14_err=0.1602 verified, cusp |f|,|f'|<1e-14, SBM M_split exact`
- `verify_eigenmode_v3.py` (-ISB, -ISBO): `EIGENMODE_V3_VERIFIED gates=6/6 sbm_16_recovery=OK w4_modes=4 boundary_zero_media=OK heterogeneous_derivatives=OK`
- `verify_lingua_v2.py` (-ISB, -ISBO): `LINGUA_MEDIA_VERIFIED grid_nonzero=32 m0=0.640498925 disc_m1=0.160249 cusp_pts=10 sbm_cases=16`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25244272](https://doi.org/10.5281/zenodo.25244272) |

## Cite

```bibtex
@misc{jung24704782,
  author = {Jung, Henry Chan},
  title = {The antisymmetric instability threshold in a two-block bounded-confidence media model},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25244272}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
