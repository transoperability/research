# Staggered-Horizon Fixed-Point Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25666446](https://doi.org/10.5281/zenodo.25666446) · [All versions: 10.5281/zenodo.25625831](https://doi.org/10.5281/zenodo.25625831) · [Zenodo record](https://zenodo.org/records/25666446)

**Keywords:** weighted graph burning, staggered horizon, fixed-point absorption, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In weighted graph burning, activating c_(r) ≥ 1 star centers sequentially at rounds 1, …, c_(r) endows the j-th center r_(j) with an extra propagation budget of c_(r) − j rounds relative to the final center. Uniform-horizon bounds discard this staggered lead and enforce the worst-case star radius ρ = max_(j)ρ_(j). For any center ordering π = (r₁, …, r_(c_(r))), we define the staggered radius requirement ρ_(π) = max (0, max_(1 ≤ j ≤ c_(r))(ρ_(j) − (c_(r) − j))) and the staggered effective bottleneck distance d_(π)(h) = min_(1 ≤ j ≤ c_(r))(dist_(w)(r_(j), h) − (c_(r) − j)). Setting F_(π)(τ) = max (ρ_(π), |{h ∈ S: d_(π)(h) > τ}|+R_(p)), we prove b_(w)(G, w) ≤ c_(r) + τ_(π)^(*), where τ_(π)^(*) = min {τ ≥ ρ_(π): F_(π)(τ) ≤ τ} is the least pre-fixed point, with strict improvement τ_(π)^(*) < τ_(unif)^(*) whenever τ_(unif)^(*) − 1 ≥ ρ_(π) and F_(π)(τ_(unif)^(*) − 1) ≤ τ_(unif)^(*) − 1. A pure-integer, AST-audited Python script (assert-free, zero-diff under -O) verifies 20/20 checks: 5 exact witnesses checked for both soundness and strict gap (b_(w) = b_(π) < b_(unif) = b_(π^(rev))), 5 ordering-separation checks, 3 large-n upper-bound scaling instances, and 2 negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| staggered-horizon-fixed-point-absorption-weighted-reproduction-1.0.1.zip |  | `4acfa63f5470cdca7b2501689087f22278baf95bb7152adeb5452b9437cf2247` | [Zenodo](https://zenodo.org/records/25666446/files/staggered-horizon-fixed-point-absorption-weighted-reproduction-1.0.1.zip?download=1) |
| Jung_2026_staggered-horizon-fixed-point-absorption-weighted.pdf |  | `bb2f91cfff9e08584ff2e02c19ff2d2a36e8b8a38cb05ee99badd25e7cba9349` | [Zenodo](https://zenodo.org/records/25666446/files/Jung_2026_staggered-horizon-fixed-point-absorption-weighted.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 gap=5 ord=5 large=3 neg=2 total=20`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25666446](https://doi.org/10.5281/zenodo.25666446) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625832](https://doi.org/10.5281/zenodo.25625832) |

## Cite

```bibtex
@misc{jung25625831,
  author = {Jung, Henry Chan},
  title = {Staggered-Horizon Fixed-Point Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25666446}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
