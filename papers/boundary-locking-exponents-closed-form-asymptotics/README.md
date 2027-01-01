# Boundary-Locking Exponents and Closed-Form Asymptotics of the Stretched-Exponential Peak Variance Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25613364](https://doi.org/10.5281/zenodo.25613364) · [All versions: 10.5281/zenodo.25472840](https://doi.org/10.5281/zenodo.25472840) · [Zenodo record](https://zenodo.org/records/25613364)

**Keywords:** moment problem, asymmetric support, even moments, peak scaling, stretched exponential, boundary locking, closed-form threshold, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let θ_(m)^(*) ∈ (0, 1) denote the unique root of the critical variance equation f_(m)(θ):= mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0 for real m ≥ 2, and let c(m):= m(θ_m^*)^2 ∈ [(1)/(2), 1). For the two-parameter stretched-exponential normalization family g_β,γ(m):= (1 + β e^-γ√(m))c(m) with β ≥ 0 and γ ≥ 1, we establish the exact boundary-locking structure of the overshoot threshold β_(over)^(*)(γ):= inf_(m ≥ 2)B_(γ)(m) and the monotonicity threshold β_(mono)^(*)(γ):= inf_(m ≥ 2, E_(γ)(m) < 0)B_(d, γ)(m). At the exact anchor (m,θ_2^*) = (2,(1)/(2)), implicit differentiation yields the closed-form slope c'(2) = 2 2 - (5)/(4) ≈ 0.13629436 and second derivative c''(2) = -26^2 2 + 32 2 - (39)/(4) ≈ -0.06106858. Consequently, for 1 ≤ γ < γ_(over, 2) (γ_over,2:= √(2)(16 2 - 10) ≈ 1.54199467) the overshoot minimizer is strictly interior; for γ ≥ γ_(over, 2) the right derivative of B_(γ) at m = 2 is non-negative, and, whenever B_(γ) is non-decreasing on [2, ∞) (global monotonicity is open, Question 1), the minimizer locks at m = 2. For monotonicity, the local derivative vanishes uniquely on (0, ∞) at γ_mono,2 = √(2)(8c'(2)-(1)/(2)-2c''(2)/c'(2)) ≈ 2.10220400 > γ_over,2, and is strictly negative for 1 ≤ γ < γ_(mono, 2), forcing m_(mono)^(*)(γ) > 2. Under the standing global monotonicity hypothesis (L), γ ∈ [1, ∞) partitions into interior (1 ≤ γ < γ_(over, 2)), mixed (γ_(over, 2) ≤ γ < γ_(mono, 2)), and boundary-locked (γ ≥ γ_(mono, 2)), where both thresholds admit exact closed forms: β_over^*(γ) = e^γ√(2) and β_mono^*(γ) = γ_over,22γ - γ_over,2 e^γ√(2), yielding the exact ratio decay β_(mono)^(*)(γ)/β_(over)^(*)(γ) ∼ γ_(over, 2)/(2γ) → 0⁺. All m = 2 identities and brackets (c^(′)(2), γ_(over, 2), c^(″)(2), γ_(mono, 2)) and the locked ratio identity are interval-certified by a pure standard-library Python Fraction verifier with zero floating-point arithmetic; regime-separating witnesses at m ∈ (9)/(4), 4, 9 use exact rational bisection midpoints with reported margins.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_boundary-locking-exponents-closed-form-asymptotics.pdf |  | `e3c02d5977ff3d5c00c8887b0dc2c33f66770db4504a49b336d1ef44e328b563` | [Zenodo](https://zenodo.org/records/25613364/files/Jung_2026_boundary-locking-exponents-closed-form-asymptotics.pdf?download=1) |
| boundary-locking-exponents-closed-form-asymptotics-reproduction-1.0.4.zip |  | `1c732bbf05dc2975b7aba24cbfde5504fb41c53a3e391b60501c8e9f954f824e` | [Zenodo](https://zenodo.org/records/25613364/files/boundary-locking-exponents-closed-form-asymptotics-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `raw`, `verify_boundary_locking_exponent.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_boundary_locking_exponent.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25613364](https://doi.org/10.5281/zenodo.25613364) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25555854](https://doi.org/10.5281/zenodo.25555854) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25544562](https://doi.org/10.5281/zenodo.25544562) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510525](https://doi.org/10.5281/zenodo.25510525) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25472841](https://doi.org/10.5281/zenodo.25472841) |

## Cite

```bibtex
@misc{jung25472840,
  author = {Jung, Henry Chan},
  title = {Boundary-Locking Exponents and Closed-Form Asymptotics of the Stretched-Exponential Peak Variance Family},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25613364}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
