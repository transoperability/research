# Vanishing cycle-row entries in the all-positive four-cycle of Stone's conjecture

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-19 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25311928](https://doi.org/10.5281/zenodo.25311928) · [All versions: 10.5281/zenodo.24807311](https://doi.org/10.5281/zenodo.24807311) · [Zenodo record](https://zenodo.org/records/25311928) · [한국어](README_KO.md)

**Keywords:** linear complementarity, principal pivot transform, Stone's conjecture, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For R. E. Stone’s conjecture, we prove that in Sen Cao’s all-positive four-cycle normal form, the four cycle-row entries of an outside column vanish if the corresponding row is negative at exactly two opposite cycle positions or at three or more cycle positions. The result holds at every matrix order n ≥ 4, with no outside index at order four. Cao’s Jacobi restriction limits the column support, and two-by-two principal minors before and after pivoting force the remaining entries to zero. The Lean 4 kernel checks the integer sign implications, and exact five-by-five tests check the local constraints for all 15 nonempty sets of negative positions. The argument isolates the column calculations in Cao’s proof for n = m + 2, where m is the least order of a negative principal minor among valid principal pivot transforms. Cao’s bound m ≤ n − 3 requires n ≥ 7 for a counterexample with m = 4. The results presented here leave the all-positive cycle and the cycle with two opposite positive edges unexcluded at orders n ≥ 7. We also derive the exact two-by-two minor sign law for arbitrary signed cycles of order m ≥ 4 with determinant −1, explaining why the cycle with two opposite positive edges (k₊ = 2, alternating edge signs) escapes every two-by-two minor sign conflict even when all four cycle positions are negative, and showing that the step-two vanishing mechanism extends to all-positive even cycles of any order m ≥ 4. Lifting the zero/negative-row restriction to all 80 nonempty signed outside rows r_(k, •) ∈ {−1, 0, +1}⁴ \ {0} and enforcing three-by-three principal-minor nonnegativity before and after pivoting forces c_(i + 1, k)r_(k, i) = 0 for every i ∈ ℤ₄ in all four det (B) = −1 four-cycles, collapsing the surviving row patterns from (62, 62, 69, 75) under two-by-two minors and Jacobi support to a cycle-invariant 44/36 split with zero survivors among all 16 full-support outside rows. Finally, adding the remaining five-by-five principal minors involving the outside index—specifically Schur-complement diagonal forcing (d_(k, k) = M_(k, k)^(α) = 0) together with the four-by-four principal minors—collapses all 44 surviving patterns to zero for every real single-index extension, while proving by minimal-order separation and explicit witnesses that neither order-four nor order-five minors can be omitted (44 → 8 under four-by-four minors alone, 44 → 28 under one-by-one and five-by-five minors alone), establishing the exact two-index Schur coupling law det (M) = −det (M^(α)[ᾱ]) and det (M^(α)) = −det (D) at n ≥ 6, and proving the complete directional coupling lock: whenever c_(•, k₁) = 0, r_(k₂, •) = 0, r_(k₁, •) ≠ 0, and c_(•, k₂) ≠ 0, nonnegativity of all principal minors involving ᾱ forces d₂₁ = 0 while leaving d₁₂ ∈ ℝ free (via exact determinant reduction det M[I ∪ {k₁, k₂}] = −d₂₁det M̃[I ∪ {k}]).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_optima-stone-m4-all-n.pdf |  | `cd6681b94713fc68d8bfb293a93388b588344a37011f800e5f2371626f2a1769` | [Zenodo](https://zenodo.org/records/25311928/files/Jung_2026_optima-stone-m4-all-n.pdf?download=1) |
| optima-stone-m4-all-n-reproduction-1.0.6.zip |  | `bb469f986cf0977fb3549f24dc5127fdf853905942b8c978c6fef1cf25b46c24` | [Zenodo](https://zenodo.org/records/25311928/files/optima-stone-m4-all-n-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `StoneM4AllN.lean`: `'StoneM4AllN.m4_k4_triple_zero' depends on axioms: [propext, Quot.sound]`
- `verify_stone_m4.py` (-ISB, -ISBO): `SUMMARY: 16/16 PASS`
- `verify_stone_m4_3x3_v3.py` (-ISB, -ISBO): `STONE_M4_3X3_V3_PASS checks=27 fails=0 signed_classes=4 patterns_per_class=80 surviving_3x3=44 ast=0/0/0/0/0`
- `verify_stone_m4_all_minors_v4.py` (-ISB, -ISBO): `STONE_M4_ALL_MINORS_V4_PASS checks=31 fails=0 signed_classes=4 surv_3x3=44 surv_all=0 ast=0/0/0/0/0/0/0`
- `verify_stone_m4_exact_v2.py` (-ISB, -ISBO): `STONE_M4_EXACT_V2_PASS checks=28 fails=0 four_cycles=4 even_higher_orders=2`
- `verify_stone_m4_v5.py` (-ISB, -ISBO): `STONE_M4_V5_PASS checks=16 fails=0 sep_4x4=8/16 sep_5x5_d0=28/52 sep_both=0/0 ast=0/0/0/0/0/0/0`
- `verify_stone_m4_v6.py` (-ISB, -ISBO): `STONE_M4_V6_PASS checks=149 fails=0 cycles=4 pairs_per_cycle=6400 d21_nz_survivors=0 ast=0/0/0/0/0/0/0/0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-19 | [10.5281/zenodo.25311928](https://doi.org/10.5281/zenodo.25311928) |

## Cite

```bibtex
@misc{jung24807311,
  author = {Jung, Henry Chan},
  title = {Vanishing cycle-row entries in the all-positive four-cycle of Stone's conjecture},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25311928}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
