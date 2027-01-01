# Exact Algebraic Structure, Closed-Form Sonic Points, and First-Order Response in a Time-Steady Spherical Standing Accretion Shock

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-25 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25610847](https://doi.org/10.5281/zenodo.25610847) · [All versions: 10.5281/zenodo.25584598](https://doi.org/10.5281/zenodo.25584598) · [Zenodo record](https://zenodo.org/records/25610847)

**Keywords:** standing accretion shock, antesonic condition, Rankine-Hugoniot relations, adiabatic index, sonic radius, linear stability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish four exact algebraic and analytic results for the idealized time-steady, spherically symmetric standing accretion shock with pressureless free fall analyzed by Thompson, Coughlin, and Raives (2026, arXiv:2612.28961v1). First, including constant specific dissociation energy parameterized by δ (following C. Thompson 2000; Fernández and Thompson 2009a,b; and eq. (11) of arXiv:2612.28961v1), we obtain a universal factorization of the antesonic deficit ξ_(ante) − ξ_(sh)(δ) valid for all adiabatic indices γ > 1, yielding the exact threshold branches d₊(γ) = 3(3γ − 5)/(16(γ − 1)) for γ ≥ 5/3 and, as a formal branch outside the physical range 1 < γ < 3, d₋(γ) = (γ − 7)/(16(γ − 1)) for γ ≥ 7. At δ = 0 this recovers eq. (9) and footnote 2 of the source paper. Second, from the Bernoulli–adiabatic flow relations we derive the closed-form Mach-number law M²(D) = 2/((γ − 1)(D² − 1)) and a closed-form equation for the interior sonic radius for γ > 5/3: ρ_(s)(γ)^((3γ − 5)/2) = (2γ/(γ + 1))((γ − 1)/(γ + 1))^((γ − 1)/2), giving exact checkpoints ρ_(s)(2) = 16/27, ρ_(s)(3)² = 3/4, and ρ_(s)(5)⁵ = 20/27, and evaluating to ρ_(s)(7/4) ≈ 0.1397 in agreement with the numerical value ≈ 0.14 in Kundu and Coughlin (2022). Third, we give a closed-form formula for the asymptotic antesonic-to-shock radius ratio L(γ) for 1 < γ < 5/3, yielding L(3/2) = 3⁴ ⋅ 5¹⁰/2²⁸ = 791015625/268435456 exactly and the expansion ln L(5/3 − ε) = 1 + (3/8)ε + O(ε²), proving L(γ) → e from above. Fourth, for the γ = 5/3 background we compute an exact first-order (O(σ)) response solving the linearized equations (47)–(50) of arXiv:2612.28961v1; under the inner boundary condition (52) at fixed ρ_(in) > 0, this condition has a simple zero at σ = 0. All results apply strictly to the time-steady spherical free-fall model and make no claim about real core-collapse supernova explosions.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-algebraic-structure-closed-form-sonic.pdf |  | `9d0eb2925ac90c3582e29fd1e664e0c18c7d819372e57da41485dd2631cb6470` | [Zenodo](https://zenodo.org/records/25610847/files/Jung_2026_exact-algebraic-structure-closed-form-sonic.pdf?download=1) |
| exact-algebraic-structure-closed-form-sonic-reproduction-1.0.1.zip |  | `b579141aea1926cc8fef07d58d9be259eb1c033ec1946cdecaede4d474664a27` | [Zenodo](https://zenodo.org/records/25610847/files/exact-algebraic-structure-closed-form-sonic-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verify`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `StandingShockExact.lean`: `'StandingShockExact.thm3_benchmarks_sonic_radii_and_e_limit' does not depend on any axioms`
- `check_independent_shock.py` (-ISB, -ISBO): `check_independent_shock: ALL 1745 CHECKS PASS`
- `verify_shock_exact.py` (-ISB, -ISBO): `C07_ALL_GATES: PASS (8/8 gates, exact fractions)`
- `verify_shock_extended.py` (-ISB, -ISBO): `CLAIM_GATES=16/16`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25610847](https://doi.org/10.5281/zenodo.25610847) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25584599](https://doi.org/10.5281/zenodo.25584599) |

## Cite

```bibtex
@misc{jung25584598,
  author = {Jung, Henry Chan},
  title = {Exact Algebraic Structure, Closed-Form Sonic Points, and First-Order Response in a Time-Steady Spherical Standing Accretion Shock},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25610847}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
