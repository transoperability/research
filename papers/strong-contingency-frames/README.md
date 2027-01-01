# Strong contingency on small transitive and Euclidean frames

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-15 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25235354](https://doi.org/10.5281/zenodo.25235354) · [All versions: 10.5281/zenodo.24749560](https://doi.org/10.5281/zenodo.24749560) · [Zenodo record](https://zenodo.org/records/25235354)

**Keywords:** strong contingency, modal logic, irreflexive reduction, Kripke frames, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We compare transitive and Euclidean frames for the language of strong contingency studied by Jie Fan. Deleting loops gives four reduction identities. We prove soundness of four schemata on specified frame classes and give small pointed countermodels for strict inclusions. Completeness remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_strong-contingency-frames.pdf](Jung_2026_strong-contingency-frames.pdf) | 141,989 | `beae7287e7098f07e51bb991e21e792d0b891f73c90a9d548eeb79af93c1069e` | [Zenodo](https://zenodo.org/records/25235354/files/Jung_2026_strong-contingency-frames.pdf?download=1) |
| strong-contingency-frames-reproduction-1.0.3.zip | 166,623 | `4b11409aba47ac54cc0e47c121c538088c4456e198b70df7ab8394157d256a7a` | [Zenodo](https://zenodo.org/records/25235354/files/strong-contingency-frames-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_minimality_and_eucl_20261213.py` (-ISB, -ISBO): `MINIMALITY_EUCL_PASS checks=32 fails=0 k5_eucl_185=True k4_a5eucl_n4=True min_orders=(5,4,4,3,3)`
- `verify_strong_contingency_20261202.py` (-ISB, -ISBO): `STRONGCONT_PASS checks=36 fails=0 k4_ir_n4=355 s5_ir_n4=15 seps=5 positive_controls=4 negative_controls=4`
- `verify_n5_s5_and_bimodal_20261214.py` (-ISB, -ISBO): `N5_S5_BIMODAL_PASS checks=12 fails=0 s5_n5=52 bimodal_box_sep=True bimodal_delta_sep=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-15 | [10.5281/zenodo.25235354](https://doi.org/10.5281/zenodo.25235354) |

## Cite

```bibtex
@misc{jung24749560,
  author = {Jung, Henry Chan},
  title = {Strong contingency on small transitive and Euclidean frames},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25235354}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
