# Algebraic Obstructions, Exact H_5-Equivariant Threshold, Affine-Fiber Factorization, and Partial-Difference-Matrix Sharpness for Prime-Square Circular Florentine Arrays

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25630144](https://doi.org/10.5281/zenodo.25630144) · [All versions: 10.5281/zenodo.25630143](https://doi.org/10.5281/zenodo.25630143) · [Zenodo record](https://zenodo.org/records/25630144)

**Keywords:** circular Florentine array, perfect sequence family, Teichmuller lift, Witt-carry obstruction, affine-fiber factorization, partial difference matrix, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let F_(c)(N) denote the maximum number of rows in a circular Florentine array CFA (k, N) of order N. Prior known values and lower bounds are F_(c)(9) = 2, F_(c)(25) ≥ 4, and F_(c)(49) ≥ 6 (Song 2000, as tabulated by Ye et al., arXiv:2209.12755, Table I), improved to F_(c)(25) ≥ 5 by Kirtchakov (August 2026) and to F_(c)(49) ≥ 7 by Wu, Wang, and Zha (arXiv:2612.41127v1, Conjecture 4.5, p. 18: F_(c)(p²) ≥ p for all primes p ≥ 5). None of the arrays constructed in this paper raise these bounds. Instead, we clarify the exact algebraic and combinatorial boundaries of Wu–Wang–Zha’s H_(p)-orbit equivariant method (Lemma 4.2) and partial-difference-matrix upper-bound framework (Remark 3.8 and Corollary 3.9). First, using the H_(p)-orbit homomorphism L(x) ≡ (1 − x^(p − 1))/p (mod p), we prove a universal Witt-carry obstruction (): for every odd prime p ≥ 3, no single H_(p)-equivariant row can extend any (p − 1)-row scalar-scaled family {c_(u)ρ₀: u ∈ 𝔽_(p)^(×)} to a p-row CFA (p, p²). Second, we construct an explicit H₅-equivariant 5 × 25 CFA and prove by exhaustive search that the maximum size strictly within the H₅-equivariant class is F_(c)^(H₅)(25) = 5 (); this is not an upper bound on general F_(c)(25). Third, we record an explicit counterexample over ℤ₂₅ showing that the mod-p shadow of an H_(p)-equivariant array need not have dual-affine-plane form, formulate an affine-fiber factorization with the exact sign convention −L(T_(u, j)) ≡ u⁻¹(c_(u)π(j) + d_(u)) (mod p) that breaks the Witt-carry obstruction when c_(u) ∝̸ u, and exhibit a 7 × 49 H₇-equivariant CFA arising from this construction (; inequivalence to the 7 × 49 array of Wu–Wang–Zha is not checked). Fourth, we construct explicit 4 × 7 and 6 × 7 partial difference matrices over ℤ₈ and ℤ₉ (), which together with Corollary 3.9 and F_(c)(8) = 1, F_(c)(9) = 2 establish that M = 6 is the exact combinatorial barrier of Remark 3.8 at P ∈ {8, 9}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_prime-square-cfa-orbits.pdf](Jung_2026_prime-square-cfa-orbits.pdf) | 138,106 | `8d198a4c629d1ff3a2a2b1580b42448e26c7d6d48639c7bd2bca6b0d168542a7` | [Zenodo](https://zenodo.org/records/25630144/files/Jung_2026_prime-square-cfa-orbits.pdf?download=1) |
| prime-square-cfa-orbits-reproduction-1.0.0.zip | 170,312 | `4e38bad7cede80631986c9cb1583533bade36efbf3bcf5f58b9821cd6d3af768` | [Zenodo](https://zenodo.org/records/25630144/files/prime-square-cfa-orbits-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `independent_maxclique_hp_cfa.c`: `compiled, no output`
- `verify_wu_wang_zha_2612_41127_c99.c` (-O0, -O3): `FNV1A_64=ba83054847d7f300`
- `wu_wang_zha_2612_41127_florentine_orbit_obstructions.lean`: `'PrimeSquareCFA.T14_lifted_sarwate_chain' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `independent_check_florentine_orbits.py` (-ISB, -ISBO): `RESULT ALL PASS`
- `verify_wu_wang_zha_2612_41127.py` (-ISB, -ISBO): `FNV1A_64=ba83054847d7f300`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25630144](https://doi.org/10.5281/zenodo.25630144) |

## Cite

```bibtex
@misc{jung25630143,
  author = {Jung, Henry Chan},
  title = {Algebraic Obstructions, Exact H_5-Equivariant Threshold, Affine-Fiber Factorization, and Partial-Difference-Matrix Sharpness for Prime-Square Circular Florentine Arrays},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25630144}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
