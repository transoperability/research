# The time-of-use cost kink for charging electric buses at a depot with forty chargers

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-11 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25079235](https://doi.org/10.5281/zenodo.25079235) · [All versions: 10.5281/zenodo.25023097](https://doi.org/10.5281/zenodo.25023097) · [Zenodo record](https://zenodo.org/records/25079235)

**Keywords:** electric bus charging, depot charging, time-of-use tariff, charger capacity, piecewise linear cost, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Qi, Lei, Jonsson and Niyato schedule electric bus charging when travel times, energy use and electricity prices are uncertain. Beneath such schedules sits one count: a depot with M chargers and an off-peak window of W hours offers MW charger-hours at the low price, so, treating charger-hours as divisible, at most N^ = MW/τ buses needing τ hours each charge off peak. A short derivation shows that the charging bill is convex and piecewise linear in the number of buses, with slope τ c_(off) up to N^ and τ c_(peak) beyond. For 40 chargers, a 6-hour window, τ = 6/5 hours and prices 100 and 250 units per charger-hour, N^ = 200; the 201st bus adds 300 where the 200th added 120; with 250 buses one fifth of the charging falls at peak and the average cost rises from 120 to 156, by 3/10. Ten more chargers move the threshold to 250 buses, so 250 buses charge entirely off peak; a flat tariff removes the jump altogether. A standard-library Python program evaluates every depot value in exact rational arithmetic.
Version note. Refined the typography. The mathematical results are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_mathematica-020-seoul-ev-optima.pdf](Jung_2026_mathematica-020-seoul-ev-optima.pdf) | 93,595 | `md5:bcf9f212cd40b4fd2a67a46875be9d42` | [Zenodo](https://zenodo.org/records/25079235/files/Jung_2026_mathematica-020-seoul-ev-optima.pdf?download=1) |
| mathematica-020-seoul-ev-optima-1.0.1.zip | 102,456 | `md5:fcee6d0c9308faeb21e772de52315ce6` | [Zenodo](https://zenodo.org/records/25079235/files/mathematica-020-seoul-ev-optima-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-11 | [10.5281/zenodo.25079235](https://doi.org/10.5281/zenodo.25079235) |
| 1.0.0 | 2026-12-10 | [10.5281/zenodo.25023098](https://doi.org/10.5281/zenodo.25023098) |

## Cite

```bibtex
@misc{jung25023097,
  author = {Jung, Henry Chan},
  title = {The time-of-use cost kink for charging electric buses at a depot with forty chargers},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25079235}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
