# The Exact Asymptotic Rate 7/15 of Multi-Core Doubling Lifts Under the Codimension-c Bound and Small-Block Half-Rate Obstructions in L3

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25313005](https://doi.org/10.5281/zenodo.25313005) · [All versions: 10.5281/zenodo.25313004](https://doi.org/10.5281/zenodo.25313004) · [Zenodo record](https://zenodo.org/records/25313005)

**Keywords:** binary linear codes, doubling lifts, codimension-c bound, Hall dual weight-3 packing, asymptotic rate, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the Hall Dual Weight-3 Packing tier (ℒ₃) of linear Boolean fixed-point codes, preceding work pinned down the unconstrained asymptotic maximum rate of ℒ₃ at exactly 1/2 via the Directed Brooks' Theorem, while proving that under the simultaneous codimension-c support rank bound k ≤ n − w_(max) + ⌊w_(max)/3⌋, the single-core doubling-core block D₁₃ ([29, 13, 4], rate 13/29 ≈ 0.448276) is the unique global optimum over all single-core doubling lifts. Two sharp questions remained open: whether multi-core lifts can surpass 13/29 under the codimension-c bound, and whether d_(min)(C) ≥ 3 forces dim (C) < ⌊n/2⌋ for all n ≥ 8. Here we resolve the multi-core doubling question completely and establish the first exhaustive small-block obstructions. First, for every integer r ≥ 1, partitioning the odd-length even-weight code E_(6r + 7) into r groups of size ≥ 6 coupled to r independent triplicated cores produces a strictly indecomposable family M^((r)) ∈ ℒ₃ \ ℒ₄ with parameters [15r + 14, 7r + 6, 4], 1 ∉ M^((r)), 6r + 7 forced digons, exact w_(max)(M^((r))) = 12r + 12, exact zero-slack equality in the codimension-c bound, and strictly increasing rate (7r + 6)/(15r + 14) → 7/15 ≈ 0.466667 > 13/29, sharpening the codimension-c interval from [13/29, 1/2] to [7/15, 1/2]. Second, we prove that Hall packing forces every core multiplicity s_(j) ≥ 3, and by two exact pure-integer cross-multiplication identities we prove that M^((r)) is uniquely globally optimal at every r ≥ 1 and that 7/15 is the exact universal asymptotic ceiling over all multi-core doubling lifts with arbitrary core multiplicities s_(j) ≥ 3. Third, exhaustive pure-integer enumeration over all 3, 060 and 11, 628 systematic parity-check multisets proves that no code C ∈ ℒ₃ with d_(min)(C) ≥ 3 and 1 ∉ C attains dim (C) = ⌊n/2⌋ at n = 8 or n = 9.
Open question. Open Question 5.1. Can any non-doubling code family in L_3 \setminus L_4 satisfying the codimension-c bound (1) surpass the multi-core doubling ceiling 7/15 inside the narrowed interval (7/15, 1/2]? Open Question 5.2. Does d_min(C) >= 3 and 1 \notin C force dim(C) <= floor(n/2) - 1 for every C in L_3 and every n >= 8 (extending Proposition 4.1 beyond n = 8, 9)? Start from: verification/verify_multicore_rate.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_linear-fixed-point-multicore-rate.pdf](Jung_2026_linear-fixed-point-multicore-rate.pdf) | 121,186 | `md5:2eee59217aafe8a76581ec50625f0eb4` | [Zenodo](https://zenodo.org/records/25313005/files/Jung_2026_linear-fixed-point-multicore-rate.pdf?download=1) |
| linear-fixed-point-multicore-rate-reproduction-1.0.0.zip | 131,044 | `md5:7f60079afd108d14bc369427cf01d396` | [Zenodo](https://zenodo.org/records/25313005/files/linear-fixed-point-multicore-rate-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25313005](https://doi.org/10.5281/zenodo.25313005) |

## Cite

```bibtex
@misc{jung25313004,
  author = {Jung, Henry Chan},
  title = {The Exact Asymptotic Rate 7/15 of Multi-Core Doubling Lifts Under the Codimension-c Bound and Small-Block Half-Rate Obstructions in L3},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25313005}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
