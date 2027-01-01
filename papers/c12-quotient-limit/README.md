# Limiting Even-Parity 3D Morse-Perfect Witness Modes on Tm,k×σ C12 via the σ-Quotient Operator

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25618619](https://doi.org/10.5281/zenodo.25618619) · [All versions: 10.5281/zenodo.25614049](https://doi.org/10.5281/zenodo.25614049) · [Zenodo record](https://zenodo.org/records/25618619)

**Keywords:** discrete Morse theory, combinatorial Laplacian, degenerate perturbation, twisted torus bundle, quotient operator, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Previous finite-stiffness audits of discrete Laplacian eigenfunctions on the three twisted torus bundles T_(m, k)×_(σ)C₁₂ over (m, k) ∈ {(6, 4), (7, 3), (7, 4)} and three seam involutions/automorphisms σ ∈ {id, half-twist, point-inv} showed that Morse-perfect mode counts fluctuate non-monotonically over w_(z, base) ∈ [10⁴, 10⁸], reaching (12, 8, 7) at w_(z, base) = 10⁸. Here we study the limiting (w_(z, base) → ∞) even-parity (O(1)-eigenvalue) band via degenerate perturbation theory on the orthogonal projection PL̄P of the layer-averaged Laplacian L=(1)/(12)∑_z=0^11L_z onto ker (L_(z, σ)) and its O(w_(z, base)⁻¹) vertical tie-breaker ϕ. Using 60-digit block-cyclic refinement and a pure-integer witness verifier (zero floating-point operations, zero division operators, zero assertions), we exhibit and individually certify 13 limiting even-parity Morse-perfect witness modes with discrete Morse counts (1, 3, 3, 1) for both +v and −v: 12 for untwisted ([4, 4, 4]), 0 for half_twist ([0, 0, 0]), and 1 for point_inv ([0, 0, 1], solely mode 2 on (7, 4)). A companion floating-point enumeration of all 129 quotient modes finds no additional Morse-perfect modes; rigorous completeness certification of the remaining modes and a quantitative spectral-gap stability bound are left open. Consistent with this witness set, every surviving half_twist mode and 6 of the 7 surviving point_inv modes at w_(z, base) = 10⁸ belong to the twisted (λ ∝ w_(z, base)) band analyzed in the companion paper.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_c12-quotient-limit.pdf |  | `9a507be47d572a1fa44a84a0c28f5dc18374ded7fd29e289cd3667eb487b3aad` | [Zenodo](https://zenodo.org/records/25618619/files/Jung_2026_c12-quotient-limit.pdf?download=1) |
| c12-quotient-limit-reproduction-1.0.1.zip |  | `44e70ac461ec0e39b4fdb79f8bdb361bac3a9a930ad58d93b72b3b6bcecaf96d` | [Zenodo](https://zenodo.org/records/25618619/files/c12-quotient-limit-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-quotient-limit-1.0.1.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618619](https://doi.org/10.5281/zenodo.25618619) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25614050](https://doi.org/10.5281/zenodo.25614050) |

## Cite

```bibtex
@misc{jung25614049,
  author = {Jung, Henry Chan},
  title = {Limiting Even-Parity 3D Morse-Perfect Witness Modes on Tm,k×σ C12 via the σ-Quotient Operator},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618619}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
