# Exact Circuit Laws and SQUID Loop-Inductance Limits for Complementary Photonic Heat Switches

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25732404](https://doi.org/10.5281/zenodo.25732404) · [All versions: 10.5281/zenodo.25615709](https://doi.org/10.5281/zenodo.25615709) · [Zenodo record](https://zenodo.org/records/25732404)

**Keywords:** photonic heat switch, Foster bound, dc-SQUID, loop inductance, Glasser master theorem, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Francesco Giazotto’s analysis of complementary photonic heat switches (arXiv:2612.33485v1), we establish four exact algebraic and analytic circuit results inside the linearised-junction lumped-element model. First, we extend the Glasser reflection-bandwidth sum rule of Eq. (8) to arbitrary finite junction capacitance C_(J) > 0, proving that the integrated reflection ∫₀^(∞)(1 − τ_(L, C₀)(ω)) dω = π/(4RC_(eff)) is strictly independent of the tunable inductance L. Second, using an exact rational Darboux witness at (d, a, b, c₀, W) = (81/100, 1,121/23, 1, 97/100), we show that the cumulative-dominance route of Appendix C does not extend once a step cutoff passes the OFF-state pole at x_(pole, off) = 9/10; Giazotto’s thermal 1/d bound at finite C_(J) remains intact. Third, upgrading Appendix F Eqs. (54)–(55) to all orders in β_(L) inside the linearised-junction model, we derive exact closed forms for both the OFF-state conductance ratio ρ_(off) = L_(J0)/L_(off) and the effective contrast ratio d_(eff) ≡ L_(on)/L_(off) in the stable zero-circulating-current regime, proving that the curvature-cancellation (stability-boundary) threshold β_(L)^(*)(d) = 4d/(1 − d²) of the zero-circulating-current stationary point is strictly independent of arm-inductance asymmetry δ ∈ [−1, 1]; beyond β_(L)^(*) that stationary point is unstable and the physical contrast reopens through the circulating-current minima of Giazotto’s Eq. (56), d_(eff) ≃ β_(L)/4 − 4d²/β_(L) > 0 to first order, so β_(L)^(*) is a stability boundary, not an achievable zero contrast. At d = 1/10, β_(L) = 1/5 (inside the stable regime), the extreme-arm split ratio is 109/91 for d_(eff) (versus 111/91 for ρ_(off), with L_(on)/L_(J0) = 44099/41980 at δ = 0). Fourth, we make Giazotto’s approximate single-shunt and two-shunt formulas in Eqs. (15), (18), and (33) exact, certifying the sharp single-shunt peak 4/(2 + k)² < 4/k², the two-shunt Π-network peak 1/(1 + k)², and the strict Rayleigh–Jeans spectral-weight hierarchy 1/d_(s) < R₁ < R₂ < 1/(d_(s)²d_(p)) with 1 < R₂/R₁ ≤ 2(1 + t)²/(1 + 2t)² < 2 (a = d_(s)d_(p), t = √(a/2)). All rational identities and witnesses are checked by a read-only exact-arithmetic Python verifier (17/17 PASS).

Open question. (1) Does a direct proof of Giazotto’s 1/d bound at finite C_(J) hold for the Bose–Einstein thermal kernel when the thermal band extends past ω_(pole, off)? (2) How do nonlinear current–phase corrections beyond the linearised-junction approximation shift the stability boundary β_(L)^(*)(d) and the extreme-arm splitting ratio 109/91? (3) Is there an exact all-order closed form for d_(eff) in the circulating-current regime β_(L) > β_(L)^(*)(d)? (4) Does the δ-monotonicity of Theorem (in the …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| giazotto-heat-switch-squid-limits-reproduction-1.0.3.zip |  | `ceb784621eac13687ce0fb9a7fbc12e4e1cf51598a4d8807b5430fdb0f81df7e` | [Zenodo](https://zenodo.org/records/25732404/files/giazotto-heat-switch-squid-limits-reproduction-1.0.3.zip?download=1) |
| Jung_2026_giazotto-heat-switch-squid-limits.pdf |  | `95c53ebec7eb7e502650c93e2ac44b7d040b246e0c19210c9644c4c9168aabc2` | [Zenodo](https://zenodo.org/records/25732404/files/Jung_2026_giazotto-heat-switch-squid-limits.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `GiazottoHeatSwitch.lean`: `'GiazottoHeatSwitch.thm5_theorem2_exact_rational_landmarks' does not depend on any axioms`
- `verify_giazotto_heat_switch.py` (-ISB, -ISBO): `VERDICT: ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25732404](https://doi.org/10.5281/zenodo.25732404) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25691502](https://doi.org/10.5281/zenodo.25691502) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25631401](https://doi.org/10.5281/zenodo.25631401) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615710](https://doi.org/10.5281/zenodo.25615710) |

## Cite

```bibtex
@misc{jung25615709,
  author = {Jung, Henry Chan},
  title = {Exact Circuit Laws and SQUID Loop-Inductance Limits for Complementary Photonic Heat Switches},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25732404}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
