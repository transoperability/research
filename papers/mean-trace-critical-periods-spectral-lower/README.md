# Mean-Trace Critical Periods and Spectral Lower Bounds for Bounded-Stiffness Brownian Gyrators

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-28 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25695855](https://doi.org/10.5281/zenodo.25695855) · [All versions: 10.5281/zenodo.25576011](https://doi.org/10.5281/zenodo.25576011) · [Zenodo record](https://zenodo.org/records/25695855)

**Keywords:** Brownian gyrator, stochastic thermodynamics, mean-trace constraint, spectral lower bound, golden ratio, isoperimetric inequality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We sharpen the critical-period question posed for bounded-stiffness overdamped Brownian gyrators in Section IV (p. 10) of Zhao and Xu (arXiv:2612.36089v1), without claiming a complete closed-form solution for the pointwise spectral constraint 0 < K(t) ≤ κI. Building directly on the weighted-metric Huber and Bol–Fiala isoperimetric method with loop splitting introduced by Zhao and Xu (p. 4), we construct constant-scale cycles approaching from above (positive work for every P > P_(trace)(τ)) the critical period P_trace() = (2πγ)/() (√()+1)/(√()-1), = (T_1)/(T_2) > 1,for the weaker mean-trace constraint{1}{P}_0^P {1}{2}trK(t),dt ≤ (at constant normalized scale C), which relaxes 0 < K(t) ≤ κI. This threshold exceeds Zhao and Xu’s stiffness thresholdP_{ZX}() = {4πγ{}}{(-1)}(Eq. (42)) by a factor{({}+1)^2}{2{}} = 2 + {({}-1)^2}{2{}} > 2for every τ > 1. With the Jacobian factor h = 2Y/(r² + 1) indu dv = -{8Y}{(r^2+1)^3},dX dY, the trace-metric area-to-flux density ratio is(T_1+T_2 r^2)(r^2+1)/(2|X|Y) ≥ ({T_1}+{T_2})^2, so the weighted-metric proof shows that positive work under the weaker mean-trace constraint at constant normalized scale C requires P > P_(trace)(τ); together with the explicit small-ellipse construction, P_(trace)(τ) is the exact mean-trace critical period at constant scale C, and for P > P_(trace)(τ) the work obeysW ≤ (/γ)k_B T_1({{}-1}{{}+1})^2 (P-P_{trace}())^2/P. We include the explicit chart transformation (X, Y) ↔ (C, u, v), the work–flux–dissipation derivation via Cauchy–Schwarz and Bol–Fiala, and the aligned infinitesimal ellipse perturbation that establishes reachability for all P > P_(trace)(τ). For the pointwise spectral constraint 0 < K(t) ≤ κI, a radial hyperbolic metric on the unit disk satisfiesK_{rad}(r) ≤ -{1}{2}, and for the radial small-circle family at u = 0, v = s ∈ (0, 1), the τ → 1⁺ limit of (τ − 1)P_(sc)(τ; 0, s) is minimized exactly at s = ϕ⁻¹ (φ = (1+{5})/2), givingP_{spec}() = {4πγ,φ^{5/2}}{(-1)}; extending this bound globally to all finite-amplitude protocols via the radial Huber/Bol–Fiala inequality remains conditional on a separate global radial area–flux–perimeter estimate, yielding the conditional combined benchmark max P_(trace)(τ), P_(spec)(τ) (which we prove unconditionally is a lower bound within the entire small-circle family) with exact crossover at_* = ({2φ^{5/2}}-1)^2 ≈ 2.4988. Explicit small-circle constructions approach the benchmark max P_(trace), P_(spec) from above (with ratio tending to 1) as τ → 1⁺ (constant ϕ^(5/2)) and as τ → ∞ (constant 2πγ/κ). Between these limits, a reproducible two-stage grid and local-refinement optimizer (code/optimize_small_circle.py) gives a sampled peak ratio 1.64497 ≈ 1.6450 near τ_(*) (numerical), while the explicit witness P_(explicit)(τ) alone proves analytically that P_(spec)^(*)(τ)/max P_(trace)(τ), P_(spec)(τ) ≤ 1.68897 < 1.69 for all τ > 1 (Corollary). All algebraic identities, rational curvature margins, trap positive-definiteness checks, and crossover brackets are checked with exact integer andQ({5}) arithmetic in Python and C99; the accompanying Lean 4 file formalizes only cleared-denominator polynomial facts, not the isoperimetric inequalities.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mean-trace-critical-periods-spectral-lower-reproduction-1.0.8.zip |  | `16eab8d73cdb2325fa0cf75253abe5a49f8f56f77665cf4e809537059f21996d` | [Zenodo](https://zenodo.org/records/25695855/files/mean-trace-critical-periods-spectral-lower-reproduction-1.0.8.zip?download=1) |
| Jung_2026_mean-trace-critical-periods-spectral-lower.pdf |  | `eab44f8ef3c81d93fadbbbbabee617ae4837b0301d4a1e4bb64a03c70684bb5c` | [Zenodo](https://zenodo.org/records/25695855/files/Jung_2026_mean-trace-critical-periods-spectral-lower.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gyrator_stiffness_bounds.c` (-O0, -O3): `TOTAL_FNV1A_64=928596049417c15e`
- `GyratorStiffnessBounds.lean`: ` Quot.sound]`
- `check_independent_gyrator_stiffness.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `optimize_small_circle.py` (-ISB, -ISBO): `100.000000,1.269,7.679,0.423,10.802,10.321,1.34398,0.8957,0.2936`
- `verify_gyrator_stiffness_bounds.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=928596049417c15e`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-28 | [10.5281/zenodo.25695855](https://doi.org/10.5281/zenodo.25695855) |
| 1.0.7 | 2026-12-27 | [10.5281/zenodo.25688347](https://doi.org/10.5281/zenodo.25688347) |
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25683184](https://doi.org/10.5281/zenodo.25683184) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25673656](https://doi.org/10.5281/zenodo.25673656) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25660439](https://doi.org/10.5281/zenodo.25660439) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25627077](https://doi.org/10.5281/zenodo.25627077) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25618064](https://doi.org/10.5281/zenodo.25618064) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609089](https://doi.org/10.5281/zenodo.25609089) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25576012](https://doi.org/10.5281/zenodo.25576012) |

## Cite

```bibtex
@misc{jung25576011,
  author = {Jung, Henry Chan},
  title = {Mean-Trace Critical Periods and Spectral Lower Bounds for Bounded-Stiffness Brownian Gyrators},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25695855}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
