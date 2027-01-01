# Full-Rank Rigidity and Cut-Cone Characterization of Flat Coordinate Projection Volumes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25466975](https://doi.org/10.5281/zenodo.25466975) · [All versions: 10.5281/zenodo.25466974](https://doi.org/10.5281/zenodo.25466974) · [Zenodo record](https://zenodo.org/records/25466975)

**Keywords:** coordinate projection volumes, convex bodies, Lorentzian matrices, cut cone, Minkowski existence theorem, flat realizations, Farkas certificate, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When can n(n − 1)/2 strictly positive codimension-two coordinate projection volumes in ℝ^(n) be realized by a flat (lower-dimensional, zero-n-volume) compact convex set, and when do those volumes force every realizing set to be full-dimensional? Let ℛ_(n)⁺⁺ denote the set of strictly off-diagonally positive n × n hollow symmetric matrices recording the (n − 2)-dimensional volumes of all codimension-two coordinate projections of a compact convex set K ⊂ ℝ^(n), and let ℛ_(n)^(flat, ++) ⊂ ℛ_(n)⁺⁺ be the locus realized by sets with dim K ≤ n − 1. We prove four theorems that determine ℛ_(n)^(flat, ++) across all dimensions n ≥ 3. First, we establish an exact cut-cone characterization: P ∈ ℛ_(n)^(flat, ++) if and only if D⁻¹PD⁻¹ ∈ CUT_(n)^(full) for some positive diagonal matrix D, where CUT_(n)^(full) = {M ∈ CUT_(n): det M ≠ 0} = {M ∈ CUT_(n): M|_(1_(n)^(⟂)) ≺ 0} is the cone of nonsingular cut metrics; moreover, every (n − 2)-dimensional realization in ℛ_(n)⁺⁺ is also realized by an (n − 1)-dimensional centrally symmetric polytope. Second, we prove sharp full-rank rigidity: every P ∈ ℛ_(n)^(flat, ++) has full rank rank P = n and signature (1, 0, n − 1), so every singular strictly positive matrix P ∈ ℛ_(n)⁺⁺ (det P = 0, sharpening the previous rank P ≤ n − 2 threshold to rank P ≤ n − 1) forces dim K = n with no symmetry or polyhedral assumption. Third, in dimension n = 4 (where ℛ₄⁺⁺ = ℒ₄⁺⁺), we prove the complete dichotomy ℛ₄^(flat, ++) = int (ℒ₄⁺⁺) and ℛ₄⁺⁺ ℛ₄^(flat, ++) = ∂ℒ₄⁺⁺: every strictly interior matrix is explicitly realized by a 3-dimensional parallelepiped in ℝ⁴, whereas every rank-three boundary matrix (√(A) = √(B) + √(C)) requires a full-dimensional 4-dimensional convex body. Fourth, we prove an open-set phase transition at n = 5: for every n ≥ 5, R_n^flat,++ has a nonempty open complement inside int (ℒ_(n)⁺⁺), certified explicitly by the full-rank integer Toeplitz family (P_(*)^((n)))_(ij) = 2(i − j)² + 1 (i ≠ j), a five-term integer Farkas certificate ruling out all positive metric scalings, and an explicit open ℓ_(∞)-ball of radius min (3/29, 1/(n − 1)). A standalone pure-rational Python script verifies all algebraic identities, parallelepiped realizations, determinant formulas, and Farkas bounds; no full-proof Lean formalization is claimed.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| full-rank-rigidity-cut-cone-characterization-reproduction-1.0.0.zip |  | `9d30db5235cc145139c555101f7fd68079ea2ff13fd5a670285d95e42429aac0` | [Zenodo](https://zenodo.org/records/25466975/files/full-rank-rigidity-cut-cone-characterization-reproduction-1.0.0.zip?download=1) |
| Jung_2026_full-rank-rigidity-cut-cone-characterization.pdf |  | `97d260d87b51e15d5cfc852385f13b18825b131c1cd9c4716ef43adb0d18e217` | [Zenodo](https://zenodo.org/records/25466975/files/Jung_2026_full-rank-rigidity-cut-cone-characterization.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_flat_projection_rigidity.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466975](https://doi.org/10.5281/zenodo.25466975) |

## Cite

```bibtex
@misc{jung25466974,
  author = {Jung, Henry Chan},
  title = {Full-Rank Rigidity and Cut-Cone Characterization of Flat Coordinate Projection Volumes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466975}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
