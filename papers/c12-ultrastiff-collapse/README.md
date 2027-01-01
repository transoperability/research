# Ultrastiff Fiber Coupling: Certified Twisted-Seam Witness Counts Fall to 4 in C12 Large-Grid 3D Morse Perfection

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25690247](https://doi.org/10.5281/zenodo.25690247) · [All versions: 10.5281/zenodo.25615154](https://doi.org/10.5281/zenodo.25615154) · [Zenodo record](https://zenodo.org/records/25690247)

**Keywords:** 3D mapping torus, C12 fiber, ultrastiff vertical coupling, half-twist, point inversion, Davis-Kahan certification, discrete Morse theory, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_12$ fiber, Davis--Kahan certification

## Abstract

Does the half-twist seam dominance (14 > 12 > 8 certified modes) observed at vertical stiffness w_(z, base) = 10⁵ on large C₁₂ mapping tori persist when vertical stiffness increases another order of magnitude to w_(z, base) = 10⁶? Across the three perturbed grids (6, 4), (7, 3), (7, 4) (873 nonconstant modes per seam family, 2,619 across the three families), raising only w_(z, base) from 10⁵ to 10⁶ leaves our certified witness counts strictly lower on both twisted families than on the untwisted torus: the untwisted torus (ℚ- and 𝔽₂-perfect) has at least 12/873 (1.37%) certified (1, 3, 3, 1)-perfect modes with profile [4, 4, 4] (modes {1, 2, 3, 4} on (6, 4) and (7, 4), and {1, 2, 5, 6} on (7, 3)), the half-twist family (ℚ- and 𝔽₂-perfect) has 4/873 (0.46%) certified modes with profile [0, 2, 2] (down 10 from the 14 certified at 10⁵), and point inversion (𝔽₂-perfect only) has 4/873 (0.46%) certified modes with profile [1, 1, 2] (down 4 from the 8 certified at 10⁵). Because no upper-bound certificate excludes unlisted modes, these certified counts are lower bounds and dominance of the exact counts is not proved. An exploratory full-spectrum float64 sweep over all 873 nonconstant modes at w_(z, base) ∈ {10⁴, 10⁵, 2 ⋅ 10⁵, 5 ⋅ 10⁵, 10⁶} (evidence/sweep_float64.py) finds no (1, 3, 3, 1)-perfect mode above index 30 and corroborates the non-monotone transition: half-twist peaks transiently at 10⁵ (14 modes), falls below point inversion already by 2 ⋅ 10⁵ (8 vs. 10), and ties it at 10⁶ (4 vs. 4). All 20 listed witnesses at w_(z, base) = 10⁶ (integer scale 10¹⁸) pass exact pure-integer scaled LDL^(⊤) inertia brackets with Neumann/Weyl residual bounds, the homogeneous Davis–Kahan inequality 8∥ ∥v∥₂²Lv − (v^(⊤)Lv)v ∥₂² < γ₀²d_(min)(v)²∥v∥₂⁴, exact 3D octahedron lower-star link Morse counts (1, 3, 3, 1) for both v and −v, and distinct-index equality checking in dual-mode replay (evidence/verify.py, WITNESS_SHA16=5d9095b6fc2fba54).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_c12-ultrastiff-collapse.pdf |  | `6ba10f959d1e8afaa339aa1800738050d5292f01403bd860a8a43832b1f72cf7` | [Zenodo](https://zenodo.org/records/25690247/files/Jung_2026_c12-ultrastiff-collapse.pdf?download=1) |
| c12-ultrastiff-collapse-reproduction-1.0.4.zip |  | `3e812271891a85bab8cc367264f316e6f51b8bc509c23cc91ba32210312e1f2f` | [Zenodo](https://zenodo.org/records/25690247/files/c12-ultrastiff-collapse-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `c12-ultrastiff-coupling-1.0.1`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `sweep_float64.py` (-IB, -IBO): `MIN_PERFECT_EIGENGAP=6.871404 (wz=10000,variant=untwisted,grid=(7,3),idx=3)`
- `verify.py` (-IB, -IBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25690247](https://doi.org/10.5281/zenodo.25690247) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25685869](https://doi.org/10.5281/zenodo.25685869) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25626543](https://doi.org/10.5281/zenodo.25626543) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615155](https://doi.org/10.5281/zenodo.25615155) |

## Cite

```bibtex
@misc{jung25615154,
  author = {Jung, Henry Chan},
  title = {Ultrastiff Fiber Coupling: Certified Twisted-Seam Witness Counts Fall to 4 in C12 Large-Grid 3D Morse Perfection},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25690247}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
