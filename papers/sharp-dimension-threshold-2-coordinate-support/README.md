# Sharp Dimension Threshold for 2-Coordinate Support Separability in Self-Loop-Free Asynchronous Boolean Networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25609831](https://doi.org/10.5281/zenodo.25609831) · [All versions: 10.5281/zenodo.25609830](https://doi.org/10.5281/zenodo.25609830) · [Zenodo record](https://zenodo.org/records/25609831)

**Keywords:** asynchronous Boolean networks, self-loop-free networks, bottom strongly connected components, 2-covering projections, projection hull, Robbins' theorem, Harper vertex-isoperimetric inequality, B2AGI, Transoperability, Theory of Transoperability, ToT, $2$-covering projections

## Abstract

When can two distinct terminal components (bottom strongly connected components, BSCCs) of a self-loop-free asynchronous Boolean network on the n-dimensional hypercube Q_(n) = {0, 1}^(n) be indistinguishable by 2-coordinate projection support alone—meaning they induce identical projected state sets π_({i, j})(A) = π_({i, j})(B) on every coordinate pair {i, j}? When self-regulation is permitted, 2-covering BSCC pairs already exist at n = 4 and n = 5 via shifted twisted Gray 2n-cycles at Hamming distance 1. Under the self-loop-free constraint f_(i)(x) = f_(i)(x ⊕ e_(i)) for all x ∈ Q_(n) and all i, we establish the exact unconditional dimension threshold n = 6. Specifically: (i) by a Robbins–Separation characterization, two disjoint subsets A, B ⊂ Q_(n) (|A|,|B| ≥ 2) form the exact BSCC pair of a self-loop-free network iff Q_(n)[A] and Q_(n)[B] are 2-edge-connected and d_(H)(A, B) ≥ 2 (and d_(H)(A, B) ≥ 2 holds for all distinct BSCCs, including fixed points); (ii) for 2-covering pairs at n = 5, a spanning-tree projection-cut bound (|A| ≥ 2n) and an exact codimension-1 vertex-isoperimetric classification show that every A ⊂ Q₅ with |A| ≥ 10 and |N₁[A]| ≤ 22 has |A| = 10, |N₁[A]| = 22, and belongs to exactly two Aut (Q₅)-orbits totaling 240 double 1-balls—80 edge-balls (missing 6 coordinate pairs) and 160 distance-2 double 1-balls (6 leaves, missing 3 pairs)—ruling out all 2-covering pairs; (iii) a Projection Hull Exclusion Theorem proves exhaustively over D_(n) = {x ∈ Q_(n): (x₀, x₁) ≠ (1, 1)} that no non-2-covering pair with d_(H)(A, B) ≥ 2 and identical 2-coordinate supports exists for any 2 ≤ n ≤ 5 (7, 63, 4,095, and 16,777,215 subsets checked, 0 solutions), establishing unconditional 2-coordinate support separability for all self-loop-free networks on Q_(n) (2 ≤ n ≤ 5); and (iv) for every n ≥ 6, the twisted Gray 2n-cycle C_(2n) and its alternating 3-bit shift C_(2n) ⊕ (e₀ ⊕ e₂ ⊕ e₄) satisfy d_(H) = 2, yielding the sharp universal minimum size m_(cov)^(slf)(n, 2) = 2n. All finite enumerations, explicit networks, and boundary controls are certified by exact zero-dependency Python 3 and C++20 verifiers.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sharp-dimension-threshold-2-coordinate-support.pdf |  | `566603ac7b881566c975117968364c13f7251680924b1d43b6d635b706819816` | [Zenodo](https://zenodo.org/records/25609831/files/Jung_2026_sharp-dimension-threshold-2-coordinate-support.pdf?download=1) |
| sharp-dimension-threshold-2-coordinate-support-reproduction-1.0.0.zip |  | `5cd200bcb8525c7d3cb5efb562d5a6b4673c6a7182d557a64a4fa97e659d8e11` | [Zenodo](https://zenodo.org/records/25609831/files/sharp-dimension-threshold-2-coordinate-support-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_projection_hull_exclusion.cpp` (-O0, -O3): `ALL_PROJECTION_HULL_CHECKS_PASSED`
- `verify_slf_2covering_threshold.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25609831](https://doi.org/10.5281/zenodo.25609831) |

## Cite

```bibtex
@misc{jung25609830,
  author = {Jung, Henry Chan},
  title = {Sharp Dimension Threshold for 2-Coordinate Support Separability in Self-Loop-Free Asynchronous Boolean Networks},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25609831}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
