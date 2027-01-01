# Conjecture 6.2 of Huh–Michalek–Wang–Xiao Holds for All Matroids of Rank at Most Three

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25617198](https://doi.org/10.5281/zenodo.25617198) · [All versions: 10.5281/zenodo.25550407](https://doi.org/10.5281/zenodo.25550407) · [Zenodo record](https://zenodo.org/records/25617198)

**Keywords:** matroids, negative correlation, volume polynomials, basis generating polynomial, rank three, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Huh, Michałek, Wang, and Xiao (arXiv:2610.34562v1, Theorem 6.1) proved that for every linearly realizable matroid M on a finite set E, every basis B of M, and every r-cover I = (I₁, …, I_(m)) of B, the basis-membership probabilities satisfy (B)^r ≤ _j=1^m (I_j), and conjectured (Conjecture 6.2) that the same inequality holds for arbitrary matroids. The numerical inequality for d ≤ 3 follows from Wagner’s theorem that every matroid of rank at most three is basis-Rayleigh together with the classical bipartition, dual-cover, and r = m − 1 cases. We prove the strictly stronger coefficient-wise form, unconditionally for every matroid of rank 1 ≤ d ≤ 3 on any finite ground set, realizable or not: _j=1^m ^I_j f_M(x) - f_M(x)^m-r ∈ Z_≥ 0[x], where f_(M)(x) = ∑_(B^(′) ∈ ℬ(M))∏_(e ∈ B^(′))x_(e) is the basis generating polynomial. For the nontrivial 3-partition I = ({e₁}, {e₂}, {e₃}) of a rank-3 basis, we also characterize equality: for any x ∈ ℝ_(> 0)^(E), equality holds if and only if the simplification si (M) is isomorphic to U_(3, 3). The proof combines three symbolic steps (reduction to the 3-partition using the classical exchange theorems of Brylawski–Greene–Woodall, Brualdi, and Greene–Magnanti; an exact simplification reduction to support size K ≤ 9; and an explicit 4-point surplus argument for equality) with a computer-assisted exhaustive verification of all 490 isomorphism classes of simple rank-3 matroids on K ∈ {3, …, 9} elements (1 + 2 + 4 + 9 + 23 + 68 + 383 = 490, matching the Mayhew–Royle census), checking all 32,840 bases and every degree-6 monomial coefficient with nonzero right-hand side (41,649,801 coefficient checks summed over bases) in float-free ISO C99 with zero violations. On the non-realizable rank-4 Vámos matroid V₈, the Python verifier checks one basis (0, 1, 2, 4) against the 5 nonclassical indecomposable cover types (18,080 monomial checks, zero violations), and the ISO C99 verifier checks all 65 bases at x = 1 for r = 1, m = 4 and one 2 + 1 + 1 partition per basis; the general rank-d ≥ 4 conjecture remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| conjecture-6-2-huh-michalek-wang-reproduction-1.0.2.zip | 144,089 | `cf6f0ac14fef2a7642071577cbd5908f29267f9eab9e91ff11ab8f7dede45e18` | [Zenodo](https://zenodo.org/records/25617198/files/conjecture-6-2-huh-michalek-wang-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_conjecture-6-2-huh-michalek-wang.pdf](Jung_2026_conjecture-6-2-huh-michalek-wang.pdf) | 116,651 | `8ea7ff936d4cfb62748da3a41f8fdcbe505c8028ce83a14c2f7845750576a862` | [Zenodo](https://zenodo.org/records/25617198/files/Jung_2026_conjecture-6-2-huh-michalek-wang.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `Huh2610Rank3MatroidCorrelation.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c_out.txt`, `paper.tex`, `py_out.txt`, `verify_huh_2610_rank3_correlation.c`, `verify_huh_2610_rank3_correlation_6zero.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Huh2610Rank3MatroidCorrelation.lean`: `'Huh2610Rank3Matroid.thm4_nonrealizable_benchmarks_strict' does not depend on any axioms`
- `verify_huh_2610_rank3_correlation.c` (-O0, -O3): `ALL PASS`
- `verify_huh_2610_rank3_correlation_6zero.py` (-ISB, -ISBO): `ALL PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617198](https://doi.org/10.5281/zenodo.25617198) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25607589](https://doi.org/10.5281/zenodo.25607589) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25550408](https://doi.org/10.5281/zenodo.25550408) |

## Cite

```bibtex
@misc{jung25550407,
  author = {Jung, Henry Chan},
  title = {Conjecture 6.2 of Huh–Michalek–Wang–Xiao Holds for All Matroids of Rank at Most Three},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617198}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
