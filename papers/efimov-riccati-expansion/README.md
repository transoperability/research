# Exact Higher-Order Leading-Logarithm Polynomials, Series Inversion, and Formal Pole Radius for the Three-Boson Efimov Threshold Expansion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25607260](https://doi.org/10.5281/zenodo.25607260) · [All versions: 10.5281/zenodo.25586955](https://doi.org/10.5281/zenodo.25586955) · [Zenodo record](https://zenodo.org/records/25607260)

**Keywords:** Efimov effect, three-boson threshold, Riccati equation, tangent numbers, series reversion, Catalan numbers, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on the three-boson Efimov threshold expansion of Wang (arXiv:2612.35019v1), we record four compact exact-rational extensions within the source paper’s zero-range identical-boson model (regular matching, fixed three-body parameter, no loss to deep dimers, and no experimental claim). Starting from Wang’s Riccati differential equation G^(′) = 1 + 2G + 6vG², closed form (S37), and recurrence (S38), we tabulate the exact rational polynomials g₆(v), g₇(v), and g₈(v) alongside the previously printed g₂–g₅. While Wang already prints C₇ = −1.57193576204 and provides the ancillary script eighth_fit.py to evaluate g_(j) numerically to arbitrary order, our exact polynomials reproduce C₇ = −1.57193576204 and yield C₈ = −1.38967865 and C₉ = −1.09777630. We state short corollaries of (S37)–(S38) for the tangent-number leading coefficients, the boundary evaluations at v = 0, 1/6, 1/3, and four v-eliminated polynomial relations expressing g₄, …, g₇ in terms of g₃. We also determine the pole radius R = arctan (β)/β ≈ 0.4455060 of the formal leading-logarithm sum G(y) in the variable y (not of the full universal function Δ), and compute the explicit fourth- and fifth-order leading-logarithm energy-inversion coefficients b₄ and b₅ from Eqs. (35)–(36), exhibiting their Catalan limit as u → 0. All algebraic and interval claims are verified by exact rational Python scripts and an independent checker included in the companion archive.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| efimov-riccati-expansion-reproduction-1.0.2.zip |  | `e0b645c5d8fbf0f1e3d59df8607b50641f8ddba5ce8aea7074423fe4b8a1e618` | [Zenodo](https://zenodo.org/records/25607260/files/efimov-riccati-expansion-reproduction-1.0.2.zip?download=1) |
| Jung_2026_efimov-riccati-expansion.pdf |  | `085c0c017f413c42558cc1205e6055317472036c2182b3bd22fb2cfe7c55175d` | [Zenodo](https://zenodo.org/records/25607260/files/Jung_2026_efimov-riccati-expansion.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `EfimovRiccati.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_efimov.py`, `efimov_riccati_extensions.py`, `efimov_riccati_replay.py`, `main.tex`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `EfimovRiccati.lean`: `'EfimovRiccati.thm3b_boundaries_tangent_lc_and_brackets' does not depend on any axioms`
- `check_independent_efimov.py` (-ISB, -ISBO): `RESULT: ALL PASS (0 failed)`
- `efimov_riccati_extensions.py` (-ISB, -ISBO): `SUMMARY: ALL_PASS (16/16)`
- `efimov_riccati_replay.py` (-ISB, -ISBO): `C07_ALL_GATES: PASS (8/8 GATES VERIFIED, 100% PURE FRACTION)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25607260](https://doi.org/10.5281/zenodo.25607260) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25590839](https://doi.org/10.5281/zenodo.25590839) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25586956](https://doi.org/10.5281/zenodo.25586956) |

## Cite

```bibtex
@misc{jung25586955,
  author = {Jung, Henry Chan},
  title = {Exact Higher-Order Leading-Logarithm Polynomials, Series Inversion, and Formal Pole Radius for the Three-Boson Efimov Threshold Expansion},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25607260}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
