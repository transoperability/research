# Exact Closed-Form Monotonicity Boundary-Stationarity Exponent of the Stretched-Exponential Peak Variance Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25693908](https://doi.org/10.5281/zenodo.25693908) · [All versions: 10.5281/zenodo.25473542](https://doi.org/10.5281/zenodo.25473542) · [Zenodo record](https://zenodo.org/records/25693908)

**Keywords:** moment problem, asymmetric support, even moments, peak scaling, stretched exponential, boundary stationarity, closed-form exponent, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the two-parameter stretched-exponential peak variance normalization g_β,γ(m):= (1 + β e^-γ√(m))c(m) (m ≥ 2, β ≥ 0, γ ≥ 1), where c(m):= m(θ_(m)^(*))² and θ_(m)^(*) ∈ (0, 1) solves f(m, θ):= mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0, the overshoot barrier B_(γ) is stationary at the boundary m = 2 exactly when γ = γ_over,2:= √(2)(16 2 - 10) ≈ 1.54199467 (global boundary-locking of the minimizer is Open Question 2). We prove a universal algebraic cancellation showing that for any positive, strictly increasing C² function c(m) and any boundary point m₀ ≥ 2, the logarithmic stationarity condition (d)/(dm) B_d,γ(m)|_m=m_0 = 0 loses its constant term identically and reduces to a linear equation in γ (for c^(′)(m₀) > 0; the root is admissible exactly when (c')/(c) - (c'')/(c') - (1)/(2m_0) > 0 at m₀), giving γ_mono(m_0) = 2√(m_0)((2c'(m_0))/(c(m_0)) - (c''(m_0))/(c'(m_0)) - (1)/(2m_0)). Second implicit differentiation of f(m, θ) = 0 at the exact anchor (2,(1)/(2)) yields c''(2) = -26^2 2 + 32 2 - (39)/(4) ≈ -0.06106858, producing the exact rational-in-ln 2 closed form γ_mono,2 = √(2)(672^2 2 - 840 2 + 261)/(16 2 - 10) ≈ 2.102203998956 and the exact mixed-regime gap γ_mono,2 - γ_over,2 = √(2)(416^2 2 - 520 2 + 161)/(16 2 - 10) ≈ 0.56020933. We also establish the large-m₀ gap asymptotic γ_mono(m_0) - γ_over(m_0) = -1/m_0 + (1)/(3)m_0^-3/2 + O(m_0^-2). Every identity and interval bound is certified by a pure standard-library Python Fraction verifier with zero floating-point arithmetic.

Open question. Global unimodality and boundary locking: Is B_(d, γ) decreasing then increasing on its whole domain {m ≥ m₀: E_(γ)(m) < 0} for every γ ∈ [1, γ_(mono)(m₀)), as a numerical grid up to m = 188 suggests, and does γ ≥ γ_(mono)(m₀) guarantee global locking at m₀?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-closed-form-monotonicity-boundary-locking.pdf |  | `1ce58da1f93725d8eed53b38ce563c24787a9fd1dd8bb52d45a25356f3b50a84` | [Zenodo](https://zenodo.org/records/25693908/files/Jung_2026_exact-closed-form-monotonicity-boundary-locking.pdf?download=1) |
| exact-closed-form-monotonicity-boundary-locking-reproduction-1.0.4.zip |  | `8723d73bf2a3e147c4f3f77280f212971ebd749a46f8d4d8c1d356f66a1a886f` | [Zenodo](https://zenodo.org/records/25693908/files/exact-closed-form-monotonicity-boundary-locking-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_exact_gamma_mono.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exact_gamma_mono.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25693908](https://doi.org/10.5281/zenodo.25693908) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25690503](https://doi.org/10.5281/zenodo.25690503) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677331](https://doi.org/10.5281/zenodo.25677331) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25482891](https://doi.org/10.5281/zenodo.25482891) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25473543](https://doi.org/10.5281/zenodo.25473543) |

## Cite

```bibtex
@misc{jung25473542,
  author = {Jung, Henry Chan},
  title = {Exact Closed-Form Monotonicity Boundary-Stationarity Exponent of the Stretched-Exponential Peak Variance Family},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25693908}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
