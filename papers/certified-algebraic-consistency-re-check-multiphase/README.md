# Certified Algebraic Consistency Re-Check of the Multiphase Hadean Tidal Equations in van Dijk et al. (2026)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25615417](https://doi.org/10.5281/zenodo.25615417) · [All versions: 10.5281/zenodo.25615416](https://doi.org/10.5281/zenodo.25615416) · [Zenodo record](https://zenodo.org/records/25615417)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, certified algebraic consistency re-check, multiphase hadean tidal equations, van dijk et, multiphase tides

## Abstract

We present a certified algebraic and symbolic consistency re-check of the governing tidal, poroelastic, Laplace-ocean, and secular orbital equations printed in the PDF of van Dijk, Farhat, Nicholls, and Lichtenberg (arXiv:2612.21882v1, 14 December 2026, 38 pp.). The open questions of that paper are physical (for example, the Moon’s thermal evolution “remains open,” Section 4.3, p. 21); this note addresses none of those physical questions and makes no novelty claim (UNVERIFIED-NOVELTY). Instead, we verify five algebraic consistency properties (R1–R5) directly from the printed PDF equations using exact Laurent-polynomial and rational-arithmetic scripts: (R1) the 6 × 6 elastic and 8 × 8 poroelastic-gravitational motion matrices in Eqs. (A1) and (A3)–(A7) satisfy exact symplectic reciprocity J(A + I/r) = [J(A + I/r)]^(⊤) with tr A = −6/r and −8/r, preserving r²y_(A)^(⊤)Jy_(B) across all six interior Table 1 interfaces (and we quantify the blind spot of this check: it catches sign flips in 55 of 79 off-diagonal monomials, leaving 24 conjugate-pair monomials unconstrained); (R2) exact non-strict Gassmann–Reuss–Voigt gap identities for Eq. (5) with equality at k_(d) = 0 and k_(d) = (1 − v)k_(s); (R3) the exact frequency-peak quadratic 3x² + (σ_(R)² − 2a)x − a² = 0 and two-sided bracket for the Rayleigh-drag fluid Love number in Eq. (25); (R4) the homogeneous-sphere dissipation ceiling |Imk_n| ≤ (3)/(4(n-1))(a_n)/(1+a_n) for Eq. (17) under any rheology with Re (μJ̃) ≥ 1 (covering the paper’s Andrade model Eq. (7) and attained by the Maxwell model Eq. (6)); and (R5) exact per-harmonic angular-momentum conservation and mechanical energy dissipation for the isolated tidal terms in Eqs. (36)–(38) and (47), while noting that the solar evection term alters Earth–Moon orbital angular momentum. Four algebraic observations already stated in van Dijk et al. are explicitly separated and labeled as restatements.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_certified-algebraic-consistency-re-check-multiphase.pdf](Jung_2026_certified-algebraic-consistency-re-check-multiphase.pdf) | 114,028 | `814ee32722e95afb029cb9d62d6a80f3c8680e2b579b40005b4e66809bfd1b31` | [Zenodo](https://zenodo.org/records/25615417/files/Jung_2026_certified-algebraic-consistency-re-check-multiphase.pdf?download=1) |
| certified-algebraic-consistency-re-check-multiphase-reproduction-1.0.0.zip | 152,393 | `a88fa4683b539c42f1aaf3275746ce64e2b70ab611aed02a178d9589c1ab6f31` | [Zenodo](https://zenodo.org/records/25615417/files/certified-algebraic-consistency-re-check-multiphase-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_multiphase_tides.py`, `main.tex`, `verify_primary_multiphase_tides.py`, `verify_secondary_multiphase_tides.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `check_independent_multiphase_tides.py` (-ISB, -ISBO): `RESULT PASS 9/9`
- `verify_primary_multiphase_tides.py` (-ISB, -ISBO): `VERDICT: PASS (8/8 gates passed)`
- `verify_secondary_multiphase_tides.py` (-ISB, -ISBO): `OVERALL PASS 16/16`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615417](https://doi.org/10.5281/zenodo.25615417) |

## Cite

```bibtex
@misc{jung25615416,
  author = {Jung, Henry Chan},
  title = {Certified Algebraic Consistency Re-Check of the Multiphase Hadean Tidal Equations in van Dijk et al. (2026)},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25615417}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
