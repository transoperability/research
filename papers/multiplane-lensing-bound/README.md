# A two-state transfer matrix for tridiagonal matching in multiplane point-mass lensing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 12 pages

[Version DOI: 10.5281/zenodo.25232722](https://doi.org/10.5281/zenodo.25232722) · [All versions: 10.5281/zenodo.24790088](https://doi.org/10.5281/zenodo.24790088) · [Zenodo record](https://zenodo.org/records/25232722)

**Keywords:** gravitational lensing, point masses, tridiagonal matching, mixed volume, transfer matrices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A two-state transfer computes the tridiagonal matching count for multiplane point-mass lenses. We recover the recurrence of J. An, derive the exact two-plane deficit relative to Perry’s bound and distinguish the matching count from a count of physical images. Lean checks the reduction and the comparison.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multiplane-lensing-bound-reproduction-1.0.2.zip | 163,706 | `1d6f4ce1d0c34c438f4cfb0489e0c539391f192e7087555b646d4aa71caa3a2d` | [Zenodo](https://zenodo.org/records/25232722/files/multiplane-lensing-bound-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_multiplane-lensing-bound.pdf](Jung_2026_multiplane-lensing-bound.pdf) | 137,306 | `d432b6d03ddd9d5716c79b664f502c7550080ecb3213c099e8fb5431de57d947` | [Zenodo](https://zenodo.org/records/25232722/files/Jung_2026_multiplane-lensing-bound.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `MultiplaneLensingBound.lean`: `'MultiplaneLensingBound.k2_g2_witness' does not depend on any axioms`
- `verify_multiplane_lensing_20261203.py` (-ISB, -ISBO): `VERIFIED_MULTIPLANE_LENSING checks=223 fails=0 k2_22=33 k3_111=18 k3_222=213 k4_1111=54`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25232722](https://doi.org/10.5281/zenodo.25232722) |

## Cite

```bibtex
@misc{jung24790088,
  author = {Jung, Henry Chan},
  title = {A two-state transfer matrix for tridiagonal matching in multiplane point-mass lensing},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25232722}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
