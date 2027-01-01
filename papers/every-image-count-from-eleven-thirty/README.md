# Every image count from eleven to thirty-one in a fixed two-plane lens

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-29 · Preprint · 19 pages

[Version DOI: 10.5281/zenodo.25742368](https://doi.org/10.5281/zenodo.25742368) · [All versions: 10.5281/zenodo.25737103](https://doi.org/10.5281/zenodo.25737103) · [Zenodo record](https://zenodo.org/records/25742368)

**Keywords:** two-plane gravitational lensing, image counts, real roots, monodromy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the complete set of distinct point-source image counts of one two-plane gravitational lens with two masses per plane. It consists of every integer from 11 to 31. One straight source track realizes all 21 counts. The odd counts occur on open intervals and the even counts at ordinary folds. The same spectrum persists for every lens in an open neighborhood, including noncollinear lenses. We prove a lower bound by winding on a disk in one half-plane. With a flux cut of one percent of the unlensed point-source flux, the exact maximum drops to 29.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| every-image-count-from-eleven-thirty-reproduction-1.0.1.zip |  | `524d1f5951402b42f9213b6ceccf711e007d8f9d015d9e1313b71abf37e63e18` | [Zenodo](https://zenodo.org/records/25742368/files/every-image-count-from-eleven-thirty-reproduction-1.0.1.zip?download=1) |
| Jung_2026_every-image-count-from-eleven-thirty.pdf |  | `3be0ccd02c2058dac28a1d5829789fc7d7ddc8cf9cf62ea66a9330b35c1a9bb8` | [Zenodo](https://zenodo.org/records/25742368/files/Jung_2026_every-image-count-from-eleven-thirty.pdf?download=1) |

## Machine check before release

- `verify.py` (-IB, -IBO): `PASS all four closed charts 3327`
- `controls.py` (-IB, -IBO): `PASS rejected repeat pair`
- `inside.py` (-IB, -IBO): `< 13994864 *1e-8`
- `outside.py` (-IB, -IBO): `3 pairs of boxes 1002 bound < 99692827 *1e-8`
- `snapshots.py` (-IB, -IBO): `2520735 6998582 10206991`
- `floor.py` (-IB, -IBO): `chart 3 rectangles 26 oscillation/mean <= 94588685 x 1e-8`
- `check.py` (-IB, -IBO): `two projections 2 11 PASS`
- `rays.py`: `compiled, no output`
- `tube.py` (-IB, -IBO): `PASS transported pair and partner exchange`
- `run.py` (-IB, -IBO): `PASS all seven checks`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25742368](https://doi.org/10.5281/zenodo.25742368) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25737104](https://doi.org/10.5281/zenodo.25737104) |

## Cite

```bibtex
@misc{jung25737103,
  author = {Jung, Henry Chan},
  title = {Every image count from eleven to thirty-one in a fixed two-plane lens},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25742368}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
