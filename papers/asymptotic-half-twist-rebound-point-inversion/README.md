# Half-Twist Rebound and Three Certified Point-Inversion Witnesses at wz,base=10000000 in C12 Large-Grid 3D Morse Perfection

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25774490](https://doi.org/10.5281/zenodo.25774490) · [All versions: 10.5281/zenodo.25509341](https://doi.org/10.5281/zenodo.25509341) · [Zenodo record](https://zenodo.org/records/25774490)

**Keywords:** 3D mapping torus, C12 fiber, strong coupling, half-twist rebound, point inversion, Davis-Kahan certification, discrete Morse theory, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_12$ fiber, Davis--Kahan certification

## Abstract

Two questions remained after the ultra-stiff collapse at w_(z, base) = 10⁶ on large C₁₂ mapping tori: where does the half-twist family first drop below the untwisted baseline of 12/873 modes after its peak at 10⁵, and what happens to the (1, 3, 3, 1)-perfect witness counts at stronger coupling w_(z, base) = 10⁷? Across the perturbed grids (6, 4), (7, 3), (7, 4) (873 nonconstant modes total), unarchived sampled numerical checks (double-precision eigensolver, data not in this package) at w_(z, base) = 109,000,109,100, …, 115,300 give U = H = 12 (H = 12 [5, 4, 3], after H = 13 [5, 4, 4] at 108,500), and at the next sampled point 115,400 give H = 11 [4, 4, 3] (first sampled drop; behavior between sampled points and below 108,500 is not certified); the first coarse-grid point showing the drop is 116,000, with P = 8 [2, 4, 2]. Extending the coupling baseline to w_(z, base) = 10⁷ overturns permanent half-twist collapse: four (6, 4) half-twist modes ({12, 13, 14, 15}) re-emerge, raising the count from 4/873 ([0, 2, 2] at 10⁶) to at least 8 certified witnesses (8/873 numerically, [4, 2, 2], 0.92%). Meanwhile, point inversion has at least 3 certified witnesses (3/873 numerically, [0, 2, 1], 0.34%, with no (6, 4) mode found numerically), and untwisted retains at least 12 certified witnesses (12/873 numerically, [4, 4, 4], 1.37%). The point-inversion count at 10⁷ is not its large-coupling value: unarchived post-release full-spectrum numerical checks (double-precision eigensolver, data not in this package) give 6 [1, 2, 3] at 1.5 × 10⁷ and 7 [2, 2, 3] at 10⁸, 10⁹, 10¹⁰, with (6, 4) modes {14, 15}. All 23 refined witnesses at w_(z, base) = 10⁷ (integer scale 10³⁰) pass pure-integer scaled LDL^(⊤) inertia brackets (S = 2¹¹⁰), the corrected homogeneous Davis–Kahan inequality 8∥ ∥v∥₂²Lv − (v^(⊤)Lv)v ∥₂² < γ₀²d_(min)(v)²∥v∥₂⁴, and 3D octahedron lower-star link Morse counts (1, 3, 3, 1) for both v and −v (evidence/verify.py, WITNESS_SHA16=a9fcd5af0816ffe6); no exhaustive upper-bound certificate rules out unlisted modes.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| asymptotic-half-twist-rebound-point-inversion-reproduction-1.0.8.zip |  | `f6fe71408ec9e948f628910cfeb1405cc70310c534ffaed0ac8415da9c8c11e4` | [Zenodo](https://zenodo.org/records/25774490/files/asymptotic-half-twist-rebound-point-inversion-reproduction-1.0.8.zip?download=1) |
| Jung_2026_asymptotic-half-twist-rebound-point-inversion.pdf |  | `99be473c34bcd8c0ca5473c9d228590df24012087553281ecc61d89e8ab56dfe` | [Zenodo](https://zenodo.org/records/25774490/files/Jung_2026_asymptotic-half-twist-rebound-point-inversion.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-half-twist-rebound-1.0.3.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-30 | [10.5281/zenodo.25774490](https://doi.org/10.5281/zenodo.25774490) |
| 1.0.7 | 2026-12-29 | [10.5281/zenodo.25736662](https://doi.org/10.5281/zenodo.25736662) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25696641](https://doi.org/10.5281/zenodo.25696641) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25688028](https://doi.org/10.5281/zenodo.25688028) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25684469](https://doi.org/10.5281/zenodo.25684469) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25624855](https://doi.org/10.5281/zenodo.25624855) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25615240](https://doi.org/10.5281/zenodo.25615240) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25546445](https://doi.org/10.5281/zenodo.25546445) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25509342](https://doi.org/10.5281/zenodo.25509342) |

## Cite

```bibtex
@misc{jung25509341,
  author = {Jung, Henry Chan},
  title = {Half-Twist Rebound and Three Certified Point-Inversion Witnesses at wz,base=10000000 in C12 Large-Grid 3D Morse Perfection},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25774490}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
