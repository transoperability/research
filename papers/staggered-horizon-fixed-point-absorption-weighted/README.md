# Staggered-Horizon Fixed-Point Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25625832](https://doi.org/10.5281/zenodo.25625832) · [All versions: 10.5281/zenodo.25625831](https://doi.org/10.5281/zenodo.25625831) · [Zenodo record](https://zenodo.org/records/25625832)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, staggered horizon, fixed-point absorption

## Abstract

In weighted graph burning, activating c_(r) star centers sequentially at rounds 1, …, c_(r) endows the j-th center r_(j) with an extra propagation budget of c_(r) − j rounds relative to the final center. Uniform-horizon fixed-point bounds discard this staggered lead and enforce the worst-case star radius ρ = max_(j)ρ_(j). For any center ordering π = (r₁, …, r_(c_(r))), we define the staggered radius requirement ρ_(π) = max (0, max_(1 ≤ j ≤ c_(r))(ρ_(j) − (c_(r) − j))) and the staggered effective bottleneck distance d_(π)(h) = min_(1 ≤ j ≤ c_(r))(dist_(w)(r_(j), h) − (c_(r) − j)). Setting F_(π)(τ) = max (ρ_(π), |{h ∈ S: d_(π)(h) > τ}|+R_(p)), we prove b_(w)(G, w) ≤ c_(r) + τ_(π)^(*) where τ_(π)^(*) = min {τ ≥ ρ_(π): F_(π)(τ) ≤ τ}, strictly dominating the uniform-horizon bound whenever heterogeneous star radii or early-center bottleneck absorption reduce τ_(π)^(*) < τ_(unif)^(*). A pure-integer, AST-audited Python script (assert-free, zero-diff under -O) verifies 20/20 checks across five exact witnesses (all 5/5 tight: b_(w) = b_(π) < b_(unif) = b_(π^(rev))), five ordering-separation checks, three large-n scaling instances, and two negative controls.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| staggered-horizon-fixed-point-absorption-weighted-reproduction-1.0.0.zip | 108,030 | `e22714a0493e2b187527535f62a829dd1f5dc99c4d4945821e61e722fc0dfc4c` | [Zenodo](https://zenodo.org/records/25625832/files/staggered-horizon-fixed-point-absorption-weighted-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_staggered-horizon-fixed-point-absorption-weighted.pdf](Jung_2026_staggered-horizon-fixed-point-absorption-weighted.pdf) | 101,872 | `84cefccc3a9c1ea5c2392171eb38306757bf3f9a713dbd70987fc933f25d953c` | [Zenodo](https://zenodo.org/records/25625832/files/Jung_2026_staggered-horizon-fixed-point-absorption-weighted.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED: ast=(0, 0, 0, 0, 0, 0, 0) thm1=5 gap=5 ord=5 large=3 neg=2 total=20`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625832](https://doi.org/10.5281/zenodo.25625832) |

## Cite

```bibtex
@misc{jung25625831,
  author = {Jung, Henry Chan},
  title = {Staggered-Horizon Fixed-Point Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625832}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
