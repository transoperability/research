# Three-Point Symmetric Design, Robustness Trade-Offs, and Shared Internal-Resistance Uncertainty for Integrated Heat Generation in Multilayer Slabs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25621243](https://doi.org/10.5281/zenodo.25621243) · [All versions: 10.5281/zenodo.25621242](https://doi.org/10.5281/zenodo.25621242) · [Zenodo record](https://zenodo.org/records/25621243)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, three-point symmetric design, robustness trade-offs, shared internal-resistance uncertainty

## Abstract

Andrii Siasiev (arXiv:2612.34611v1, 2026) formulated the identifiability and optimal experimental design problem for integrated internal heat generation P in a steady one-dimensional multilayer slab from thickness-averaged temperature observations, establishing a three-point symmetric estimator (Eq. (25)), a globally optimal nominal matched two-experiment design for exactly known resistances (Theorem 3), and guaranteed interval bounds [K₋, K₊] under boundary-resistance errors (Theorem 4), while noting that robust optimality under resistance uncertainty and uncertainty in internal slab resistances remained open. Within the same steady 1D multilayer Fourier model, we establish four results. First, extending Eq. (25), we prove that the worst-case three-point symmetric noise amplification collapses identically to L₃ = 2(2z₂ + S)/((z₂ − z₁)(z₃ − z₂)), whose unique optimum over z_(i) ∈ [z₋, z₊] is the geometric-mean interior point z_2^* = (√(pq)-S)/2 (p = 2z₋ + S, q = 2z₊ + S) with L_3^* = 8/(√(q)-√(p))^2, reducing amplification by 6.55% relative to the midpoint on Siasiev’s benchmark. Second, under the joint robustness criterion (K₋, K₊/K₋), we show that Siasiev’s nominal matched optimum is not robustly optimal: at ε = 2%, lowering z_(R, 1) by 1/200 strictly improves both K₋ (0.419420 → 0.421507) and K₊/K₋ (1.058266 → 1.058252), while the opposite-corner design maximizes K₋(ε) at every ε at the cost of a wider unmatched interval at small ε (K₊/K₋ ≈ 1.1784 vs. 1 at ε = 0). Third, we prove that K₋(ε) vanishes for the opposite-corner design at the slab-independent threshold ε_(crit)^(cor) = (z₊ − z₋)/(z₊ + z₋) = 19/21 ≈ 0.9048, compared with ε_(crit)^(nom) ≈ 0.7004 for the nominal matched design. Fourth, extending Theorem 4 to shared ±2% uncertainty in internal parameters (A, S) at Siasiev’s benchmark, an exact monotonicity argument yields the coupled bounds K₋ = 434012924323/1045625665000 ≈ 0.415075 and K₊ = 1436888748669/3205536005000 ≈ 0.448252, cutting interval width by 62.40% relative to an uncoupled treatment.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_three-point-symmetric-design-robustness-trade.pdf](Jung_2026_three-point-symmetric-design-robustness-trade.pdf) | 126,119 | `911627e647a2173915314ca2fa80c1a7b569402f9dff7281ae039a9f2682d278` | [Zenodo](https://zenodo.org/records/25621243/files/Jung_2026_three-point-symmetric-design-robustness-trade.pdf?download=1) |
| three-point-symmetric-design-robustness-trade-reproduction-1.0.0.zip | 179,952 | `e8bdf1f93f8b42f74c150d79ab796f35b2462d149deca88c7e32adf72bb776fb` | [Zenodo](https://zenodo.org/records/25621243/files/three-point-symmetric-design-robustness-trade-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `HeatSlabDesign.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_heat_slab_design.out`, `check_independent_heat_slab_design.py`, `heat_slab_design_checks.out`, `heat_slab_design_checks.py`, `heat_slab_design_replay.out`, `heat_slab_design_replay.py` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `HeatSlabDesign.lean`: `'HeatSlabDesign.thm3c_2layer_symmetry_witness' does not depend on any axioms`
- `check_independent_heat_slab_design.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `heat_slab_design_checks.py` (-ISB, -ISBO): `VALUE_SUMMARY=16/16_GATES_PASS`
- `heat_slab_design_replay.py` (-ISB, -ISBO): `CANONICAL_DIGEST: 7a7c041b7b6e5686e1ea13dcb64b9b644d7bf4822e220b05070bc9d4b00cbb81`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621243](https://doi.org/10.5281/zenodo.25621243) |

## Cite

```bibtex
@misc{jung25621242,
  author = {Jung, Henry Chan},
  title = {Three-Point Symmetric Design, Robustness Trade-Offs, and Shared Internal-Resistance Uncertainty for Integrated Heat Generation in Multilayer Slabs},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25621243}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
