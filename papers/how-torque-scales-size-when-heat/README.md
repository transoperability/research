# How torque scales with size when heat is the limit: a conditional 7/2 law

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25602507](https://doi.org/10.5281/zenodo.25602507) · [All versions: 10.5281/zenodo.25524400](https://doi.org/10.5281/zenodo.25524400) · [Zenodo record](https://zenodo.org/records/25602507)

**Keywords:** actuator scaling, electromagnetic motor constant, thermal duty cycle, legged robotics, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When a legged robot or electromagnetic actuator is scaled up isotropically by a length factor s > 0, mass grows as s³ and required gravity torque grows as s⁴. A common shortcut equates surface-area heat dissipation (∝ s²) directly with continuous torque (∝ s²), predicting a steep s⁻² collapse in continuous torque-to-gravity margin. That step is not justified on its own because it omits how electrical resistance and flux linkage scale with geometry. Under isotropic scaling with fixed materials, air-gap flux density, winding turns, resistivity, linear torque–current relation, fixed gear ratio, and an area-limited average copper-loss budget, the torque constant scales as K_(t) ∝ s² and winding resistance as R ∝ s⁻¹, so the squared motor constant scales as K_(M)² = K_(t)²/R = Bs⁵. Combining K_(M)² with an allowable average copper loss Q_(allow) = Cxs² (cooling multiplier x ≥ 1) recovers the classical heat-limited conditional 7/2 law (Hannaford et al., 1996): _cont(s,x) = √(BCx) s^7/2 and gravity margin _cont/_g = √(BCx)/(A√(s)) s^-1/2. When an independent peak air-gap shear-stress limit τ_(peak) = Ps³ permits gravity torque (s ≤ P/A), the exact average-heat-budget duty cycle for rectangular gravity-torque pulses is δ_(max)(s, x) = min (1, βx) with β = BC/(A²s). At s = 4 (A = B = C = 1, P = 4), δ_(max) = 1/4 without extra cooling (versus 1/256 under an unjustified s² torque assumption), and a cooling factor x = 4 restores full duty. Finally, we solve the continuous cooling-cost problem J(x) = 1 − min (1, βx) + c(x − 1) globally on [1, X] without discretization, exhibiting a piecewise-linear threshold at c = β (proved globally). All results are analytical model statements—not physical measurements—and are cross-checked with exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| how-torque-scales-size-when-heat-reproduction-1.0.3.zip |  | `1a95b85237b59cdd4b91b9d532696a209d01b334671db6c59f4b08dd48c90e97` | [Zenodo](https://zenodo.org/records/25602507/files/how-torque-scales-size-when-heat-reproduction-1.0.3.zip?download=1) |
| Jung_2026_how-torque-scales-size-when-heat.pdf |  | `c0e6dcf692966bf39f37a54bfe6beac8103786f9cd8f0f1a6b8b7ca6a8c01e63` | [Zenodo](https://zenodo.org/records/25602507/files/Jung_2026_how-torque-scales-size-when-heat.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `raw`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_thermal_torque_scaling.py` (-ISB, -ISBO): `PASS: scaling_identities=3125/3125 cost_cases=3000/3000 ties=24 worked_s4=OK (duty_x1=1/4 duty_x4=1 legacy_s2=1/256)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25602507](https://doi.org/10.5281/zenodo.25602507) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25549230](https://doi.org/10.5281/zenodo.25549230) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25524401](https://doi.org/10.5281/zenodo.25524401) |

## Cite

```bibtex
@misc{jung25524400,
  author = {Jung, Henry Chan},
  title = {How torque scales with size when heat is the limit: a conditional 7/2 law},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602507}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
