# Greedy clip-set selection fails at a three-bank inverter stall in CDS clearing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25243500](https://doi.org/10.5281/zenodo.25243500) · [All versions: 10.5281/zenodo.24789790](https://doi.org/10.5281/zenodo.24789790) · [Zenodo record](https://zenodo.org/records/25243500) · [한국어](README_KO.md)

**Keywords:** CDS clearing networks, inverter stalls, clip-set selection, linear programming, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Michal Čertík's greedy clip-set procedure, whose completeness he asks about in Appendix L.1 and Section 13, item 4, fails for every choice of optimum at a Round 2 inverter stall with three unsettled banks and tolerance 1/10 [1]. The only feasible clip set is {2}, yet a single nonnegative linear combination of the initial LP constraints yields 52ξ0 + 49ξ2 ≥81/500, forcing ξ0 > 0 on every optimal solution (minimum 81/26000 versus at least 81/24500 whenever ξ0 = 0, a strict gap of 243/1274000) so the procedure must clip bank 0 permanently. Parametrically in tolerance E, the dual margin remains positive on (0, 355/3469), whereas unique feasibility F(E) = {{2}} holds only on the strictly narrower window (70/851, 355/3469), blocked first from below by entry of {0} at 70/851 and from above by collapse of the dual margin and entry of ∅at 355/3469. The Lean 4 kernel checks the stall arithmetic, the attaining witness and the scaled dual bound at E = 1/10, while exact rational verifiers check
Open question. Whether greedy Select fails at an exact inverter stall with |U| ≥ 4 strictly inside (α, 3 − 2√2) remains open, as does a polynomial-time rule resolving every stall of BOX(E) in the writer-solvent window, including stalls that violate condition (H). First challenge: |U| = 4 at a stall strictly inside (α, 3 − 2√2) Start from: verification/verify_cds_select_20261203_v2.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_oikos-cds-select-incompleteness.pdf](Jung_2026_oikos-cds-select-incompleteness.pdf) | 143,671 | `md5:70ef5222e7c00c56030994a518ef5af6` | [Zenodo](https://zenodo.org/records/25243500/files/Jung_2026_oikos-cds-select-incompleteness.pdf?download=1) |
| oikos-cds-select-incompleteness-reproduction-1.0.2.zip | 187,193 | `md5:4a9463158f51aca7c64e7716f0199cb7` | [Zenodo](https://zenodo.org/records/25243500/files/oikos-cds-select-incompleteness-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25243500](https://doi.org/10.5281/zenodo.25243500) |
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24984996](https://doi.org/10.5281/zenodo.24984996) |
| 1.0.0 | 2026-12-04 | [10.5281/zenodo.24789792](https://doi.org/10.5281/zenodo.24789792) |

## Cite

```bibtex
@misc{jung24789790,
  author = {Jung, Henry Chan},
  title = {Greedy clip-set selection fails at a three-bank inverter stall in CDS clearing},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25243500}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
