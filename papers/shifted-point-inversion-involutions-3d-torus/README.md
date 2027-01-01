# Shifted Point-Inversion Involutions in 3D Torus Cubical Complexes: Weight-Induced Symmetry Breaking and Exact Counts for Half-Period Shifts

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25639970](https://doi.org/10.5281/zenodo.25639970) · [All versions: 10.5281/zenodo.25395742](https://doi.org/10.5281/zenodo.25395742) · [Zenodo record](https://zenodo.org/records/25639970)

**Keywords:** 3D mapping torus, shifted point inversion, involution, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Two earlier papers on 3-dimensional twisted torus cubical complexes [1, 2] showed that the unshifted point-inversion involution σ(i, j) = (m − 1 − i, k − 1 − j) (det (σ_(*)) = +1) restores β₃(ℚ) = β₃(𝔽₂) = 1 and certifies 13/191 𝔽₂-3D-perfect (1, 3, 3, 1) eigenmodes (with β₃(ℚ) = 1; over ℚ, β(ℚ) = (1, 1, 1, 1)) across four perturbed base grids (4 × 3 through 6 × 3, w_(z)^(base) = 1000), while the single-axis half-period Dehn twist (⌊m/2⌋, 0) certifies 15/191. Here we examine the two half-period shifted point-inversion involutions σ_((⌊m/2⌋, 0)) and σ_((0, ⌊k/2⌋)), where σ_((s_(i), s_(j)))(i, j) = ((m − 1 − i + s_(i)) mod m, (k − 1 − j + s_(j)) mod k). Although σ_((s_(i), s_(j)))² = id and det ((σ_((s_(i), s_(j))))_(*)) = +1 for every (s_(i), s_(j)), inhomogeneous edge weights break the translation-conjugacy that exists when shifts are even or moduli are odd. Exhaustively classifying all 191 nonconstant eigenmodes per shift via exact rational LDL^(⊤) inertia brackets, the scale-invariant Davis–Kahan bound 8∥Lv − μv∥₂² < γ₀²d_(min)(v)², and exact 3D octahedron lower-star link Morse counts shows that σ_((⌊m/2⌋, 0)) yields exact count 8/191 (1, 3, 1, 3; ruling out the remaining 183 modes), whereas σ_((0, ⌊k/2⌋)) yields exact count 14/191 (3, 4, 4, 3; ruling out the remaining 177 modes, with 4/59 on 5 × 4). By contrast, non-half-period shifts can exceed 15/191: σ_((0, 1)) on (5, 4) certifies 5/59 (modes 3, 4, 5, 10, 11), and the per-grid shifts (3, 1), (0, 0), (0, 1), (5, 2) for (4, 3), (5, 3), (5, 4), (6, 3) certify at least 4 + 5 + 5 + 4 = 18/191 > 15/191. All 22 positive half-period witnesses, all 382 all-mode classifications, all 18 non-half-period witnesses, and all controls pass dual-mode verification in evidence/verify.py (WITNESS_SHA16=5572b9ad26383722, ALL_MODES_SHA16=0cbba3129c0f7848, OTHER_SHIFTS_SHA16=cc46cc8c5764a84b).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| shifted-point-inversion-involutions-3d-torus-reproduction-1.0.2.zip | 322,520 | `c3cdd639cad6c4790319bc6ba014ee9f625816878a62a7f52289126d7e936d0a` | [Zenodo](https://zenodo.org/records/25639970/files/shifted-point-inversion-involutions-3d-torus-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_shifted-point-inversion-involutions-3d-torus.pdf](Jung_2026_shifted-point-inversion-involutions-3d-torus.pdf) | 109,578 | `55895e053e6530c678bc78ceb3d5d393dd067ad15dc7d6a1243435f3e2d67278` | [Zenodo](https://zenodo.org/records/25639970/files/Jung_2026_shifted-point-inversion-involutions-3d-torus.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `shifted-inversion-3d-perfection-1.0.2.tex`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25639970](https://doi.org/10.5281/zenodo.25639970) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25507152](https://doi.org/10.5281/zenodo.25507152) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25395743](https://doi.org/10.5281/zenodo.25395743) |

## Cite

```bibtex
@misc{jung25395742,
  author = {Jung, Henry Chan},
  title = {Shifted Point-Inversion Involutions in 3D Torus Cubical Complexes: Weight-Induced Symmetry Breaking and Exact Counts for Half-Period Shifts},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25639970}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
