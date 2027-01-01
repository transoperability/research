# Monotone Pipelined Ball-and-Path Cover Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25625635](https://doi.org/10.5281/zenodo.25625635) · [All versions: 10.5281/zenodo.25625634](https://doi.org/10.5281/zenodo.25625634) · [Zenodo record](https://zenodo.org/records/25625635)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, pipelined scheduling, hybrid ball-path cover, fixed-point operator

## Abstract

Sequential hybrid ball-and-path cover bounds for weighted graph burning charge each weighted ball B_(T_(i))(z_(s), R_(s)) a full R_(s) + 1 rounds, leaving R_(s) propagation rounds idle instead of overlapping them with other source activations. We introduce monotone pipelined ball-and-path cover absorption, scheduling all ball centers z₁, …, z_(ℓ) across all residual trees in decreasing radius order R₁ ≥ … ≥ R_(ℓ) during the earliest residual rounds, followed by the path-cover sources and unabsorbed spine vertices. This yields the pipelined operator M_(π)^(pipe)(τ) minimizing max (ρ_(π), |S(τ)|+ℓ + P, max_(1 ≤ s ≤ ℓ)(s + R_(s))) over all valid hybrid covers of {U_(i)(τ)}_(i = 1)^(m). We prove that M_(π)^(pipe)(τ) is antitone, dominates the sequential hybrid, tree-path, and fixed-path operators pointwise (M_(π)^(pipe)(τ) ≤ M_(π)^(hyb)(τ) ≤ M_(π)^(tree)(τ) ≤ H_(π)(τ)), and satisfies b_(w)(G) ≤ c_(r) + τ_(pipe)^(*). Pure-integer dual-mode verification (14/14 checks, DIFF=0) establishes exact tightness b_(w) = b_(pipe) = 4 < b_(hyb) = 6 < b_(tree) = 8 < b_(fix) = 9 and strict separation across all witnesses and a six-instance parametric sweep.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| monotone-pipelined-ball-path-cover-absorption-reproduction-1.0.0.zip | 118,849 | `5bae76d6dd505124e350e12ec34f4a47f089500e122cf19c93cedb10208a7ee4` | [Zenodo](https://zenodo.org/records/25625635/files/monotone-pipelined-ball-path-cover-absorption-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_monotone-pipelined-ball-path-cover-absorption.pdf](Jung_2026_monotone-pipelined-ball-path-cover-absorption.pdf) | 110,548 | `f376c2abf21b99aec805fb528f6db6ce26d9191cb902cf1d0a88995c20a443ec` | [Zenodo](https://zenodo.org/records/25625635/files/Jung_2026_monotone-pipelined-ball-path-cover-absorption.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `W3: bw=3, H15=5, H14=6, H13=7, H11=8`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625635](https://doi.org/10.5281/zenodo.25625635) |

## Cite

```bibtex
@misc{jung25625634,
  author = {Jung, Henry Chan},
  title = {Monotone Pipelined Ball-and-Path Cover Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625635}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
