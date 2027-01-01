# Stiff Fiber Coupling Reverses C12 Seam Dominance in 3D Morse Perfection

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25788933](https://doi.org/10.5281/zenodo.25788933) · [All versions: 10.5281/zenodo.25507205](https://doi.org/10.5281/zenodo.25507205) · [Zenodo record](https://zenodo.org/records/25788933)

**Keywords:** 3D mapping torus, C12 fiber, stiff vertical coupling, half-twist, point inversion, Davis-Kahan certification, discrete Morse theory, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_12$ fiber, Davis--Kahan certification

## Abstract

Does increasing vertical fiber stiffness from w_(z, base) = 10⁴ to w_(z, base) = 10⁵ preserve the certified seam-family ranking observed on large C₁₂ mapping tori? Across the three grids (6, 4), (7, 3), (7, 4) (873 nonconstant modes total), prior analysis at w_(z, base) = 10⁴ cited 𝔽₂-perfect (1, 3, 3, 1) certified counts of 12/873 ([4, 4, 4]) for the untwisted torus, 9/873 ([5, 2, 2]) for the half-twist seam, and 14/873 ([6, 5, 3]) for point inversion. Changing only w_(z, base) to 10⁵ produces a reversal of the certified-witness ranking (14 > 12 > 8 certified modes): the untwisted torus retains at least 12/873 certified modes ([4, 4, 4], modes 1–4 on (6, 4) and (7, 4), and modes 1, 2, 7, 8 on (7, 3)), the half-twist family rises from 9 to 14 certified modes (14/873, [6, 4, 4], +5 modes, with the even grid (6, 4) ahead of the odd grids on these three tested cases), and point inversion falls from 14 to 8 certified modes (8/873, [2, 4, 2], −6 modes). Over ℚ, only the untwisted and half-twist 3-tori have Betti numbers (1, 3, 3, 1); the point-inversion torus has H₁ ≅ ℤ ⊕ (ℤ/2)², so (1, 3, 3, 1) certifies 𝔽₂-perfection only (its rational Betti numbers are (1, 1, 1, 1)). These counts are lower bounds from the 34 listed witnesses; unlisted perfect modes are not excluded, and the w_(z, base) = 10⁴ counts are cited from rather than re-certified inside this package. All 34 refined witnesses at w_(z, base) = 10⁵ pass exact pure-integer scaled LDL^(⊤) inertia brackets with Neumann/Weyl residual bounds, the homogeneous Davis–Kahan ordering inequality 8∥ ∥v∥₂²Lv − (v^(⊤)Lv)v ∥₂² < γ₀²d_(min)(v)²∥v∥₂⁴, and exact 3D octahedron lower-star link Morse counts (1, 3, 3, 1) for both v and −v in dual-mode replay (provenance in Section 3; evidence/verify.py, WITNESS_SHA16=936590bab91d677b).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_stiff-fiber-coupling-reverses-seam-family.pdf |  | `836b7c8d142954838f03c7b0d32575b5a83961563e005bc4a85e61da27db3961` | [Zenodo](https://zenodo.org/records/25788933/files/Jung_2026_stiff-fiber-coupling-reverses-seam-family.pdf?download=1) |
| stiff-fiber-coupling-reverses-seam-family-reproduction-1.0.7.zip |  | `63552acfaaf9b72dce4a44ccb21a45eaf7d9f93cabf954d3c9d34a495b99a018` | [Zenodo](https://zenodo.org/records/25788933/files/stiff-fiber-coupling-reverses-seam-family-reproduction-1.0.7.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-stiff-coupling-reversal-1.0.4.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25788933](https://doi.org/10.5281/zenodo.25788933) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25757068](https://doi.org/10.5281/zenodo.25757068) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25710458](https://doi.org/10.5281/zenodo.25710458) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25641375](https://doi.org/10.5281/zenodo.25641375) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25637188](https://doi.org/10.5281/zenodo.25637188) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25616670](https://doi.org/10.5281/zenodo.25616670) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25544896](https://doi.org/10.5281/zenodo.25544896) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25507206](https://doi.org/10.5281/zenodo.25507206) |

## Cite

```bibtex
@misc{jung25507205,
  author = {Jung, Henry Chan},
  title = {Stiff Fiber Coupling Reverses C12 Seam Dominance in 3D Morse Perfection},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25788933}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
