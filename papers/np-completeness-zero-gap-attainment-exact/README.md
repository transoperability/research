# NP-Completeness of Zero-Gap Attainment and the Exact Unit-Healing Law in Multi-Slot Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25407681](https://doi.org/10.5281/zenodo.25407681) · [All versions: 10.5281/zenodo.25407680](https://doi.org/10.5281/zenodo.25407680) · [Zenodo record](https://zenodo.org/records/25407681)

**Keywords:** Full-Suffix Jump-Peel, Subset-Sum, NP-Completeness, Block Quantization, Unit Healing, Dynamic Programming, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We resolve Open Question 1 of, which asked whether the exact multi-slot optimum a_(k − 1)^(*, ℱ(k)) in Full-Suffix Jump-Peel admits an O(L)-time closed-form formula under arbitrary heterogeneous site multiplicities c_(p) ≥ 1. First, we prove that deciding whether a_(k − 1)^(*, ℱ(k)) = a_(k − 1)^(max, ℱ(k)) (zero gap) is NP-complete already for L = 3 rings and k = 2, by a direct reduction from SUBSET-SUM that places a sentinel block T + 1 in D₀ and a single locking block T + 2 in D₁; thus no polynomial-time closed-form formula exists unless P = NP. Second, we identify the exact positive boundary: when every suffix block has uniform size c ≥ 2 with c ∣ m_(r) and the outer ring D₀ carries b blocks of size c (bc ≥ m_(r)) plus u unit sites, the gap obeys the exact O(1) formula gap(k − 1) = 0 if δ ≤ u and c − δ if δ > u, where δ = (m_(r) − a_(k − 1)^(max, ℱ(k))) mod c. This strictly generalizes the u = 0 quantization law of. Third, because the problem is weakly NP-complete, we give an exact backward pseudo-polynomial dynamic program that computes a_(k − 1)^(*, ℱ(k)) without permutation enumeration. A pure-integer dual-mode verifier (AST_BAD_COUNT=0, DUAL_MODE_DIFF=0, NEG_RC=1) confirms all 14 curated instances across reductions, unit healing, and mixed hierarchies.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| np-completeness-zero-gap-attainment-exact-reproduction-1.0.0.zip |  | `0de2a052821a7fe12fbd7b636f896d7702e40ff893b6a64f88cb87556f09b0df` | [Zenodo](https://zenodo.org/records/25407681/files/np-completeness-zero-gap-attainment-exact-reproduction-1.0.0.zip?download=1) |
| Jung_2026_np-completeness-zero-gap-attainment-exact.pdf |  | `cec632ac127ba6f656d4f56136f9b621c2f2d19333bad7105ce69f104c067f2e` | [Zenodo](https://zenodo.org/records/25407681/files/Jung_2026_np-completeness-zero-gap-attainment-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq28.py` (-ISB, -ISBO): `SUMMARY PASSED=14 FAILED=0 SS_YES=3 SS_NO=3 HEAL_MATCH=6 THM3_CASES=2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25407681](https://doi.org/10.5281/zenodo.25407681) |

## Cite

```bibtex
@misc{jung25407680,
  author = {Jung, Henry Chan},
  title = {NP-Completeness of Zero-Gap Attainment and the Exact Unit-Healing Law in Multi-Slot Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25407681}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
