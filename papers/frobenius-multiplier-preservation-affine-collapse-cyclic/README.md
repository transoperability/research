# Frobenius Multiplier Preservation and Affine Collapse of Cyclic Length-21 Distance-10 Binary Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25448417](https://doi.org/10.5281/zenodo.25448417) · [All versions: 10.5281/zenodo.25448416](https://doi.org/10.5281/zenodo.25448416) · [Zenodo record](https://zenodo.org/records/25448417)

**Keywords:** affine binary code, Frobenius multiplier, cyclic code, Hamming distance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the baseline study of length-21 binary codes with minimum Hamming distance d ≥ 10, imposing cyclic rotation invariance (C₂₁) limits the maximum code size to 32, attained by four optimal 1 + 21 + 7 + 3 codes. Previous follow-up work showed that adding bit reversal (D₂₁) collapses the maximum size to 22, while adding bitwise complementation (C₂₁ × ℤ₂) collapses it to 2. Here we replace C₂₁ with the multiplier-augmented cyclic groups C₂₁ ⋊ C₃ (multiplier 4, order 63), C₂₁ ⋊ C₆ (Frobenius squaring multiplier 2, order 126), and the full affine group AGL(1, 21) = C₂₁ ⋊ Aut(ℤ₂₁) (order 252), as well as AGL(1, 21) × ℤ₂ (order 504). First, we prove that despite a sixfold increase in group order, C₂₁ ⋊ C₆ reduces the total orbit count from 99,880 to 17,144 and admissible orbits from 2,816 to 16, yet preserves max |C| = 32 and all four optimal codes intact: every constituent cyclic orbit is fixed setwise by i ↦ 2i (mod 21), and the four (7, 3, 1) Fano orbits survive because {1, 2, 4} (mod 7) is the quadratic-residue subgroup. Second, we prove that passing to AGL(1, 21) eliminates every size-21 and size-7 orbit—both search-free via Fano chirality and because none of the four palindromic D₂₁ size-21 orbits is μ₂-invariant—leaving only 4 admissible orbits out of 8,868 (sizes 1, 3, 3, 1) and collapsing max |C| to 4, attained by {0²¹} ∪ O(898,779) and {1²¹} ∪ O(299,593).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| frobenius-multiplier-preservation-affine-collapse-cyclic-reproduction-1.0.0.zip |  | `78b2f65cbe554dd6d1812687788fc9a7e0cdcc027596dec76d3abefaee35ed74` | [Zenodo](https://zenodo.org/records/25448417/files/frobenius-multiplier-preservation-affine-collapse-cyclic-reproduction-1.0.0.zip?download=1) |
| Jung_2026_frobenius-multiplier-preservation-affine-collapse-cyclic.pdf |  | `5ac8ae634cf9686da45b5aec7df8cfd08bf1679774fcbb492983bcafeb338d4f` | [Zenodo](https://zenodo.org/records/25448417/files/Jung_2026_frobenius-multiplier-preservation-affine-collapse-cyclic.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `AFFINE_FROBENIUS_PASS c3_tot=33464 c3_adm=32 c3_max=32 c3_opt=4 c6_tot=17144 c6_adm=16 c6_max=32 c6_opt=4 agl_tot=8868 a`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25448417](https://doi.org/10.5281/zenodo.25448417) |

## Cite

```bibtex
@misc{jung25448416,
  author = {Jung, Henry Chan},
  title = {Frobenius Multiplier Preservation and Affine Collapse of Cyclic Length-21 Distance-10 Binary Codes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25448417}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
