# Twisted-Seam Resurgence at wz,base=10^8: Certified 3D Morse-Perfect Modes on Tm,k×σ C12

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25619097](https://doi.org/10.5281/zenodo.25619097) · [All versions: 10.5281/zenodo.25614116](https://doi.org/10.5281/zenodo.25614116) · [Zenodo record](https://zenodo.org/records/25619097)

**Keywords:** discrete Morse theory, piecewise-linear Morse theory, combinatorial Laplacian, mapping torus, Davis-Kahan theorem, exact integer certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior internal exact-integer audits of discrete Laplacian eigenfunctions on the three-dimensional twisted torus bundles T_(m, k)×_(σ)C₁₂ over (m, k) ∈ {(6, 4), (7, 3), (7, 4)} (873 nonconstant modes per seam, aggregated over the three grids) reported a sharp drop in twisted-seam discrete Morse perfection between interlayer coupling w_(z, base) = 10⁵ and w_(z, base) = 10⁶: from (12, 14, 8) to (12, 4, 4) for (id, half-twist, point-inv), raising the question of whether twisted-seam perfection vanishes for all w_(z, base) > 10⁶. Here we resolve that finite-stiffness question in the negative at w_(z, base) = 10⁸ (scale 10²⁰, 60-digit block-cyclic Schur complement inverse iteration). We certify at least 27 exact discrete Morse-perfect modes satisfying lower-link multiplicity counts (1, 3, 3, 1) for both v and −v (over 𝔽₂ for the orientable point_inv mapping torus, whose rational Betti numbers are (1, 1, 1, 1)): at least 12/873 (1.37%, [4, 4, 4]) for untwisted, at least 8/873 (0.92%, [4, 2, 2]) for half_twist, and at least 7/873 (0.80%, [2, 2, 3]) for point_inv. The archive certifies these 27 witnesses as rigorous lower bounds; it does not certify that no additional perfect modes exist, and the limit w_(z, base) → ∞ remains open. All 27 witnesses pass pure-integer scaled LDL^(⊤) inertia bracketing, exact degree-6 homogeneous Davis–Kahan ordering stability, and exact 3D octahedron lower-link homology verification with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| c12-asymptotic-survival-reproduction-1.0.1.zip | 186,565 | `78954d8e54a3b5bba742f491510748878accca3c86071a82ea077fd2e3323ee0` | [Zenodo](https://zenodo.org/records/25619097/files/c12-asymptotic-survival-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_c12-asymptotic-survival.pdf](Jung_2026_c12-asymptotic-survival.pdf) | 97,253 | `e06397b4f54e0af7911ad6ff94de708242740ab8655424c2558552aabbde03b4` | [Zenodo](https://zenodo.org/records/25619097/files/Jung_2026_c12-asymptotic-survival.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-asymptotic-survival-1.0.1.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25619097](https://doi.org/10.5281/zenodo.25619097) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614117](https://doi.org/10.5281/zenodo.25614117) |

## Cite

```bibtex
@misc{jung25614116,
  author = {Jung, Henry Chan},
  title = {Twisted-Seam Resurgence at wz,base=10^8: Certified 3D Morse-Perfect Modes on Tm,k×σ C12},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25619097}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
