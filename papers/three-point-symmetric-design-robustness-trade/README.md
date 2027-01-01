# Three-Point Symmetric Design, Robustness Trade-Offs, and Shared Internal-Resistance Uncertainty for Integrated Heat Generation in Multilayer Slabs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25800932](https://doi.org/10.5281/zenodo.25800932) · [All versions: 10.5281/zenodo.25621242](https://doi.org/10.5281/zenodo.25621242) · [Zenodo record](https://zenodo.org/records/25800932)

**Keywords:** inverse heat conduction, multilayer slab, optimal experimental design, robust identifiability, internal thermal resistance, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Andrii Siasiev (arXiv:2612.34611v1, 2026) formulated the identifiability and optimal experimental design problem for integrated internal heat generation P in a steady one-dimensional multilayer slab from thickness-averaged temperature observations, establishing a three-point symmetric estimator (Eq. (25)), a globally optimal nominal matched two-experiment design for exactly known resistances (Theorem 3), and guaranteed interval bounds [K₋, K₊] under boundary-resistance errors (Theorem 4), while noting that robust optimality under resistance uncertainty and uncertainty in internal slab resistances remained open. Within the same steady 1D multilayer Fourier model, we establish four results. First, extending Eq. (25), we prove that the worst-case three-point symmetric noise amplification collapses identically to L₃ = 2(2z₂ + S)/((z₂ − z₁)(z₃ − z₂)), whose unique optimum over z_(i) ∈ [z₋, z₊] is the geometric-mean interior point z_2^* = (√(pq)-S)/2 (p = 2z₋ + S, q = 2z₊ + S) with L_3^* = 8/(√(q)-√(p))^2, reducing amplification by 6.55% relative to the midpoint on Siasiev’s benchmark. Second, under the joint robustness criterion (K₋, K₊/K₋), we show that Siasiev’s nominal matched optimum is not robustly optimal: at ε = 2%, lowering z_(R, 1) by 1/200 strictly improves both K₋ (0.419420 → 0.421507) and K₊/K₋ (1.058266 → 1.058252), while the opposite-corner design maximizes K₋(ε) at every ε at the cost of a wider unmatched interval at small ε (K₊/K₋ ≈ 1.1784 vs. 1 at ε = 0, with the ratio crossover in (0.247, 0.248)). Third, we prove that K₋(ε) vanishes for the opposite-corner design at the slab-independent threshold ε_(crit)^(cor) = (z₊ − z₋)/(z₊ + z₋) = 19/21 ≈ 0.9048—which therefore bounds guaranteed identifiability for every two-experiment design in [z₋, z₊]⁴—compared with ε_(crit)^(nom) ≈ 0.7004 for the nominal matched design. Fourth, extending Theorem 4 to shared ±2% uncertainty in internal parameters (A, S) at Siasiev’s benchmark, an exact monotonicity argument yields the coupled bounds K₋ = 434012924323/1045625665000 ≈ 0.415075 and K₊ = 1436888748669/3205536005000 ≈ 0.448252, cutting interval width by 61.70% relative to the admissible uncoupled comparator over μ ∈ [0, min (S₁, S₂)].

Open question. Three concrete questions remain open within the steady 1D multilayer model: (i) characterizing the exact Pareto frontier of (K₋(𝒟, ε), K₊(𝒟, ε)/K₋(𝒟, ε)) over [z₋, z₊]⁴ for general ε > 0 and (A, S); (ii) extending the coupled internal-resistance monotonicity analysis of Proposition (in the paper) from the benchmark box to a general analytical criterion across arbitrary slab parameter boxes and layer-level conductivity errors; and (iii) comparing optimal three-point symmetric designs against …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_three-point-symmetric-design-robustness-trade.pdf |  | `ce53c861c733320737fd0eba37488a26ec4b0eaba49385731dd46baf4f79564f` | [Zenodo](https://zenodo.org/records/25800932/files/Jung_2026_three-point-symmetric-design-robustness-trade.pdf?download=1) |
| three-point-symmetric-design-robustness-trade-reproduction-1.0.2.zip |  | `cf157fa518803fed5a4d8c259312649440af16216a119a939f2096cf7f51c0a3` | [Zenodo](https://zenodo.org/records/25800932/files/three-point-symmetric-design-robustness-trade-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `HeatSlabDesign.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_heat_slab_design.out`, `check_independent_heat_slab_design.py`, `heat_slab_design_checks.out`, `heat_slab_design_checks.py`, `heat_slab_design_replay.out`, `heat_slab_design_replay.py` …). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `HeatSlabDesign.lean`: `'HeatSlabDesign.thm3c_2layer_symmetry_witness' does not depend on any axioms`
- `check_independent_heat_slab_design.py` (-ISB, -ISBO): `ALL CHECKS PASS`
- `heat_slab_design_checks.py` (-ISB, -ISBO): `VALUE_SUMMARY=20/20_GATES_PASS`
- `heat_slab_design_replay.py` (-ISB, -ISBO): `CANONICAL_DIGEST: 7a7c041b7b6e5686e1ea13dcb64b9b644d7bf4822e220b05070bc9d4b00cbb81`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25800932](https://doi.org/10.5281/zenodo.25800932) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25653391](https://doi.org/10.5281/zenodo.25653391) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25621243](https://doi.org/10.5281/zenodo.25621243) |

## Cite

```bibtex
@misc{jung25621242,
  author = {Jung, Henry Chan},
  title = {Three-Point Symmetric Design, Robustness Trade-Offs, and Shared Internal-Resistance Uncertainty for Integrated Heat Generation in Multilayer Slabs},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25800932}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
