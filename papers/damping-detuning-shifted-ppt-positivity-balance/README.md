# Damping detuning, shifted PPT-positivity balance, and hybrid dominance in generalized amplitude-damping capacity bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25311842](https://doi.org/10.5281/zenodo.25311842) · [All versions: 10.5281/zenodo.25311841](https://doi.org/10.5281/zenodo.25311841) · [Zenodo record](https://zenodo.org/records/25311842)

**Keywords:** generalized amplitude damping, two-way assisted capacity, damping detuning, shifted balance line, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When decomposing a qubit generalized amplitude-damping (GAD) channel 𝒢_(γ, q) into an ordinary amplitude-damping component 𝒜_(γ₁), a Pauli channel 𝒫, and an entanglement-breaking (EB) channel ℰ to bound its two-way assisted capacities (Q₂ = D₂ ≤ P₂ = K₂), why is fixed damping γ₁ = γ suboptimal, and how does 𝒜_(γ₁) interact with 𝒫 across the full (γ, q) plane? Extending the Choi-polytope converse of doi:10.5281/zenodo.24736977 (v1.0.1: doi:10.5281/zenodo.24980961), we answer both questions with three exact structural results. First, in the Pauli-free regime (w_(P) = 0), we prove a universal damping-detuning theorem: for every γ ∈ (γ_(c), 1) with γ_c = 2(√(2)-1) and every 0 < q < r_(c)(γ), Pirandola’s fixed-damping choice γ₁ = γ is never locally optimal—detuning γ₁ < γ strictly beats U_(mix)(γ, q) everywhere in the high-damping regime, certified by exact rational witnesses at (17/20, 1/4), (6/7, 1/4), (9/10, 1/10), and (23/25, 1/10). Second, we prove a generalized shifted balance-line theorem for arbitrary w₁ ≥ 0: the residual Choi diagonal differences satisfy a_(r) − c_(r) = d_(r) − b_(r) = 1 − γ − w₁(1 − γ₁) − (p − t), so bit-flip dilution up to p − t = 1 − γ − w₁(1 − γ₁) keeps c_* = √(a_r d_r) constant while strictly decreasing U_(cvx). Third, we prove hybrid dominance above the pure-Pauli threshold γ_(𝒫)(q): at (γ, q) ∈ {(7/10, 3/20), (18/25, 3/20), (3/4, 1/5)}, where w₁ = 0 mixtures exist, hybrid (w₁ > 0, w_(P) > 0) mixtures strictly beat both every w₁ = 0 mixture (certified by an adaptive 2D rational box cover) and all three published benchmarks U_(⋆)(γ, q) = min {U_(mix), U_(max)^(GAD), U_(cov)^(GAD)}, achieving a > 2× reduction over w₁ = 0 at (7/10, 3/20) (0.122706 vs. > 0.27 bits/use). All inequalities and witnesses are verified by a pure-stdlib exact rational interval-arithmetic program with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_damping-detuning-shifted-ppt-positivity-balance.pdf](Jung_2026_damping-detuning-shifted-ppt-positivity-balance.pdf) | 100,702 | `c6b43beaeff900a33178b9ab2f6b933a54966885bd85d24bdc905a2fcb038f12` | [Zenodo](https://zenodo.org/records/25311842/files/Jung_2026_damping-detuning-shifted-ppt-positivity-balance.pdf?download=1) |
| damping-detuning-shifted-ppt-positivity-balance-reproduction-1.0.0.zip | 111,921 | `77e17639d8317127705ef9c5b75838aa50a2a324893ecfde9d8d2d55bcbb2f1e` | [Zenodo](https://zenodo.org/records/25311842/files/damping-detuning-shifted-ppt-positivity-balance-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFY_REPORT_SHA256=752fa863ab15d1c1663e10a2f3e7d6a8d6662d4e574e7f806cc1eda9fcf9d1e2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25311842](https://doi.org/10.5281/zenodo.25311842) |

## Cite

```bibtex
@misc{jung25311841,
  author = {Jung, Henry Chan},
  title = {Damping detuning, shifted PPT-positivity balance, and hybrid dominance in generalized amplitude-damping capacity bounds},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25311842}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
