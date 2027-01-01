# Weighted Burning of Barbell Graphs: Exact Three-Regime Trichotomy and Asymmetric Clique Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25398203](https://doi.org/10.5281/zenodo.25398203) · [All versions: 10.5281/zenodo.25398202](https://doi.org/10.5281/zenodo.25398202) · [Zenodo record](https://zenodo.org/records/25398203)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted burning, barbell graphs, exact three-regime trichotomy

## Abstract

We determine the exact weighted burning number b_(w)(G) for weighted barbell graphs B_(k, m)(W_(C), W_(B)) consisting of two cliques K_(k) and K_(m) (2 ≤ k ≤ m) of internal edge weight W_(C) ≥ 1 joined by a single bridge {u₀, v₀} of weight W_(B) ≥ 1. Setting L₀:= min (k + m, max (W_(B) + 1, k + m − 1)), we prove an exact three-regime trichotomy: b_(w)(B_(k, m)(W_(C), W_(B))) equals L₀ in the sub-clique regime (L₀ ≤ W_(C)), W_(C) + 1 in the critical-clique regime (L₀ > W_(C) and k − 1_(W_(B) ≤ W_(C)) ≤ W_(C)), and W_(C) + 2 in the two-hub saturation regime. We also establish the universal asymmetric barbell bound b_(w)(B_(k, m)(W₁, W₂; W_(B))) ≤ min (max (W₁ + 1, W₂ + 2), max (W₂ + 1, W₁ + 2), max (W₁, W_(B) + W₂) + 1, max (W₂, W_(B) + W₁) + 1). Pure-integer dual-solver verification confirms all claims across 524 exact checks.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_weighted-burning-barbell-graphs-exact-three.pdf |  | `3801c3acffb1171998e50faf8887e66206cd9013d7cc413d22d492dbfa70458a` | [Zenodo](https://zenodo.org/records/25398203/files/Jung_2026_weighted-burning-barbell-graphs-exact-three.pdf?download=1) |
| weighted-burning-barbell-graphs-exact-three-reproduction-1.0.0.zip |  | `9372afcce8c48f3612df02186470fc291159855ba344e580f80ceefff73fde3f` | [Zenodo](https://zenodo.org/records/25398203/files/weighted-burning-barbell-graphs-exact-three-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `main.tex`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `AST_7ZERO=(0, 0, 0, 0, 0, 0, 0) CHECKS=524 FAILURES=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25398203](https://doi.org/10.5281/zenodo.25398203) |

## Cite

```bibtex
@misc{jung25398202,
  author = {Jung, Henry Chan},
  title = {Weighted Burning of Barbell Graphs: Exact Three-Regime Trichotomy and Asymmetric Clique Bounds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25398203}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
