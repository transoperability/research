# Path-Radius Feedback Isolation Bounds for Weighted Graphs with Star-Bush Components

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25625767](https://doi.org/10.5281/zenodo.25625767) · [All versions: 10.5281/zenodo.25625766](https://doi.org/10.5281/zenodo.25625766) · [Zenodo record](https://zenodo.org/records/25625767)

**Keywords:** graph burning, path-radius decomposition, bottleneck isolation, star-bush graphs, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Why does linear-forest feedback isolation suffer an additive Θ(m) penalty when a graph contains high-degree star bushes of size m, and how can we eliminate that degree explosion? Extending our weighted-graph burning series (Concept DOI 10.5281/zenodo.25064290), we generalize linear-forest feedback sets to path–radius feedback decompositions. Given any n-vertex weighted graph G = (V, E, w) and any bottleneck set S ⊆ V of size s = |S| such that G − S partitions into c_(p) path components (totaling n_(p) vertices with maximum weight W^(′)) and c_(r) bounded-radius components each having weighted broadcast radius at most ρ, we prove b_(w)(G) ≤ c_(r) + max {ρ, s + R_(p)}, where R_p = ⌈n_pW'⌉ + c_p - 1 for c_(p) ≥ 1 and R_(p) = 0 otherwise. Because star bushes K_(1, m) with center weight at most W^(′) have weighted radius ρ ≤ W^(′) independent of m, this pipelines the c_(r) star centers ahead of the path–bottleneck schedule, tightening the linear-forest bound on K_(1,100) attached to a weight-100 hub from 111 down to the exact value b_(w)(G) = 2.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| path-radius-feedback-isolation-bounds-weighted-reproduction-1.0.0.zip | 89,200 | `602c29b60607dfbf68fcd7f7e4629432076cf8b5d781de71066b249fff7dbcc1` | [Zenodo](https://zenodo.org/records/25625767/files/path-radius-feedback-isolation-bounds-weighted-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_path-radius-feedback-isolation-bounds-weighted.pdf](Jung_2026_path-radius-feedback-isolation-bounds-weighted.pdf) | 79,461 | `82e5b0cac3783859851220ecfddfe451b06b7bf3abde355649f8bf92de1de8e1` | [Zenodo](https://zenodo.org/records/25625767/files/Jung_2026_path-radius-feedback-isolation-bounds-weighted.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 cor2=3 sched=18 neg=2 total=28`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625767](https://doi.org/10.5281/zenodo.25625767) |

## Cite

```bibtex
@misc{jung25625766,
  author = {Jung, Henry Chan},
  title = {Path-Radius Feedback Isolation Bounds for Weighted Graphs with Star-Bush Components},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625767}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
