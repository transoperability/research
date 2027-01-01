# Twisted-Fiber Morse Lower Bounds on Larger Discrete Tori

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25875144](https://doi.org/10.5281/zenodo.25875144) · [All versions: 10.5281/zenodo.25510242](https://doi.org/10.5281/zenodo.25510242) · [Zenodo record](https://zenodo.org/records/25875144)

**Keywords:** 3D mapping torus, C12 fiber, C108 harmonic, C24 harmonic, out-of-sample generalization, certified lower bounds, cubical lower-star Morse, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_12$ fiber, $C_108$ harmonic, $C_24$ harmonic, Davis--Kahan certification

## Abstract

Does the twisted-fiber cycle-bundle mechanism L_(fiber)(ϕ) = ⨁L(C_(12r)) discovered on the (6, 4), (7, 3), (7, 4) C₁₂ mapping tori yield higher harmonics (q ≥ 2) or generalize out-of-sample to new grids (8, 3) (n = 288) and (9, 3) (n = 324; 287 + 323 = 610 nonconstant modes per seam family across the two grids) at w_(z, base) = 10⁸? First, an exploratory unarchived float64 scan across indices 20–79 on (6, 4), (7, 3), (7, 4) at w_(z, base) = 10⁸ finds no (1, 3, 3, 1)-perfect higher-harmonic (q ≥ 2) modes in that window. Second, on the previously untested grids (8, 3) (r = 2, C₂₄ under s₄) and (9, 3) (r = 9, C₁₀₈ under s₄), the theoretical first harmonics 4sin²(π/24) ≈ 0.068148 and 4sin²(π/108) ≈ 0.003384 predict every twisted-seam (s₄ and point-inversion) witness band to within 0.1% (C₂₄) and 5% (C₁₀₈). On this out-of-sample pair, half-twist certifies at least 6 of 610 modes per seam family (0.98%, [4, 2]), while untwisted and point inversion certify 4 of 610 each (0.66%, [2, 2]); these are certified lower bounds, not exact totals (no upper-bound certificate excludes the remaining 604/606/606 modes per family). All 14 witnesses (refined to integer scale 10³⁴) pass pure-integer scaled LDL^(⊤) inertia brackets (S = 2¹²⁰) with Neumann/Weyl residual criteria, exact degree-4 Davis–Kahan inequalities, and Morse counts (1, 3, 3, 1) for both v and −v under the cubical lower-star rule of Robins–Wood–Sheppard in dual-mode pathlib-only replay (evidence/verify.py, WITNESS_SHA16=f62a10fc3f00653c).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| out-sample-twisted-fiber-c12r-certification-reproduction-1.0.5.zip | 213,420 | `428207a8beb401d2c24ec7cc8b26adeaa94ecb4e33945d729140adb370b05cb3` | [Zenodo](https://zenodo.org/records/25875144/files/out-sample-twisted-fiber-c12r-certification-reproduction-1.0.5.zip?download=1) |
| [Jung_2026_out-sample-twisted-fiber-c12r-certification.pdf](Jung_2026_out-sample-twisted-fiber-c12r-certification.pdf) | 129,169 | `b9739125254247fec40d6283bb1dd9697a2766bee4a1dd1831ea2c386bd3129c` | [Zenodo](https://zenodo.org/records/25875144/files/Jung_2026_out-sample-twisted-fiber-c12r-certification.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-out-of-sample-8x3-9x3-1.0.5.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2027-01-02 | [10.5281/zenodo.25875144](https://doi.org/10.5281/zenodo.25875144) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25775497](https://doi.org/10.5281/zenodo.25775497) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25738447](https://doi.org/10.5281/zenodo.25738447) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25697938](https://doi.org/10.5281/zenodo.25697938) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25697581](https://doi.org/10.5281/zenodo.25697581) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510243](https://doi.org/10.5281/zenodo.25510243) |

## Cite

```bibtex
@misc{jung25510242,
  author = {Jung, Henry Chan},
  title = {Twisted-Fiber Morse Lower Bounds on Larger Discrete Tori},
  year = {2027},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25875144}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
