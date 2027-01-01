# Exact Obstructions for Higher-Order Stirling Cycle and Subset Triangles: Hankel, Total-Positivity, Log-Concavity, Non-Real Zero, and Hurwitz Thresholds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-24 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25580443](https://doi.org/10.5281/zenodo.25580443) · [All versions: 10.5281/zenodo.25556547](https://doi.org/10.5281/zenodo.25556547) · [Zenodo record](https://zenodo.org/records/25580443)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact obstructions, higher-order stirling cycle, subset triangles

## Abstract

For each integer r ≥ 1, the r-th order Stirling cycle triangle C^((r)) and subset triangle S^((r)) studied by Deb and Sokal (arXiv:2507.18959v1) generate row polynomials c_(r, n)(x) and s_(r, n)(x) generalizing the classical Stirling numbers. We prove six unconditional, exact-rational theorems resolving negative total-positivity, Hankel, log-concavity, non-real-zero, and left-half-plane (Hurwitz) obstructions across all orders r: (1) an exact closed form for [x⁵]det (s_(r, n + k)(x))_(1 ≤ n ≤ 3, 0 ≤ k ≤ 2) that is strictly negative for every r ≥ 3 (settling the negative half of Conjecture 1.4(d)), together with an exact factorial-domination proof that the corresponding cycle minor satisfies [x⁵]H₃^(C, (r))(x) > 0 for every r ≥ 1; (2) universal non-total-positivity of the row-reversed triangles Č^((r)) and Š^((r)) for all r ≥ 3, unifying all r ≥ 4 via 3(2r)!(2r + 1)! < (r + 1)!(3r)! and certifying r = 3 by a 4 × 4 minor (−470,292,480) and a 7 × 7 minor (−2.525… × 10⁴⁶, given verbatim); (3) exact sharpness of the r ≤ 5 row log-concavity boundary (established by Chen and Wang, arXiv:2610.09362v1), proving row failure for every r ≥ 6 in C^((r)) and S^((r)); (4) an independent closed-form power-sum proof of non-real-rootedness of s_(3, n)(x) for all n ≥ 4 (with boundary counterexample s_(3, 3)(x) = x(280x² + 35x + 1), Δ = 105 > 0), together with the exact derivative phase transitions n_(crit)(3) = 800 and n_(crit)(4) = 3662; (5) sharp Hermite–Sylvester lower bounds guaranteeing at least 4 distinct non-real zeros of s_(3, n)(x) for all n ≥ 7, at least 4 of c_(3, n)(x) for all n ≥ 5, and at least 6 of c_(3, n)(x) for all n ≥ 8; and (6) proof that the left-half-plane (Hurwitz) property fails for every order r ≥ 4 in both families, showing that the r = 3 restriction in Deb and Sokal’s Conjectures 7.5 and 7.7 is necessary, while r = 3 is certified through n = 45. All identities and sign certificates are verified in pure-integer Python 3 and cross-checked on subranges in ISO C99; the core algebraic certificates (shifted-polynomial positivity and factorial inequalities) are additionally formalized in Lean 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| deb-sokal-higher-stirling-obstructions-reproduction-1.0.1.zip |  | `a74f10f0138995a3f6985ff8c5ca236185fbe6ba6097a99b59d54b877f692752` | [Zenodo](https://zenodo.org/records/25580443/files/deb-sokal-higher-stirling-obstructions-reproduction-1.0.1.zip?download=1) |
| Jung_2026_deb-sokal-higher-stirling-obstructions.pdf |  | `9065a4de7741280b1e4061e264347553fa5215d078962762f428f8958f4f8348` | [Zenodo](https://zenodo.org/records/25580443/files/Jung_2026_deb-sokal-higher-stirling-obstructions.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Cycle6HurwitzAllR.lean`: `'BravoLM15B.thm11_c33_discriminant_negative' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `Hermite5QuarticHankel.lean`: `'BravoLM14.thm4_c47_routh_pivot_neg' does not depend on any axioms`
- `HigherStirlingObstructions.lean`: `'DebSokal250718959.thm4c_subset_r6_row4_fail' does not depend on any axioms`
- `verify_base_obstructions.c` (-O0, -O3): `ALL_CHECKS_PASSED_INTEGER_ONLY_C99`
- `verify_cycle6_hurwitz_all_r.c` (-O0, -O3): `TOTAL_FNV1A_64: f2547e4a5ad1af05`
- `verify_hermite5_quartic_hankel.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `verify_base_obstructions.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_EXACT_RATIONAL`
- `verify_cycle6_hurwitz_all_r.py` (-ISB, -ISBO): `TOTAL_FNV1A_64: f2547e4a5ad1af05`
- `verify_hermite5_quartic_hankel.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25580443](https://doi.org/10.5281/zenodo.25580443) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25556548](https://doi.org/10.5281/zenodo.25556548) |

## Cite

```bibtex
@misc{jung25556547,
  author = {Jung, Henry Chan},
  title = {Exact Obstructions for Higher-Order Stirling Cycle and Subset Triangles: Hankel, Total-Positivity, Log-Concavity, Non-Real Zero, and Hurwitz Thresholds},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25580443}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
