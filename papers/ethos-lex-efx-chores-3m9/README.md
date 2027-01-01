# A certificate proof of EFX existence for seven chores and three agents

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25759723](https://doi.org/10.5281/zenodo.25759723) · [All versions: 10.5281/zenodo.24733004](https://doi.org/10.5281/zenodo.24733004) · [Zenodo record](https://zenodo.org/records/25759723) · [한국어](README_KO.md)

**Keywords:** fair division, indivisible chores, EFX, Farkas certificates, DRAT, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Zhang’s Theorem 1.1 states that seven indivisible chores can be allocated among three agents with nonnegative additive costs so that the allocation is envy-free up to any chore (EFX). While Zhang establishes existence for seven and eight chores via black-box SMT runs (Z3 and cvc5) on sorted-cost linear real arithmetic formulas, we recover the seven-chore theorem through a replayable, checkable certificate proof. Encoding a counterexample in each of 63 normalized order regimes and refuting the resulting formulas using exact rational Farkas conflicts between cost comparisons, our replay checks 117,340 exact rational duals (in the companion bundle deposited alongside the main archive) and 63 DRAT refutations with drat-trim, while the Lean 4 kernel checks the auxiliary finite coverage and soundness lemmas (not the full theorem). The same certificate construction covers two specified eight-chore order prefixes and one nine-chore prefix (13,453 rational duals and 3 DRAT refutations). Complete DRAT and rational certificate coverage for all eight- and nine-chore orderings remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_ethos-lex-efx-chores-3m9.pdf |  | `4dc217a8a5e5f011fb74f7878ed6c67ec604f1e740fd4d256054976ca95473a2` | [Zenodo](https://zenodo.org/records/25759723/files/Jung_2026_ethos-lex-efx-chores-3m9.pdf?download=1) |
| ethos-lex-efx-chores-3m9-reproduction-1.0.6.zip |  | `af239f6edc3471489a0b462819fde5f3c5b68b5069561bcbe4817eca79763771` | [Zenodo](https://zenodo.org/records/25759723/files/ethos-lex-efx-chores-3m9-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `EfxChoresSoundness.lean`: `'farkas_dot_contradiction' depends on axioms: [propext, Quot.sound]`
- `verify_efx_chores.py` (-ISB, -ISBO): `EFX CHORES DUALS CHECKED (-O IMMUNE, READ-ONLY; UNSAT NOT CHECKED): m7_companion=absent m8_m9_regimes=3/3 m8_m9_duals=13`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25759723](https://doi.org/10.5281/zenodo.25759723) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25749680](https://doi.org/10.5281/zenodo.25749680) |

## Cite

```bibtex
@misc{jung24733004,
  author = {Jung, Henry Chan},
  title = {A certificate proof of EFX existence for seven chores and three agents},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25759723}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
