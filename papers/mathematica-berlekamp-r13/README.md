# Hadamard submatrix bounds for the Gale-Berlekamp switching game

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-23 · Preprint · 25 pages

[Version DOI: 10.5281/zenodo.25536714](https://doi.org/10.5281/zenodo.25536714) · [All versions: 10.5281/zenodo.24710056](https://doi.org/10.5281/zenodo.24710056) · [Zenodo record](https://zenodo.org/records/25536714) · [한국어](README_KO.md)

**Keywords:** Gale--Berlekamp switching game, Bennett inequality, Hadamard matrices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In David Gale and Elwyn Berlekamp’s square switching game, let G_(n) be the minimum, over initial boards, of the maximum switched sum. It satisfies G_(n) ≤ 433n^(3/2)/57^(3/2) for every positive board size n. At orders 13 through 22, explicit boards force at least 62, 73, 85,100,110,125,142,160,174, and 193 lamps, respectively, to remain lit after optimal switching. Squared-norm and congruence constraints give bounds for finite Hadamard submatrices, and tensor products cover larger orders. Integer enumeration checks the lamp counts, integer multiplier certificates check selected threshold exclusions, and Lean 4 checks the arithmetic implication from the finite table and the large-order estimates. Pellegrino and Raposo gave the coefficient 75√(17)/289, and Banica obtained the lower bounds at orders 16 and 20. The classical mean bound, sharpened by a four-column Walsh expansion of the sign sum, gives 62 ≤ R₁₃ ≤ 64 when combined with the order-13 board, where R₁₃ is the worst-case number of lamps left lit. The exact value at order 13 and a strict asymptotic bound below 1 for G_(n)/n^(3/2) remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mathematica-berlekamp-r13-reproduction-1.0.7.zip |  | `406bb7a404c1d734e5e6e56788b7238c1fb343f7c0a2d826aad44ecb63bc646a` | [Zenodo](https://zenodo.org/records/25536714/files/mathematica-berlekamp-r13-reproduction-1.0.7.zip?download=1) |
| Jung_2026_mathematica-berlekamp-r13.pdf |  | `e844aae442f3c0b403a80ed6008df744d12c1c396934043410c4fbd3537066e9` | [Zenodo](https://zenodo.org/records/25536714/files/Jung_2026_mathematica-berlekamp-r13.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BerlekampConstant.lean`: `'global_sharp_bennett_constant' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v10.lean`: `'unified_433_57_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v2.lean`: `'alpha_global_197_33_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v3.lean`: `'global_dec_311_45_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v4.lean`: `'unified_193_33_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v4_r2.lean`: `'unified_193_33_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v5.lean`: `'unified_531_65_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v6.lean`: `'unified_2215_2197_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v7.lean`: `'unified_97_21_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v7_r2.lean`: `'unified_97_21_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v8.lean`: `'unified_1023_101_bound' depends on axioms: [propext, Quot.sound]`
- `BerlekampConstant_v9.lean`: `'unified_314_46_bound' depends on axioms: [propext, Quot.sound]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-23 | [10.5281/zenodo.25536714](https://doi.org/10.5281/zenodo.25536714) |

## Cite

```bibtex
@misc{jung24710056,
  author = {Jung, Henry Chan},
  title = {Hadamard submatrix bounds for the Gale-Berlekamp switching game},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25536714}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
