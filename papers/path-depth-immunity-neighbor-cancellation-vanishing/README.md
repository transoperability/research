# Path-Depth Immunity and Neighbor-Cancellation Vanishing in Average-Degree-Equalized Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25466319](https://doi.org/10.5281/zenodo.25466319) · [All versions: 10.5281/zenodo.25466318](https://doi.org/10.5281/zenodo.25466318) · [Zenodo record](https://zenodo.org/records/25466319)

**Keywords:** coalition formation, average-degree equalization, path depth, strong core, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In average-degree-equalized coalition games on hub-star graphs, replacing parallel P₁ leaf bundles with serial pendant paths P_(ℓ_(w)) (ℓ_(w) ≥ 1) of arbitrary depth ℓ_(w) eliminates neighbor-degree cancellation and splits cores by a sharp degree-excess threshold. Comparing two concrete multi-hub extensions reveals the gap: on the join core P₃ + C₄, growing a non-neighbor P₁ bundle to p_(v₂) = 10 collapses the rim star H_(v₀) into a strict SC(G) blocker, whereas growing serial pendant paths P_(ℓ_(w)) leaves H_(v₀) immune for all ℓ_(w), ℓ_(z) ≥ 1; on the denser core K₄, however, growing a single neighbor path to ℓ₁ = 8 (N = 15) flips H₀ from immune (5Δu₀ = +12) to a strict SC(G) blocker (5Δu₀ = −2). We prove an exact closed-form identity for (d_(C) + 2)(u_(w)(V) − u_(w)(H_(w))) over arbitrary connected cores C and path-depth profiles (ℓ_(w))_(w ∈ V(C)), and establish a Path-Depth Immunity Dichotomy: H_(w) is universally immune across all ℓ_(z) ≥ 1 (z ≠ w) if and only if Δ_(D)⁽⁰⁾(w) ≥ d_(C) + 2. All claims are verified by exact rational arithmetic in Python (83/83 checks: 69 Theorem 1 identity checks across P₄, K₄, P₃ + C₄, and C₈, 11 dichotomy checks, and 3 exhaustive connected-coalition SC(G) enumerations up to N = 15).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_path-depth-immunity-neighbor-cancellation-vanishing.pdf](Jung_2026_path-depth-immunity-neighbor-cancellation-vanishing.pdf) | 89,919 | `af87ecc700ad5e5daca06915900addf8192c2389fc5625bd98e77d853303b2d9` | [Zenodo](https://zenodo.org/records/25466319/files/Jung_2026_path-depth-immunity-neighbor-cancellation-vanishing.pdf?download=1) |
| path-depth-immunity-neighbor-cancellation-vanishing-reproduction-1.0.0.zip | 95,057 | `999b2093aca3065a1f8610d7eb44230a96de8fed6385f7867bf9a0573aebf3d5` | [Zenodo](https://zenodo.org/records/25466319/files/path-depth-immunity-neighbor-cancellation-vanishing-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `main.tex`, `out_norm.txt`, `verify_path_depth_avg_eq.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_path_depth_avg_eq.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466319](https://doi.org/10.5281/zenodo.25466319) |

## Cite

```bibtex
@misc{jung25466318,
  author = {Jung, Henry Chan},
  title = {Path-Depth Immunity and Neighbor-Cancellation Vanishing in Average-Degree-Equalized Coalition Games},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466319}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
