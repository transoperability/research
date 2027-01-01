# A Prime-Power Level for Zhuk's Universal CSP Algorithms

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25627965](https://doi.org/10.5281/zenodo.25627965) · [All versions: 10.5281/zenodo.25617168](https://doi.org/10.5281/zenodo.25617168) · [Zenodo record](https://zenodo.org/records/25627965)

**Keywords:** constraint satisfaction problem, universal algorithm, weak near-unanimity polymorphism, supernilpotent loop, prime-power level, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In his paper on universal algorithms for the finite-domain Constraint Satisfaction Problem (CSP), Zhuk (arXiv:2612.39321v1) proved that for a finite relational structure 𝔸 admitting a weak near-unanimity (WNU) polymorphism, the singleton algorithms Singl (AC + AIP^(k)) and Singl (AC + ⋀ℤ_(p)^(k)) solve CSP(𝔸) at level k = ⌊|𝔸|/2⌋, and the cohomological algorithm solves CSP(𝔸) at level ⌊|𝔸|/2⌋ + 1. Define the prime-power level k_(pp)(n) = max {p^(a − 1): p prime, a ≥ 1, p^(a) ≤ n}. The same bound D = max_(p)p^(a_(p) − 1) = k_(pp)(n), in heterogeneous form Singl (AC + ⋀_(p)ℤ_(p)^(d_(p))) (hence Singl (AC + AIP^(D))), was recorded publicly on December 24, 2026; priority for the bound rests with that record. This note gives the uniform-level formulation (restating the replacement of ⌊n/2⌋ by k_(pp)(n) in Zhuk’s Theorems 1.1, 1.4, and 2.12(1,2), and ⌊n/2⌋ + 1 by k_(pp)(n) + 1 in Corollary 1.3, without re-proving the full heterogeneous propagation machinery inside this note) together with self-contained proofs of the arithmetic of k_(pp)(n) and an explicit family of 2-nilpotent loops. We characterize equality (k_(pp)(n) = ⌊n/2⌋ if and only if n ≤ 3, n = 2^(a), or n = 2^(a) + 1), prove n/4 < k_(pp)(n) ≤ ⌊n/2⌋ and liminf_(n → ∞)k_(pp)(n)/⌊n/2⌋ = 1/2, and leave Zhuk’s Open Question 1 open. We also record an arithmetic divisibility obstruction for naive binomial-sum (ℤ_(N), k)-symmetric terms on (ℤ_(p^(a)), x − y + z) at specific block arities b for squarefree N divisible by p and k < p^(a − 1). Finally, we describe an elementary family of 2-nilpotent loops ℒ_(p^(a)) on ℤ_(p^(a − 1)) × ℤ_(p) whose multiplication group is the wreath product ℤ_(p)≀ℤ_(p^(a − 1)) of nilpotency class p^(a − 1), properly distinguishing this from the order-8 loop of Semanišinová–Stanovský (cl_(cn) = 2, cl_(m) = 3, cl_(sn) ≥ 4) and crediting Liebeck and Kaloujnine. Accompanying Python, C99, and Lean 4 artifacts check finite arithmetic identities and stand-in models.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_zhuk-prime-power-level.pdf](Jung_2026_zhuk-prime-power-level.pdf) | 119,424 | `17caf738e61f84e91954dba0129258940411995ff402f973c839efc233328120` | [Zenodo](https://zenodo.org/records/25627965/files/Jung_2026_zhuk-prime-power-level.pdf?download=1) |
| zhuk-prime-power-level-reproduction-1.0.1.zip | 163,233 | `0746df3a03afc8833442903014802e26ef2225cb58a3d1a142af03d0853e636a` | [Zenodo](https://zenodo.org/records/25627965/files/zhuk-prime-power-level-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `check_independent_zhuk_level.out`, `check_independent_zhuk_level.py`, `verify_zhuk_2612_39321.out`, `verify_zhuk_2612_39321.py`, `verify_zhuk_2612_39321_c99.c`, `zhuk-prime-power-level-1.0.1.tex`, `zhuk_2612_39321_csp_level_lean4.lean`, `zhuk_2612_39321_csp_level_lean4.out`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_zhuk_2612_39321_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `zhuk_2612_39321_csp_level_lean4.lean`: `'ZhukCSPLevel.thm16_bh_swap_word_2adic_exact_threshold' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `check_independent_zhuk_level.py` (-ISB, -ISBO): `RESULT ALL_PASS`
- `verify_zhuk_2612_39321.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25627965](https://doi.org/10.5281/zenodo.25627965) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25617169](https://doi.org/10.5281/zenodo.25617169) |

## Cite

```bibtex
@misc{jung25617168,
  author = {Jung, Henry Chan},
  title = {A Prime-Power Level for Zhuk's Universal CSP Algorithms},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25627965}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
