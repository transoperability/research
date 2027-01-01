# Shifted Point-Inversion Counts on Three-Dimensional Twisted Torus Grids

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25779046](https://doi.org/10.5281/zenodo.25779046) · [All versions: 10.5281/zenodo.25395742](https://doi.org/10.5281/zenodo.25395742) · [Zenodo record](https://zenodo.org/records/25779046)

**Keywords:** 3D mapping torus, shifted point inversion, involution, Davis-Kahan certification, discrete Morse theory, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Two earlier papers on 3-dimensional twisted torus cubical complexes [1, 2] showed that the unshifted point-inversion involution σ(i, j) = (m − 1 − i, k − 1 − j) (det (σ_(*)) = +1) restores β₃(ℚ) = β₃(𝔽₂) = 1 and certifies 13/191 𝔽₂-3D-perfect (1, 3, 3, 1) eigenmodes across four perturbed base grids (4 × 3 through 6 × 3, w_(z)^(base) = 1000), while the single-axis half-period Dehn twist (⌊m/2⌋, 0) certifies 15/191. Here we examine the two half-period shifted point-inversion involutions σ_((⌊m/2⌋, 0)) and σ_((0, ⌊k/2⌋)), where σ_((s_(i), s_(j)))(i, j) = ((m − 1 − i + s_(i)) mod m, (k − 1 − j + s_(j)) mod k). Although σ_((s_(i), s_(j)))² = id and det ((σ_((s_(i), s_(j))))_(*)) = +1 for every (s_(i), s_(j)), inhomogeneous edge weights break the translation-conjugacy that exists when shifts are even or moduli are odd. Exhaustively classifying all 191 nonconstant eigenmodes per shift via exact rational LDL^(⊤) inertia brackets, exact Rayleigh quotient checks, the scale-invariant Davis–Kahan bound 8∥Lv − μv∥₂² < γ₀²d_(min)(v)², and exact 3D octahedron lower-star link Morse counts shows that σ_((⌊m/2⌋, 0)) yields exact count 8/191 (1, 3, 1, 3; ruling out the remaining 183 modes), whereas σ_((0, ⌊k/2⌋)) yields exact count 14/191 (3, 4, 4, 3; ruling out the remaining 177 modes, with 4/59 on 5 × 4). By contrast, non-half-period shifts can exceed 15/191: σ_((0, 1)) on (5, 4) certifies 5/59 (modes 3, 4, 5, 10, 11), and the per-grid shifts (3, 1), (0, 0), (0, 1), (5, 2) for (4, 3), (5, 3), (5, 4), (6, 3) have exact count 4 + 5 + 5 + 4 = 18/191 > 15/191 (all 191 nonconstant modes exhaustively classified; ruling out the remaining 173 modes). All 22 positive half-period witnesses, all 382 half-period all-mode classifications, all 18 non-half-period positive witnesses, all 191 non-half-period all-mode classifications, and all controls pass dual-mode verification in evidence/verify.py (WITNESS_SHA16=5572b9ad26383722, ALL_MODES_SHA16=0cbba3129c0f7848, OTHER_SHIFTS_SHA16=cc46cc8c5764a84b, OTHER_SHIFTS_ALL_MODES_SHA16=8b55c5585862ae64).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| shifted-point-inversion-involutions-3d-torus-reproduction-1.0.6.zip |  | `7ec77ae79118bf23416157dc67e2e0e3d056b8291c2a8011c3e591eb1ffb6b2e` | [Zenodo](https://zenodo.org/records/25779046/files/shifted-point-inversion-involutions-3d-torus-reproduction-1.0.6.zip?download=1) |
| Jung_2026_shifted-point-inversion-involutions-3d-torus.pdf |  | `3f77cd4dbe3208589087f7c2b4e7954619a89d6085a764b1510835c5b3c5f645` | [Zenodo](https://zenodo.org/records/25779046/files/Jung_2026_shifted-point-inversion-involutions-3d-torus.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `shifted-inversion-3d-perfection-1.0.2.tex`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25779046](https://doi.org/10.5281/zenodo.25779046) |
| 1.0.5 | 2026-12-29 | [10.5281/zenodo.25749803](https://doi.org/10.5281/zenodo.25749803) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25705103](https://doi.org/10.5281/zenodo.25705103) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25704193](https://doi.org/10.5281/zenodo.25704193) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25639970](https://doi.org/10.5281/zenodo.25639970) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25507152](https://doi.org/10.5281/zenodo.25507152) |

## Cite

```bibtex
@misc{jung25395742,
  author = {Jung, Henry Chan},
  title = {Shifted Point-Inversion Counts on Three-Dimensional Twisted Torus Grids},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25779046}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
