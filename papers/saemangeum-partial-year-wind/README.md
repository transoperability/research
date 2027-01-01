# Exact Partial-Year Holdout Bounds and Conditional LCOE Reversal Margins for the Saemangeum Wind-Farm Re-Planning Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-14 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25166395](https://doi.org/10.5281/zenodo.25166395) · [All versions: 10.5281/zenodo.25064262](https://doi.org/10.5281/zenodo.25064262) · [Zenodo record](https://zenodo.org/records/25166395)

**Keywords:** Wind energy, Partial identification, Cost sensitivity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The January–July 2019 assessment of the 132 MW Saemangeum layout leaves five months unobserved. Using the published estimates of Zhao and Bang, we show that matching the 2018 benchmark would require a capacity factor of at least 26.76% for August–December, compared with 23.67% over the observed period. We derive the feasible annual range and show when common yield errors cancel in a matched cost comparison. These are conditional calculations, not estimates of unobserved production.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| saemangeum-partial-year-wind-reproduction-1.0.2.zip | 88,111 | `82087790532737ca75939dd2d6f66f2193632dbbe7277133999a1dea84612470` | [Zenodo](https://zenodo.org/records/25166395/files/saemangeum-partial-year-wind-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_saemangeum-partial-year-wind.pdf](Jung_2026_saemangeum-partial-year-wind.pdf) | 79,943 | `8f63aee4df6ae2fde3d8aceba0b30172f6a21b47ae21dfbaeb769a9b4c192941` | [Zenodo](https://zenodo.org/records/25166395/files/Jung_2026_saemangeum-partial-year-wind.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `SOURCES.md`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `WIND_HOLDOUT_PASS saemangeum_wind cap_ratio=165/124 held_cov=212/365 y_obs=125/528 y_miss_match=32425/121176 y_miss_5pct`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-14 | [10.5281/zenodo.25166395](https://doi.org/10.5281/zenodo.25166395) |

## Cite

```bibtex
@misc{jung25064262,
  author = {Jung, Henry Chan},
  title = {Exact Partial-Year Holdout Bounds and Conditional LCOE Reversal Margins for the Saemangeum Wind-Farm Re-Planning Boundary},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25166395}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
