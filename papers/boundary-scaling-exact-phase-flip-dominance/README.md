# Boundary scaling and exact phase-flip dominance near the generalized amplitude-damping entanglement-breaking curve

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-18 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25322385](https://doi.org/10.5281/zenodo.25322385) · [All versions: 10.5281/zenodo.25322384](https://doi.org/10.5281/zenodo.25322384) · [Zenodo record](https://zenodo.org/records/25322385)

**Keywords:** generalized amplitude damping, two-way assisted capacity, phase-flip decomposition, entanglement breaking, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior work improved two-way assisted capacity upper bounds at seven discrete generalized amplitude-damping (GAD) parameters by mixing an entanglement-breaking residual with a Pauli component, and proposed—without independent verification—a continuous phase-flip factorization U_(deph)(γ, q) = (1 − γ)[1 − h₂(λ_(Z))] near the entanglement-breaking curve Δ_EB = √(1-γ) - γ√(q(1-q)) = 0. Here we resolve the open boundary-comparison question by proving exact non-asymptotic two-sided bounds on U_(deph) and characterizing the precise regime in which U_(deph) dominates or loses to Pirandola's fixed-damping bound U_(mix) and the Khatri–Sharma–Wilde bounds U_(max)^(GAD) and U_(cov)^(GAD). First, on 0 < Δ_(EB) < 1 − γ, U_(deph) is sandwiched between Δ_(EB)²/(2ln (2)(1 − γ)) and Δ_(EB)²/(2ln (2)(1 − γ − Δ_(EB)²/(1 − γ))), whereas U_(max)^(GAD) satisfies U_max^GAD = (2√(1-γ))/(γ 2)Δ_EB + O(Δ_EB^2). Second, this implies an Θ(1/Δ_(EB)) dominance ratio for fixed γ ∈ (γ_(c), 1) as Δ_(EB) → 0⁺, but a strict reversal U_(max)^(GAD) < U_(deph) whenever Δ_(EB) ≫ (1 − γ)^(3/2) as γ → 1⁻—including the linear-scaling path Δ_(EB) = (1 − γ)/2 left open in. Exact rational interval arithmetic in Python verifies all nine boundary and reversal witnesses, achieving up to 951× certified improvement over U_(⋆) = min {U_(mix), U_(max)^(GAD), U_(cov)^(GAD)}.
Open question. Open questions 1-3 of Section 4: (1) the exact sharp constant replacing 4 in the crossover Delta_EB <~ 4(1-gamma)^{3/2} of Corollary 1 at which U_deph ceases to improve upon U_GADmax; (2) whether a tighter CPTP + PPT decomposition of N_{gamma,q} than the single-parameter phase-flip mixing eliminates the gamma -> 1- reversal where U_GADmax < U_deph; (3) extension of the two-sided enclosure (2) and the 1/Delta_EB boundary scaling to qudit generalized amplitude-damping channels. First challenge: the sharp crossover constant replacing 4 in Delta_EB <~ 4(1-gamma)^{3/2} Start from: evidence/verify.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_boundary-scaling-exact-phase-flip-dominance.pdf](Jung_2026_boundary-scaling-exact-phase-flip-dominance.pdf) | 95,213 | `md5:f7edfdd9a65cd6088ed2e13cad91d3b0` | [Zenodo](https://zenodo.org/records/25322385/files/Jung_2026_boundary-scaling-exact-phase-flip-dominance.pdf?download=1) |
| boundary-scaling-exact-phase-flip-dominance-reproduction-1.0.0.zip | 104,324 | `md5:15df100505da5eddfdb7036963f35bfb` | [Zenodo](https://zenodo.org/records/25322385/files/boundary-scaling-exact-phase-flip-dominance-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-18 | [10.5281/zenodo.25322385](https://doi.org/10.5281/zenodo.25322385) |

## Cite

```bibtex
@misc{jung25322384,
  author = {Jung, Henry Chan},
  title = {Boundary scaling and exact phase-flip dominance near the generalized amplitude-damping entanglement-breaking curve},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25322385}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
