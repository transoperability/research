# Certified Lower-Link Morse Witnesses on Large C12 Torus Grids

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.9 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25784035](https://doi.org/10.5281/zenodo.25784035) · [All versions: 10.5281/zenodo.25397669](https://doi.org/10.5281/zenodo.25397669) · [Zenodo record](https://zenodo.org/records/25784035)

**Keywords:** discrete Morse theory, graph Laplacian, mapping torus, Sylvester inertia, Davis--Kahan inequality, exact integer certification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

On C₁₂ orientable 3D mapping tori T_(m, k)×_(ϕ)C₁₂ across moderate grids (4, 3), (5, 3), (5, 4), (6, 3) (776 nonconstant modes per seam family across the four grids combined) at vertical coupling w_(z, base) = 10⁴, the companion baseline reported 11 certified untwisted ℚ-perfect witnesses (1.42%, [3, 3, 2, 3]). Here we certify witnesses on the three larger base grids (m, k) ∈ {(6, 4), (7, 3), (7, 4)} (mk ∈ {21, 24, 28}, 873 nonconstant modes per seam family across the three grids combined, N = 12mk ≤ 336). Pure-integer certification verifies top-degree homology scaling on (6, 4) × C₁₂ (rank_(ℚ)(∂₃) = rank_(𝔽₂)(∂₃) = 287, β₃ = 1) and certifies listed lower-bound witness counts of at least 4 untwisted ℚ-perfect witnesses per grid (critical counts (1, 3, 3, 1) = b_(*)(T³); listed count 12/873 = 1.37%, [4, 4, 4]), at least 9/873 half-twist s_(⌊m/2⌋) ℚ-perfect witnesses (1.03%, [5, 2, 2], with m = 6 ↦ 5 and m = 7 ↦ 2, 2), and at least 14/873 point-inversion σ witnesses (1.60%, [6, 5, 3]), which are 𝔽₂-perfect only because b_(*)(M_(σ); ℚ) = (1, 1, 1, 1) while dim H_(*)(M_(σ); 𝔽₂) = (1, 3, 3, 1). All 35 listed witnesses are certified strictly in integer arithmetic with zero floats, and the three controls fail the certification criterion (τ by the rank parity mismatch, the separable and constant vectors by d_(min) = 0). No upper-bound certificate ruling out additional unrecorded modes is included, so all counts are certified lower bounds and whether the untwisted per-grid count remains bounded for larger mk remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| c12-large-grid-saturation-bounded-o-reproduction-1.0.9.zip |  | `b98e086f62c2d6f1761396622859b287e1245a011f846891d680022941db40fa` | [Zenodo](https://zenodo.org/records/25784035/files/c12-large-grid-saturation-bounded-o-reproduction-1.0.9.zip?download=1) |
| Jung_2026_c12-large-grid-saturation-bounded-o.pdf |  | `6adacf71279b029a51b5d9d732296bef5e3b3e53f80522eb64a489f8ac7a16f8` | [Zenodo](https://zenodo.org/records/25784035/files/Jung_2026_c12-large-grid-saturation-bounded-o.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12_large_grid_witnesses.json`, `main.tex`, `verify.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `C12_LARGE_GRID_PASS total=35 untwisted=[4, 4, 4] half_twist=[5, 2, 2] point_inv=[6, 5, 3] hom_64=(287, 287) neg_ctrl=Tru`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.9 | 2026-12-30 | [10.5281/zenodo.25784035](https://doi.org/10.5281/zenodo.25784035) |
| 1.0.8 | 2026-12-29 | [10.5281/zenodo.25752565](https://doi.org/10.5281/zenodo.25752565) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25705761](https://doi.org/10.5281/zenodo.25705761) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25640109](https://doi.org/10.5281/zenodo.25640109) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25635402](https://doi.org/10.5281/zenodo.25635402) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25616638](https://doi.org/10.5281/zenodo.25616638) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25543401](https://doi.org/10.5281/zenodo.25543401) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25504569](https://doi.org/10.5281/zenodo.25504569) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397670](https://doi.org/10.5281/zenodo.25397670) |

## Cite

```bibtex
@misc{jung25397669,
  author = {Jung, Henry Chan},
  title = {Certified Lower-Link Morse Witnesses on Large C12 Torus Grids},
  year = {2026},
  version = {1.0.9},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25784035}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
