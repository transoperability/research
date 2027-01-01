# Weighted Cartesian Products and Hypercubes in Graph Burning: Hamming-Volume Thresholds and Anisotropic Dimension Freezing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25649894](https://doi.org/10.5281/zenodo.25649894) · [All versions: 10.5281/zenodo.25649893](https://doi.org/10.5281/zenodo.25649893) · [Zenodo record](https://zenodo.org/records/25649894)

**Keywords:** weighted graph burning, Cartesian product, hypercube, dimension freezing, Hamming volume, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We investigate the weighted burning number b_(w)(G₁ ▫ G₂) of weighted Cartesian products and weighted hypercubes Q_(d)(w₁, …, w_(d)). First, using the orthogonal ℓ₁ metric decomposition d_(G₁ ▫ G₂)((u₁, u₂), (v₁, v₂)) = d_(G₁)(u₁, v₁) + d_(G₂)(u₂, v₂), we record the weighted form of the Mitsche–Prałat–Roshanbin product bound b_(w)(G₁ ▫ G₂) ≤ min {b_(w)(G₂) + rad (G₁), b_(w)(G₁) + rad (G₂)}, which implies anisotropic dimension freezing: since b_(w)(W ⋅ G₂) ≤ |V₂|, scaling all edge weights of one factor by W → ∞ leaves b_(w)(G₁ ▫ (W ⋅ G₂)) ≤ |V₂|+rad (G₁) bounded independently of W. Second, for uniform weighted hypercubes Q_(d)(W), we derive the Hamming-volume lower bound ∑_i=1^b ∑_j=0^⌊ (b-i)/W ⌋ C(d,j) ≥ 2^d, yielding the closed linear threshold b_(w)(Q_(d)(W)) ≥ min (2^(d), W + ⌈(2^(d) − W)/(d + 1)⌉) in the single-step regime b ≤ 2W and exact saturation b_(w)(Q_(d)(W)) = 2^(d) for W ≥ 2^(d). Third, on d = 3, uniform Q₃(W) climbs from 3 to 8 as W grows, whereas anisotropic Q₃(1, 1, W) remains frozen at b_(w) = 3 for every W ≥ 1. All bounds and 497 finite checks are verified with a pure-integer dual-solver script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| weighted-cartesian-products-hypercubes-graph-burning-reproduction-1.0.0.zip |  | `b85856494aa1b72c243a66318d5a56ec388b2919e500d62d796efd92d0df467d` | [Zenodo](https://zenodo.org/records/25649894/files/weighted-cartesian-products-hypercubes-graph-burning-reproduction-1.0.0.zip?download=1) |
| Jung_2026_weighted-cartesian-products-hypercubes-graph-burning.pdf |  | `64bd36a21ef5518ad971dd525b3346e7018078983946ebbed76c0911c3daa497` | [Zenodo](https://zenodo.org/records/25649894/files/Jung_2026_weighted-cartesian-products-hypercubes-graph-burning.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25649894](https://doi.org/10.5281/zenodo.25649894) |

## Cite

```bibtex
@misc{jung25649893,
  author = {Jung, Henry Chan},
  title = {Weighted Cartesian Products and Hypercubes in Graph Burning: Hamming-Volume Thresholds and Anisotropic Dimension Freezing},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25649894}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
