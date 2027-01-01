# Odd girth and exact small-board calculations for the torus shuffle

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-14 · Preprint · 19 pages

[Version DOI: 10.5281/zenodo.25180497](https://doi.org/10.5281/zenodo.25180497) · [All versions: 10.5281/zenodo.24704800](https://doi.org/10.5281/zenodo.24704800) · [Zenodo record](https://zenodo.org/records/25180497)

**Keywords:** torus shuffle, odd girth, spectral gap, total variation mixing, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On an odd n by n board with n at least three, every shortest odd return of the torus shuffle repeats one signed rotation n times. This revision counts the equality cases and checks them at sizes three and five. Integer calculations give the finite-board mixing thresholds. An alternating three-card eigenfunction separates the full-board and one-card spectral gaps at size three without determining the exact second full-board eigenvalue. The Lean file checks selected arithmetic implications.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| torus-shuffle-discrete-reproduction-1.0.2.zip | 166,567 | `ffd540727716c508f5fbf5e5b7b9644e60b999f0524e7e5c110194c13010d54d` | [Zenodo](https://zenodo.org/records/25180497/files/torus-shuffle-discrete-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_torus-shuffle-discrete.pdf](Jung_2026_torus-shuffle-discrete.pdf) | 140,956 | `d43ea8e9ac5403815d1530b468140534d9eff818d81b97e9084f6a63bffa926e` | [Zenodo](https://zenodo.org/records/25180497/files/Jung_2026_torus-shuffle-discrete.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `TorusShuffleMixing.lean`: `'torus_n3_aldous_gap_strictly_broken' does not depend on any axioms`
- `finite_checks.py`: `23 275371 249738`
- `eigenvector_checks.py`: `colour 1680`
- `verify_torus_shuffle_v1.py` (-IB, -IBO): `ALL_VERIFIED n2_tmix=6 n3_tmix_ptilde=12 n3_tmix_p=23 lam2_poly=x2-7x-24 min_eval=-1/2 odd_girth=3,5,7`
- `verify_odd_girth_equality.py` (-ISB, -ISBO): `ODD_GIRTH_EQUALITY_PASS n3_seqs=12 n3_undir=6 n5_seqs=20 n5_undir=10`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-14 | [10.5281/zenodo.25180497](https://doi.org/10.5281/zenodo.25180497) |

## Cite

```bibtex
@misc{jung24704800,
  author = {Jung, Henry Chan},
  title = {Odd girth and exact small-board calculations for the torus shuffle},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25180497}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
