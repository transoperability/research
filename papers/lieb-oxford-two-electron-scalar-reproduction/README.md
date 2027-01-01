# Exact Rational Certification of the Two-Electron Lieb–Oxford Scalar Inequality and a Conditional Wallis Ceiling for N ≥ 3

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25618409](https://doi.org/10.5281/zenodo.25618409) · [All versions: 10.5281/zenodo.25613880](https://doi.org/10.5281/zenodo.25613880) · [Zenodo record](https://zenodo.org/records/25618409)

**Keywords:** Lieb-Oxford bound, exchange energy, exact rational arithmetic, interval envelopes, SU(N) Bloch-Fierz identity, Wallis sequence, B2AGI, Transoperability, Theory of Transoperability, ToT, Lieb--Oxford bound, $SU(N)$ Bloch--Fierz identity

## Abstract

In a recent preprint on the Lieb–Oxford bound for the quantum-mechanical exchange energy, Ye Li (arXiv:2612.19596v2, 15 December 2026) proves C_(*) ≤ 1.091840, establishes that the optimal two-electron constant equals the one-electron value C₁ ≈ 1.091817 (by combining the upper bound with the one-electron lower bound), and leaves open whether C_(*) = C₁ holds for arbitrary electron number N. A key auxiliary step in Ye Li’s two-electron argument is the three-variable simplex inequality ∑_i=1^3 H(t_i) ≤ 3 · 4^4/3 on t₁ + t₂ + t₃ = 3 (t_(i) ≥ 0), where H(t) = (1+√(t))^8/3 + |1-√(t)|^8/3, which the author summarizes as elementary but lengthy calculus. Here we provide a self-contained, exact-rational reproduction of that scalar inequality and record a conditional Wallis-sequence ceiling for N ≥ 3. First, cubing the terms of H^(″)(t) gives the algebraic identity (1 − s)²(3 + 2s)³ − (1 + s)²(3 − 2s)³ = 4s³(4s² − 5) (s=√(t)), identifying the unique inflection point t₀ = 5/4 (already stated in Ye Li’s Supplement SII.2) and reducing the simplex bound to two univariate functions g₂(t) and g₁(t) on [5/4, 3]. Second, a pure-rational linear-envelope certificate over 14 dyadic bins of width 1/8 for g₂ (certified margin > 1/100, essentially sharp relative to the true minimum gap ≈ 0.01059 at t = 5/4) and 10 bins on [7/4, 3] plus endpoint convexity on [5/4, 7/4] for g₁ (certified margin > 1/40) proves both inequalities strictly below 3 ⋅ 4^(4/3). Third, we record the SU(N) Bloch–Fierz identity (d = N² − 1) with illustrative exact ℚ[i] checks for N = 2, 3, 4, together with the algebraic scaling formulas R_N(u) = (4u)/((N-1)(1+u)^2) ≤ (1)/(N-1) and M_(bal)(N, 1)³ = 2(N − 1)³/N (equal to 1 at N = 2 and ≥ 16/3 for N ≥ 3). Fourth, we record the Wallis-sequence ceiling [(N-1) d M_1(d)^2]^-1 < (π)/(2(N-1)) < 1 for all N ≥ 3 (whereas the N = 2 value is 4/3 > 1). If a linear-odd-part construction is shown to obey R_(N)[ϕ] ≤ [(N − 1) d M₁(d)²]⁻¹ for a precisely defined ratio R_(N)[ϕ], that route cannot reach C₁ for N ≥ 3; we do not prove that antecedent here, and the question C_(*) = C₁ for general N remains open. All arithmetic checks are verified deterministically in exact Fraction arithmetic using the Python standard library alone.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| lieb-oxford-two-electron-scalar-reproduction-reproduction-1.0.1.zip |  | `4efb87b657e973c4ed95fa895a6ad8f679a94ef0072ef3839e95567204a9a124` | [Zenodo](https://zenodo.org/records/25618409/files/lieb-oxford-two-electron-scalar-reproduction-reproduction-1.0.1.zip?download=1) |
| Jung_2026_lieb-oxford-two-electron-scalar-reproduction.pdf |  | `64d6003daf10f2aee109dade7de802c670f17c022a960b79bf85ffaf7e12db15` | [Zenodo](https://zenodo.org/records/25618409/files/Jung_2026_lieb-oxford-two-electron-scalar-reproduction.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_lieb_oxford_scalar.py` (-ISB, -ISBO): `STATUS=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25618409](https://doi.org/10.5281/zenodo.25618409) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25613881](https://doi.org/10.5281/zenodo.25613881) |

## Cite

```bibtex
@misc{jung25613880,
  author = {Jung, Henry Chan},
  title = {Exact Rational Certification of the Two-Electron Lieb–Oxford Scalar Inequality and a Conditional Wallis Ceiling for N ≥ 3},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618409}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
