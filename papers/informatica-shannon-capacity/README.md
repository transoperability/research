# Improved lower bounds on the Shannon capacities of C15, C19, and C23

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-19 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25396436](https://doi.org/10.5281/zenodo.25396436) · [All versions: 10.5281/zenodo.24729696](https://doi.org/10.5281/zenodo.24729696) · [Zenodo record](https://zenodo.org/records/25396436) · [한국어](README_KO.md)

**Keywords:** Shannon capacity, odd cycles, strong graph products, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the odd cycles C₁₅, C₁₉, and C₂₃ in Table 1 of Buys, Polak, and Zuiddam, we obtain Shannon capacity lower bounds of 7.3016321229901536, 9.3572026638546072, and 11.3345658842713553, respectively. Building on their seven-letter port systems, substitution tables, and terminal codes, our beam-search recipes give independent sets in strong powers of exponents 3,952 and 15,664 for C₁₅ and C₁₉, and a replacement auxiliary set for C₂₃ at exponent 3,040 frees three vertices from both port neighborhoods. Exact integer power brackets guarantee all three printed lower bounds through the sixteenth decimal place, and a dedicated integer replay traces how the three-vertex increment in X_(N) propagates through the nonnegative-coefficient polynomial recurrence while separating the simultaneous reduction in |X_(A)| and |X_(D)|. The corresponding repository bounds of Buys, Polak, and Zuiddam were 7.301628695930103, 9.357200030000796, and 11.334557922754518. The exact capacities of all three cycles remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_informatica-shannon-capacity.pdf](Jung_2026_informatica-shannon-capacity.pdf) | 132,721 | `b54392cd3144762ca75f9c734f88608be2eb579b5f3a4e39e13348b4cfd09e17` | [Zenodo](https://zenodo.org/records/25396436/files/Jung_2026_informatica-shannon-capacity.pdf?download=1) |
| informatica-shannon-capacity-reproduction-1.0.3.zip | 390,838 | `95da762a56faf09f02092e5dd39d125f5cf73f84c9ba9e701df7629dee504c5c` | [Zenodo](https://zenodo.org/records/25396436/files/informatica-shannon-capacity-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_c23_monotonicity_and_decimals.py` (-ISB, -ISBO): `C23_MONOTONICITY_AND_DECIMALS_PASS S3a_N=[8, 13, 3, 3, 0, 3, 3] S2a_N=[0, 1, 2, 2, 2, 2, 2] S3h_N=[8, 6, 2, 2, 0, 3, 3] `
- `verify_shannon_20261201.py` (-ISB, -ISBO): `INFORMATICA_SHANNON_CAPACITY_PASS c15=7.3016321229901536@3952 c19=9.3572026638546072@15664 c23=11.334565884271355@3040 w`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-19 | [10.5281/zenodo.25396436](https://doi.org/10.5281/zenodo.25396436) |

## Cite

```bibtex
@misc{jung24729696,
  author = {Jung, Henry Chan},
  title = {Improved lower bounds on the Shannon capacities of C15, C19, and C23},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25396436}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
