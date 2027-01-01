# Out-of-Sample Twisted-Fiber C12r Certification on (8,3) and (9,3) Grids at wz,base=10^8

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25510243](https://doi.org/10.5281/zenodo.25510243) · [All versions: 10.5281/zenodo.25510242](https://doi.org/10.5281/zenodo.25510242) · [Zenodo record](https://zenodo.org/records/25510243)

**Keywords:** 3D mapping torus, C12 fiber, C108 harmonic, C24 harmonic, out-of-sample generalization, half-twist dominance, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_12$ fiber, $C_108$ harmonic, Davis--Kahan certification

## Abstract

Does the twisted-fiber cycle-bundle mechanism L_(fiber)(ϕ) = ⨁L(C_(12r)) discovered on the (6, 4), (7, 3), (7, 4) C₁₂ mapping tori yield any higher harmonics (q ≥ 2) or generalize out-of-sample to new grids (8, 3) (n = 288) and (9, 3) (n = 324,610 nonconstant modes total) at w_(z, base) = 10⁸? First, an exploratory scan across indices 20–79 on (6, 4), (7, 3), (7, 4) at w_(z, base) = 10⁸ finds zero higher-harmonic (q ≥ 2) modes. Second, on the previously untested grids (8, 3) (r = 2, C₂₄ under s₄) and (9, 3) (r = 9, C₁₀₈ under s₄), the theoretical first harmonics 4sin²(π/24) ≈ 0.068148 and 4sin²(π/108) ≈ 0.003384 accurately predict every twisted-seam witness band (λ/w_(z, base) ∈ [0.068195, 0.068208] and [0.003550, 0.003551], respectively). Strikingly, on this out-of-sample pair, the half-twist seam beats the untwisted torus even at w_(z, base) = 10⁸: half-twist yields 6/610 (0.98%, [4, 2]), while untwisted and point inversion tie at 4/610 (0.66%, [2, 2]). All 14 witnesses pass pure-integer scaled LDL^(⊤) inertia brackets (S = 2¹²⁰) with Neumann/Weyl residual bounds, exact Davis–Kahan inequalities, and 3D octahedron lower-star link Morse counts (1, 3, 3, 1) for both v and −v in dual-mode pathlib-only replay (evidence/verify.py, WITNESS_SHA16=20b6058d2fbe8ec2).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| out-sample-twisted-fiber-c12r-certification-reproduction-1.0.0.zip | 155,582 | `49978d1043e616e81c1dd5d06f2665e8590acc8aafa913948cbaa7ea8e649a34` | [Zenodo](https://zenodo.org/records/25510243/files/out-sample-twisted-fiber-c12r-certification-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_out-sample-twisted-fiber-c12r-certification.pdf](Jung_2026_out-sample-twisted-fiber-c12r-certification.pdf) | 128,282 | `f5f840a3f8f30086d6d7f4b17f3c3eb7f86bb1efc0a6c1927418eca66ac52e24` | [Zenodo](https://zenodo.org/records/25510243/files/Jung_2026_out-sample-twisted-fiber-c12r-certification.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-out-of-sample-8x3-9x3-1.0.0.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510243](https://doi.org/10.5281/zenodo.25510243) |

## Cite

```bibtex
@misc{jung25510242,
  author = {Jung, Henry Chan},
  title = {Out-of-Sample Twisted-Fiber C12r Certification on (8,3) and (9,3) Grids at wz,base=10^8},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25510243}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
