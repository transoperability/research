# Exact Threshold Dichotomy alpha* = 0 for the Shifted Scaled Peak Variance Family

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25489155](https://doi.org/10.5281/zenodo.25489155) · [All versions: 10.5281/zenodo.25473974](https://doi.org/10.5281/zenodo.25473974) · [Zenodo record](https://zenodo.org/records/25489155)

**Keywords:** moment problem, asymmetric support, even moments, harmonic boundary, peak scaling, threshold dichotomy, monotonicity, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For every real parameter m ≥ 2, let θ_(m)^(*) ∈ (0, 1) denote the unique positive root of the critical equation F(m, θ):= mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0, which governs the exact peak location of the universal Phase I even-moment gap shape at m = 2k − 1 (k ≥ 2). Building on the global strict monotonicity of c(m):= m(θ_(m)^(*))² and the non-monotonicity of d₁(m):= (m + 1)(θ_(m)^(*))², we consider the one-parameter shifted family d_(α)(m):= (m + α)(θ_(m)^(*))² = (1 + α/m)c(m) for all α ∈ ℝ. We prove an exact threshold dichotomy at α^(*) = 0: (i) for every α ≤ 0, d_(α)(m) is globally strictly increasing on [2, ∞) toward 1; (ii) for every α > 0, d_(α)(m) is not globally monotone—it exceeds 1 for all sufficiently large m and attains a finite maximum strictly above 1 before descending back to 1. Exact differentiation gives d_(α)^(′)(m) = 0 ⇔ α = A(m):= m²c^(′)(m)/(c(m) − mc^(′)(m)), with leading asymptotic A(m) ∼ e^-1/22m^2 e^-√(m) → 0^+ as m → ∞. All algebraic identities, monotonicity chains for α ∈ {−1/2, 0}, non-monotonicity witnesses for α ∈ {1, 1/2, 1/10}, and Taylor asymptotic-dominance margins are certified over ℚ with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-threshold-dichotomy-alpha-0-shifted.pdf |  | `4ada307f5c8e726bf202d36e8d4d96044fc66dce012d9c0292c42e9d5d81fa4e` | [Zenodo](https://zenodo.org/records/25489155/files/Jung_2026_exact-threshold-dichotomy-alpha-0-shifted.pdf?download=1) |
| exact-threshold-dichotomy-alpha-0-shifted-reproduction-1.0.1.zip |  | `eaaa280b3df370e944fef3131d8c94587d8212921f5122e040a8b903708ddaea` | [Zenodo](https://zenodo.org/records/25489155/files/exact-threshold-dichotomy-alpha-0-shifted-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_alpha_threshold_dichotomy.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_alpha_threshold_dichotomy.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25489155](https://doi.org/10.5281/zenodo.25489155) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25473975](https://doi.org/10.5281/zenodo.25473975) |

## Cite

```bibtex
@misc{jung25473974,
  author = {Jung, Henry Chan},
  title = {Exact Threshold Dichotomy alpha* = 0 for the Shifted Scaled Peak Variance Family},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25489155}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
