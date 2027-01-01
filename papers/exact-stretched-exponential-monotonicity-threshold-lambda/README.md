# Exact Stretched-Exponential Monotonicity Threshold lambda* = exp(-1/2) for the Scaled Peak Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25677304](https://doi.org/10.5281/zenodo.25677304) · [All versions: 10.5281/zenodo.25469952](https://doi.org/10.5281/zenodo.25469952) · [Zenodo record](https://zenodo.org/records/25677304)

**Keywords:** moment problem, asymmetric support, even moments, harmonic boundary, peak scaling, stretched exponential, threshold dichotomy, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let θ_(m)^(*) ∈ (0, 1) denote the unique positive root of F(m, θ):= mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0 for real m ≥ 2, and let c(m):= m(θ_(m)^(*))² be the scaled peak variance of the universal Phase I even-moment gap shape at m = 2k − 1 (k ≥ 2). Whereas algebraic shifts (1 + α/m)c(m) collapse to the degenerate monotonicity threshold α^(*) = 0, we identify the exact critical gauge φ(m):= √(m) e^-√(m) and study the stretched-exponentially shifted family h_λ(m):= (1 + λ√(m) e^-√(m))c(m) for λ ∈ ℝ. We establish a sharp, nonzero transcendental threshold at λ^(*) = e^(−1/2) ≈ 0.60653: (i) for every λ > e^(−1/2), h_(λ)(m) exceeds 1 for all sufficiently large m, attains a finite maximum strictly above 1, and descends back to 1 from above; (ii) the critical derivative curve L(m):= −c^(′)(m)/(ϕ^(′)(m)c(m) + ϕ(m)c^(′)(m)) converges from above to λ^(*) = e^(−1/2) with exact subleading expansion L(m) = e^-1/2(1 + (2)/(3√(m)) + O(m^-1)). We also classify the general two-parameter family g_β,γ(m):= (1 + β e^-γ√(m))c(m) (β, γ > 0), proving universal overshoot for all γ < 1. All identities, the bracket 6065/10000 < e^(−1/2) < 6066/10000, monotonicity chains at perfect-square nodes m = n² (n = 2, …, 10) for λ ∈ {0, 3/5}, overshoot witnesses for λ ∈ {1, 4/5, 7/10}, and a γ = 1/2 dominance margin are certified over ℚ with zero floating-point arithmetic.

Open question. Global unimodality of L(m) for m > m₀: Prove that D(m) = ϕ^(′)(m)c(m) + ϕ(m)c^(′)(m) vanishes at a unique m₀ ∈ (3, 4) and that L(m) is strictly decreasing on (m₀, ∞) down to e^(−1/2). This would upgrade Theorem (in the paper)(ii) from asymptotic monotonicity to global strict monotonicity on [2, ∞) for all λ ∈ [λ₋, e^(−1/2)], where λ₋:= −min_(m ∈ [2, m₀))c^(′)(m)/D(m) < 0 (numerically λ₋ ≈ −4.69, attained at m = 2, where c'(2) = 2 2 - (5)/(4) and h₋₅^(′)(2) < 0); for λ < λ₋ the function h_(λ) is …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-stretched-exponential-monotonicity-threshold-lambda-reproduction-1.0.2.zip |  | `f313ff101a1866ce8f8f73c30107e33ff3bdb27b2a16696701cf94ec26ac90a6` | [Zenodo](https://zenodo.org/records/25677304/files/exact-stretched-exponential-monotonicity-threshold-lambda-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-stretched-exponential-monotonicity-threshold-lambda.pdf |  | `6d150b0a12cbc73ea9afce5a69909747d8c01a96209b09c200dd3766d85fb12d` | [Zenodo](https://zenodo.org/records/25677304/files/Jung_2026_exact-stretched-exponential-monotonicity-threshold-lambda.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_stretched_exp_threshold.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_stretched_exp_threshold.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677304](https://doi.org/10.5281/zenodo.25677304) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25500276](https://doi.org/10.5281/zenodo.25500276) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469953](https://doi.org/10.5281/zenodo.25469953) |

## Cite

```bibtex
@misc{jung25469952,
  author = {Jung, Henry Chan},
  title = {Exact Stretched-Exponential Monotonicity Threshold lambda* = exp(-1/2) for the Scaled Peak Variance},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677304}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
