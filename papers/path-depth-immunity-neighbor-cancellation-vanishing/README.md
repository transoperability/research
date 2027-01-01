# Path-Depth Immunity and Neighbor-Cancellation Vanishing in Average-Degree-Equalized Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25852584](https://doi.org/10.5281/zenodo.25852584) · [All versions: 10.5281/zenodo.25466318](https://doi.org/10.5281/zenodo.25466318) · [Zenodo record](https://zenodo.org/records/25852584)

**Keywords:** coalition formation, average-degree equalization, altruistic hedonic games, path depth, strong core, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We analyze grand-coalition stability under connected strict-core blocking SC(G) in the average equal-treatment (EQ) altruistic hedonic game (built on friend-oriented values) when each vertex w of a connected core C carries a serial pendant path P_(ℓ_(w)) (ℓ_(w) ≥ 1). We prove an exact closed-form identity for (d_(C) + 2)(u_(w)(V) − u_(w)(H_(w))) over arbitrary connected cores C and depth profiles ℓ ∈ ℤ_(≥ 1)^(V(C)) (): because each serial path adds +1 to deg_(V)(z) regardless of ℓ_(z), the payoff gap depends on (ℓ_(z))_(z ≠ w) solely through L_(tot)^((−w)) = ∑_(z ≠ w)(ℓ_(z) − 1), with identical sensitivity Δ_(D)⁽⁰⁾(w) − d_(C) − 2 for neighbors and non-neighbors. This yields an unconditional Path-Depth Immunity Dichotomy (): H_(w) is immune across all ℓ ∈ ℤ_(≥ 1)^(V(C)) if and only if Δ_(D)⁽⁰⁾(w) ≥ d_(C) + 2 (with a uniform gap floor (d_(C) + 2)(d_(C) + 3) > 0). Crucially, comparing depth against parallel P₁ leaves (breadth) under the same payoff and H_(w) definition corrects an earlier breadth-collapse contrast: on P₃ + C₄ (rim v₀), growing a non-neighbor leaf bundle to p_(v₂) = 10 leaves H_(v₀) immune (7Δu_(v₀) = +128 at N = 23), and on K₄ at p = (1, 4, 1, 1) (N = 11), 5Δu₀ = +42 (whereas serial depth gives +6, and ℓ = (1, 8, 1, 1) flips H₀ to a strict blocker with 5Δu₀ = −2). Exact vertex-level analysis also separates vertices within the same core: on P₃ + C₄, the P₃ center a₁ has Δ_(D)⁽⁰⁾ = 6 < 8 and flips at L_(tot)^((−a₁)) = 22 (8Δu_(a₁) = −2). All claims are verified by exact rational arithmetic in Python (104/104 checks, including 69 Theorem 1 identities, 16 dichotomy and exhaustive SC(G) checks, and 19 breadth-comparison and breadth-identity checks).

Open question. (1) In weak cores (Δ_(D)⁽⁰⁾(w) < d_(C) + 2) once u_(w)(H_(w)) > u_(w)(V), when do all remaining members of H_(w) also improve? (2) Replacing serial paths P_(ℓ_(w)) by k-ary pendant trees changes deg_(V)(x_(w, 1)) from 2 to k + 1 in (in the paper); what exact condition on Δ_(D)⁽⁰⁾(w) and tree degree distribution separates universal immunity from finite-depth collapse? (3) Does the threshold Δ_(D)⁽⁰⁾(w) ≥ d_(C) + 2 persist if disconnected deviations are permitted?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_path-depth-immunity-neighbor-cancellation-vanishing.pdf](Jung_2026_path-depth-immunity-neighbor-cancellation-vanishing.pdf) | 98,763 | `1c74630399bc898be2cb0d49b9350ebf1eedd54e5b2b1d641e5f954efdf7029c` | [Zenodo](https://zenodo.org/records/25852584/files/Jung_2026_path-depth-immunity-neighbor-cancellation-vanishing.pdf?download=1) |
| path-depth-immunity-neighbor-cancellation-vanishing-reproduction-1.0.1.zip | 111,237 | `18d498914b47d104348e2ba21411d004afdff32dffbe5164fd57bd692e2ca9b0` | [Zenodo](https://zenodo.org/records/25852584/files/path-depth-immunity-neighbor-cancellation-vanishing-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `out_norm.txt`, `verify_path_depth_avg_eq.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_path_depth_avg_eq.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25852584](https://doi.org/10.5281/zenodo.25852584) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466319](https://doi.org/10.5281/zenodo.25466319) |

## Cite

```bibtex
@misc{jung25466318,
  author = {Jung, Henry Chan},
  title = {Path-Depth Immunity and Neighbor-Cancellation Vanishing in Average-Degree-Equalized Coalition Games},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25852584}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
