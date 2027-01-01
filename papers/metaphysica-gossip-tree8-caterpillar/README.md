# Depth-two gossip schedules for all 23 eight-vertex trees

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-24 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25602641](https://doi.org/10.5281/zenodo.25602641) · [All versions: 10.5281/zenodo.24705601](https://doi.org/10.5281/zenodo.24705601) · [Zenodo record](https://zenodo.org/records/25602641) · [한국어](README_KO.md)

**Keywords:** epistemic gossip, call schedules, trees, caterpillars, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the sequential epistemic gossip model of Cooper, Herzig, Maffre, Maris and Régnier, each of the 20 eight-vertex caterpillars has a depth-two schedule of 19 calls, and each of the other three eight-vertex trees has one of 20 calls. Alternating spine sweeps of pass lengths (7, 6, 6) and satisfiability witnesses both achieve 19 calls across all 20 caterpillars under both Cooper et al.’s initial state (M₂) and the stricter repeated-owner initial state (R₂), completing depth one at call 13; by contrast, the three branching trees admit 0 consecutive-incident edge orderings out of 7! = 5,040 permutations and complete depth one at call 14 in their 20-call schedules. We separate the pass-structure and branching differences from the seven-vertex study and prove the matching depth-two caterpillar lower bound 3n − 5 = 19 directly under both M₂ and R₂ by combining the classical 2n − 3 depth-one bound for four-cycle-free graphs with an n − 2 propagation bound after the last depth-one fact K_(i)s_(j) (i ≠ j) is acquired (matching 3(7) − 5 = 16 in); by contrast, drat-trim refutes the three 19-slot branching-tree formulas (certificates in the companion archive, indexed by certificates/COMPANION_MANIFEST.txt) subject to symmetry and slot constraints whose completeness reduction remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_metaphysica-gossip-tree8-caterpillar.pdf](Jung_2026_metaphysica-gossip-tree8-caterpillar.pdf) | 115,894 | `2b4d6445bd9074822d52298c2110ad7bfca2376d49a8b00303045c56ff26b1a7` | [Zenodo](https://zenodo.org/records/25602641/files/Jung_2026_metaphysica-gossip-tree8-caterpillar.pdf?download=1) |
| metaphysica-gossip-tree8-caterpillar-reproduction-1.0.6.zip | 135,242 | `324c3fdcefdb0a5de518fe6a8649f664d35ff777d557b918657d5ca53f66d2eb` | [Zenodo](https://zenodo.org/records/25602641/files/metaphysica-gossip-tree8-caterpillar-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `solve_tree8_all23.py` (-ISB, -ISBO): `ENCODE_REPLAY_PASS branching_cnfs=3/3`
- `verify_tree8_all23.py` (-ISB, -ISBO): `ALL TREE8 + CATERPILLAR VERIFICATIONS PASSED (-O IMMUNE, PURE-INTEGER): iso=23/23 cats=20/20(len=19,M2+R2,d1=13) noncats`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-24 | [10.5281/zenodo.25602641](https://doi.org/10.5281/zenodo.25602641) |
| 1.0.5 | 2026-12-23 | [10.5281/zenodo.25552147](https://doi.org/10.5281/zenodo.25552147) |
| 1.0.4 | 2026-12-23 | [10.5281/zenodo.25548156](https://doi.org/10.5281/zenodo.25548156) |
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25261382](https://doi.org/10.5281/zenodo.25261382) |

## Cite

```bibtex
@misc{jung24705601,
  author = {Jung, Henry Chan},
  title = {Depth-two gossip schedules for all 23 eight-vertex trees},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602641}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
