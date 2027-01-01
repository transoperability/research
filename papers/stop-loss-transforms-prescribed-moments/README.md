# Stop-loss transforms with prescribed moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.14 · 2026-12-28 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25702540](https://doi.org/10.5281/zenodo.25702540) · [All versions: 10.5281/zenodo.24914463](https://doi.org/10.5281/zenodo.24914463) · [Zenodo record](https://zenodo.org/records/25702540) · [한국어](README_KO.md)

**Keywords:** Henry Chan Jung, stop-loss transforms, adaptive sampling, moment constraints, convex approximation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Simchowitz, Jamieson, Suchow and Griffiths use unqueried intervals to lower-bound adaptive recovery of convex functions. For stop-loss transforms on [0, 1], three- and four-point replacements of a constant-density cell preserve the mean and variance and give a midpoint payoff gap of h/18, where h is the squared cell length times its density. Cauchy–Schwarz gives a square-root contraction for prescribed child half-width ratios and bounds a weighted partition sum for arbitrary laws of mean 0 < m ≤ 1/2. The partition estimate uses the coefficient L(m) from continuous-density optimization. Exact rational arithmetic checks explicit replacements, encloses L(m) at m = 1/9, 1/5, 1/4, 1/3, and verifies the exact zero-query minimax error m(1 − m)/2. For mean-only recovery we establish an explicit finite-q lower bound valid for all q > t² and m ∈ (0, 1/2], strengthening the asymptotic constant L(m) and the m = 1/2 bound 1/(8(q + 1)²). For two-moment fixed-variance recovery we extend the symmetric m = 1/2 lower-bound construction at v = 1/12 to every asymmetric mean m ∈ (0, 1/2], obtaining lower bounds that are continuous in v and change form at v_(c)(m) = m(1 − m)/3, and establish a matching O(√(v)/q^2) discrete Carlson upper bound for adaptive value-and-derivative queries. For zero-query two-moment recovery (q = 0), we also derive the exact minimax error A₀(m, v) for every m ∈ (0, 1/2] and v ∈ (0, m(1 − m)), governed by a sharp threshold at v₀(m) = m²(1 − m)/(1 + m) and attained at the strike c_(*) = m − v/(1 − m). For mean-only recovery we also determine the exact single-query minimax error A_1(1/2)=(3-2√(2))/4 (attained uniquely at c = 1/2) and prove explicit non-asymptotic O(L(m)/q²) upper bounds for both value-and-derivative queries (q ≥ 4) and value-only queries (q ≥ 8): A_q^vd(m)≤ 9(L(m)+t(1+tm)/(8⌈√(q)⌉))/(q-⌈√(q)⌉+1)^2 and, setting p = ⌊q/2⌋ and r=⌈√(p)⌉, A_(q)(m) ≤ 9(L(m) + t(1 + tm)/(8r))/(p − r + 1)² ∼ 36L(m)/q². Moreover, we extend the non-asymptotic two-moment upper bound to value-only queries, proving A_q^val(m,v)≤ (27π√(v))/(4(p-r)^2) ∼ (27π√(v))/(q^2) for q ≥ 10 with r=max(⌈√(p)⌉,⌈ 1/√(v)⌉)<p (p = ⌊q/2⌋), via two-sided Abel summation and (c, c + δ) greedy splitting. We also determine the exact single-query mean-only minimax error A₁(m) for every asymmetric mean m ∈ (0, 1/2], governed by a sharp phase transition at m₀ ∈ (1/17, 1/16) where (3 − 2m₀)²(2m₀ − m₀²) = 1. Near the upper variance boundary Δ:= m(1 − m) − v ↓ 0, we use the identity 𝔼[X(1 − X)] = Δ to establish non-asymptotic upper bounds for both value-and-derivative (q ≥ 4) and value-only (q ≥ 8) queries; they are of order Δlog (1/Δ)/q² once q ≥ max (4, ⌈1/Δ⌉²) and q ≥ 2max (4, ⌈1/Δ⌉²), respectively. Moreover, we prove a matching lower bound showing that this logarithmic factor is information-theoretically optimal up to constants: for every m ∈ (0, 1/2] and Δ ∈ (0, min {1/4, m(1 − m)/2}], a truncated-Pareto mixture with moment-preserving three- and four-point replacements yields A_(q)(m, v) ≥ Ω((1 − m)Δlog (1/Δ)/q²) for all q with ⌈√(q)⌉>1/β. Furthermore, we construct strictly interior-supported three- and four-point moment-preserving cell replacements on (l, u) that leave H(x), H^(′)(x⁻), and H^(′)(x⁺) invariant at all external points including l and u, thereby extending all cellwise lower bounds (mean-only, two-moment, and upper-boundary variance-deficit) to the full-subdifferential value-and-derivative model A_(q)^(vd) with no loss in the mean-only case and a constant factor 19/21 in the two-moment and variance-deficit cases (approaching 1 − ε via a parameterized interior family). In the small-variance regime 0 < v ≤ m²/3 (m ∈ (0, 1/2]), we prove the m-independent lower bounds A_q(m,v)≥ √(3v)/(18(q+1)^2) and A_q^vd(m,v)≥ 19√(3v)/(378(q+1)^2), removing the √(m(1-m)) factor and matching the O(√(v)/q^2) upper bounds uniformly over m for q at least a constant multiple of 1/v.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_stop-loss-transforms-prescribed-moments.pdf |  | `7bfd141993f9c877bf7535f7af61908fcaa85aabb7c0d032087e623c79c5b90c` | [Zenodo](https://zenodo.org/records/25702540/files/Jung_2026_stop-loss-transforms-prescribed-moments.pdf?download=1) |
| stop-loss-transforms-prescribed-moments-reproduction-1.0.14.zip |  | `0a854f47ab986488f44aa67adf017d65b36e736468bdb8fb5f721ae467f0ddfb` | [Zenodo](https://zenodo.org/records/25702540/files/stop-loss-transforms-prescribed-moments-reproduction-1.0.14.zip?download=1) |

## Machine check before release

- `verify_interior_vd_and_small_var.py` (-ISB, -ISBO): `INTERIOR_VD_SMALL_VAR_PASS interior_cells=4 endpoint_ctrl=1 small_var_cases=12 out_of_regime_ctrl=1 family_s99=1`
- `verify_mean_only_bounds.py` (-ISB, -ISBO): `MEAN_ONLY_BOUNDS_PASS q1_case1=70 q1_case2=29 upper_cases=16 neg_ctrl=1`
- `verify_release.py` (-ISB, -ISBO): `RELEASE_REPLAY_PASS`
- `verify_single_query_asymmetric.py` (-ISB, -ISBO): `SINGLE_QUERY_ASYMMETRIC_PASS interior=5 boundary=4 mesh_checks=369 shift_controls=2`
- `verify_value_only_two_moment.py` (-ISB, -ISBO): `VALUE_ONLY_TWO_MOMENT_PASS cases=48 insufficient_budget_check=1`
- `verify_value_only_upper_bound.py` (-ISB, -ISBO): `VALUE_ONLY_UPPER_BOUND_PASS cases=16 q_values=4 insufficient_budget_q6_prem=2`
- `verify_variance_deficit_lower.py` (-ISB, -ISBO): `VARIANCE_DEFICIT_LOWER_PASS cell_cases=3 mix_cases=6 insufficient_budget_check=2`
- `verify_variance_deficit_upper.py` (-ISB, -ISBO): `VARIANCE_DEFICIT_UPPER_PASS vd_cases=16 val_cases=16 insufficient_budget_check=1`
- `verify_variance_upper_bound.py` (-ISB, -ISBO): `VARIANCE_UPPER_BOUND_PASS cases=5 strict_control=1`
- `verify_zero_query_two_moment.py` (-ISB, -ISBO): `ZERO_QUERY_TWO_MOMENT_PASS pairs=24 continuity=4 mesh_checks=456 neg_ctrl=1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.14 | 2026-12-28 | [10.5281/zenodo.25702540](https://doi.org/10.5281/zenodo.25702540) |
| 1.0.13 | 2026-12-28 | [10.5281/zenodo.25701354](https://doi.org/10.5281/zenodo.25701354) |
| 1.0.12 | 2026-12-28 | [10.5281/zenodo.25699900](https://doi.org/10.5281/zenodo.25699900) |
| 1.0.11 | 2026-12-28 | [10.5281/zenodo.25698645](https://doi.org/10.5281/zenodo.25698645) |
| 1.0.0 | 2026-12-08 | [10.5281/zenodo.24914464](https://doi.org/10.5281/zenodo.24914464) |

## Cite

```bibtex
@misc{jung24914463,
  author = {Jung, Henry Chan},
  title = {Stop-loss transforms with prescribed moments},
  year = {2026},
  version = {1.0.14},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25702540}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
