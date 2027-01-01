# An Asymptotic Integrality Gap of at Least 7/5 for Discrete-Time Joint Replenishment on Tree Instances

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25626635](https://doi.org/10.5281/zenodo.25626635) · [All versions: 10.5281/zenodo.25618261](https://doi.org/10.5281/zenodo.25618261) · [Zenodo record](https://zenodo.org/records/25626635)

**Keywords:** joint replenishment problem, integrality gap, linear programming relaxation, discrete-time optimization, deadlines, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Hennebelle and Segev (arXiv:2612.39243v1) gave an e/(e − 1) approximation for the service-assignment linear programming relaxation (LP) of discrete-time joint replenishment, and proved an asymptotic integrality gap of at least 4/3 on tree instances encoding deadlines (JRPD) with joint ordering cost K₀ = D/(2M) and depth s = 4D³. Using the same tree family with modified parameters K₀ = D/(4M) and depth s = 8D⁴, we give a proof strategy, with finite exact checks of each step on small instances, for the claim that the asymptotic integrality gap of (LP) on JRPD instances is at least 7/5 = 1.40; the complete hand proof is deferred to a companion note. The lower-bound outline covers all integer schedules via a greedy wrap-count bound, a telescoping identity, and a quadratic lower bound on cyclic arc matrices, while the LP upper bound comes from an explicit fractional solution. The algebraic ratio exceeds 4/3 for every branching factor D ≥ 36, though the corresponding horizons M = D^(s) are astronomical. We also prove analytically that the parametric curve Γ(c) satisfies Γ(c) ≤ 7/5 for all c > 0 with equality uniquely at c = 1/4, distinguish clearly between hand proofs and finite machine checks, and document prior literature bounds separately.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_asymptotic-integrality-gap-7-5-discrete.pdf |  | `bcbdbea94fca36e95b9fc8c13cc224d711388e6a3a57ed5b76c10d8de80867bf` | [Zenodo](https://zenodo.org/records/25626635/files/Jung_2026_asymptotic-integrality-gap-7-5-discrete.pdf?download=1) |
| asymptotic-integrality-gap-7-5-discrete-reproduction-1.0.1.zip |  | `53da82cb3a464ada61bd7ac53d5d01dc72360afc37e0074397efe35292724bda` | [Zenodo](https://zenodo.org/records/25626635/files/asymptotic-integrality-gap-7-5-discrete-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `hennebelle_segev_2612_39243_jrp_gap.lean`: `'HennebelleSegev261239243.thm16_three_level_hierarchy_and_closure' does not depend on any axioms`
- `verify_hennebelle_segev_2612_39243_c99.c` (-O0, -O3): `CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=ddf24149721dbc5a`
- `check_independent_jrpd.py` (-ISB, -ISBO): `RESULT PASS_ALL fails=0`
- `verify_hennebelle_segev_2612_39243.py` (-ISB, -ISBO): `CHECKS=60/60 STATUS=PASS_ALL FNV1A_64=ddf24149721dbc5a`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626635](https://doi.org/10.5281/zenodo.25626635) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25618262](https://doi.org/10.5281/zenodo.25618262) |

## Cite

```bibtex
@misc{jung25618261,
  author = {Jung, Henry Chan},
  title = {An Asymptotic Integrality Gap of at Least 7/5 for Discrete-Time Joint Replenishment on Tree Instances},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25626635}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
