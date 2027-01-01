# Exact Cusp Thresholds, Fold Geometry, and Relaxation Peaks for Saturation-Regularized Shear-Thinning Active Brownian Particles

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25675260](https://doi.org/10.5281/zenodo.25675260) · [All versions: 10.5281/zenodo.25621199](https://doi.org/10.5281/zenodo.25621199) · [Zenodo record](https://zenodo.org/records/25675260)

**Keywords:** active Brownian particles, shear thinning, cusp catastrophe, bistability, fold geometry, relaxation peak, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Yi He (arXiv:2612.31080v1, 2026) analyzed steady-state bistability for an active Brownian particle with power-law self-induced shear thinning regularized by a saturation velocity v_(sat), establishing the three-regime phase structure explicitly at β = 2 and noting that the general-β case remained open. Starting from the extremum condition in He’s Supplementary Material S4.3, we give complete analytic proofs for every real exponent β > 1 that a bistable window exists if and only if v_(sat)/v₀ > ((β + 1)/(β − 1))^((β + 1)/β), with equality marking the cusp; that three positive steady states occur if and only if the dimensionless feedback parameter α lies strictly between the two fold branches; that the fold slope dα/d(h^(β)) = (1 + w)/(β − 1 − w) is strictly positive on both branches although dα/dw and d(h^(β))/dw both change sign at the cusp; that the bistable window width obeys the exact 3/2-law α₊(h) − α₋(h) ∼ K(β)(h_(cusp)^(β) − h^(β))^(3/2) near the cusp; and that the cusp-to-bare threshold ratio R(β) = α_(cusp)/α_(c) = 4(β/(β + 1))^(β + 1) increases strictly from 1 to 4/e on (1, ∞). At β = 2, we obtain the exact discriminant cubic Φ(u, α) with Disc_(α)Φ = −16u(27u − 1)³, the all-order weak-saturation Lagrange series for the upper fold branch in terms of OEIS A000139, and the complementary Puiseux expansion of the lower fold branch. At β = 1, a completed-square identity gives the exact relaxation-time peak α_(peak) = 1 + v₀/v_(sat) and maximum relaxation time _max/_rh = (1)/(2)(1 + 1 + v_sat/v_0), refining He’s leading small-h scaling. All results apply strictly to the single-particle, power-law, saturation-regularized model; independent exact-rational Python scripts verify sampled algebraic identities alongside two archival Lean 4 certificates of narrower scope.

Open question. Three concrete problems remain open beyond the single-particle algebraic closure established here: (i) formalizing Theorem (in the paper) for general real β > 1 in Lean 4 using real-power calculus, extending the narrower rational β = 1/2 and β = 2 archival certificates; (ii) determining whether a closed-form cusp curve and universal cusp-to-bare ratio R(β) persist for non-power-law shear-thinning constitutive laws such as Carreau–Yasuda fluids; and (iii) testing how hydrodynamic interactions, …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-cusp-thresholds-fold-geometry-relaxation-reproduction-1.0.2.zip |  | `92359119cecf458579689e7a57a203bc27a6ee24a823c63f93de1f47ff819350` | [Zenodo](https://zenodo.org/records/25675260/files/exact-cusp-thresholds-fold-geometry-relaxation-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-cusp-thresholds-fold-geometry-relaxation.pdf |  | `cb680523f028c8a85ac6fd93cf9547e9ff38440d54ec2f535d80b2126c033d16` | [Zenodo](https://zenodo.org/records/25675260/files/Jung_2026_exact-cusp-thresholds-fold-geometry-relaxation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`AbpRational.lean`, `AbpRational.out`, `CHANGELOG.md`, `CITATION.cff`, `CondMatSoftABP.lean`, `CondMatSoftABP.out`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_abp.out`, `check_independent_abp.py`, `main.tex` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AbpRational.lean`: `'discCubic' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `CondMatSoftABP.lean`: `'CondMatSoftABP.thm4_zero_axiom_cusp_ratios_and_bistable_witnesses' does not depend on any axioms`
- `check_independent_abp.py` (-ISB, -ISBO): `SUMMARY: 0 failed; mutate=0`
- `verify_abp_rational.py` (-ISB, -ISBO): `BODY_SHA256: 3ca1b7e7bd0b56cf3a93f5ced6a36213528bf5c2924ede297cb4f3211bc588b7`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25675260](https://doi.org/10.5281/zenodo.25675260) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25653586](https://doi.org/10.5281/zenodo.25653586) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621200](https://doi.org/10.5281/zenodo.25621200) |

## Cite

```bibtex
@misc{jung25621199,
  author = {Jung, Henry Chan},
  title = {Exact Cusp Thresholds, Fold Geometry, and Relaxation Peaks for Saturation-Regularized Shear-Thinning Active Brownian Particles},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25675260}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
