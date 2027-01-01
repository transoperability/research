# Resonant Darboux bifurcations and zero-damping three-way families in the asymmetric nonsmooth Stommel two-box model

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25807340](https://doi.org/10.5281/zenodo.25807340) · [All versions: 10.5281/zenodo.25638182](https://doi.org/10.5281/zenodo.25638182) · [Zenodo record](https://zenodo.org/records/25807340)

**Keywords:** Stommel two-box model, nonsmooth systems, structural identifiability, Darboux curves, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior invariant-curve analyses of the generalized nonsmooth Stommel two-box model (extending the nonsmooth Stommel-box model of) excised both the 2: 1 damping resonance θ₃ = 2θ₄ and the asymmetric-switching resonance (3κ₊ + 2κ₋)θ₃ = (3κ₊ + 4κ₋)θ₄, where the three-way Darboux formulas become singular. Here we drop both non-degeneracy hypotheses and resolve all three resonant strata. First, at θ₃ = 2θ₄ ≠ 0, we prove that the hyperbolic branch V₂ collapses via −θ₄ = 0, contradicting θ₄ ≠ 0, whereas the affine branches V₁(T) = aT + b (b = aθ₄/(κ₊(a − 1))) and V₃(T) = a₃T + b₃ (a₃ = 1 + ρ(1 − a), b₃ = −ρb, ρ = κ₊/κ₋) survive as a free-slope 1-parameter two-way reflected family for every a ∉ {1, 1 + ρ⁻¹}. Second, at (3κ₊ + 2κ₋)θ₃ = (3κ₊ + 4κ₋)θ₄ (θ₄ ≠ 0), V₁ and V₂ survive while a₃ = 0 forces the negative-branch curve V₃(T) ≡ b₃ ≠ 0 to collapse within the three-way ansatz when θ₄ is kept fixed and V₃ is affine (whereas the free-slope two-way reflected family (V₁, V₃) survives, and allowing θ₃, θ₄ to change restores a hyperbolic third curve V₃(T) = θ₁/(κ₋T) on s = −1). Third, at the double-degenerate zero-damping limit θ₃ = θ₄ = 0, b = b₃ = 0 and all three branches (V₁, V₂, V₃) survive simultaneously as a free-slope 1-parameter three-way Darboux family. We also settle the a = 1 zero-damping two-way reflected pair and prove that continuation across the switching surface T = V has no sliding modes: when the (V₁, V₃) pair reaches T = V at time t^(*), the temperature records separate in τ = t − t^(*) at exact order τ² (κ₊ ≠ κ₋, b ≠ 0), τ³ (κ₊ ≠ κ₋, b = 0), or τ⁴ (κ₊ = κ₋, b ≠ 0), and coincide for all time when κ₊ = κ₋ and b = 0; before any hitting time the records coincide on their branches (Proposition). Pure-rational Python verifiers check branch signs at T(0) = −5, all degrees through 40, the surviving free-slope (V₁, V₃) pair at the second resonance, the continuation orders through τ⁷, the a = 1 zero-damping pair (and its generalization to all θ₃ = θ₄), the s = −1 Laurent classification (c ≠ 0), the hyperbolic third curve on the second resonance through degree 30, an explicit all-positive witness on the first stratum (all-positive tuples exist on the first two strata and none on the third), and negative controls with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| resonant-darboux-bifurcations-zero-damping-three-reproduction-1.0.6.zip |  | `7127ee6f335adfadd802661978986f373f926fb982b842a6a3e7b65e9f9443da` | [Zenodo](https://zenodo.org/records/25807340/files/resonant-darboux-bifurcations-zero-damping-three-reproduction-1.0.6.zip?download=1) |
| Jung_2026_resonant-darboux-bifurcations-zero-damping-three.pdf |  | `d4266b8aae8e0bbca0ddfecd1170b384d35a11859fa4e3775e20b3e37470cbe0` | [Zenodo](https://zenodo.org/records/25807340/files/Jung_2026_resonant-darboux-bifurcations-zero-damping-three.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `pos_checks=9 pos_fails=0 branch_checks=14 branch_fails=0 neg_rejected=3/3 total_fails=0 case2_th3=19/14 case2_a3=0`
- `verify_continuation.py` (-ISB, -ISBO): `split_checks=4 split_fails=0 a1_gift_ok=1 a0_gift_ok=1 neg_ok=1`
- `verify_v106.py` (-ISB, -ISBO): `v106_checks=13 v106_fails=0 taylor_deg=30 neg_rejected=1/1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25807340](https://doi.org/10.5281/zenodo.25807340) |
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25799162](https://doi.org/10.5281/zenodo.25799162) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25770980](https://doi.org/10.5281/zenodo.25770980) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25725250](https://doi.org/10.5281/zenodo.25725250) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25668699](https://doi.org/10.5281/zenodo.25668699) |
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25638183](https://doi.org/10.5281/zenodo.25638183) |

## Cite

```bibtex
@misc{jung25638182,
  author = {Jung, Henry Chan},
  title = {Resonant Darboux bifurcations and zero-damping three-way families in the asymmetric nonsmooth Stommel two-box model},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25807340}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
