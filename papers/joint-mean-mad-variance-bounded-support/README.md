# Joint Mean–MAD–Variance Bounded-Support Risk Envelopes: Exact Feasible Region and Dual Three-Point Extremality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25649018](https://doi.org/10.5281/zenodo.25649018) · [All versions: 10.5281/zenodo.25301385](https://doi.org/10.5281/zenodo.25301385) · [Zenodo record](https://zenodo.org/records/25649018)

**Keywords:** joint mean-MAD-variance envelopes, exact feasible region, three-point extremality, stop-loss and expectile bounds, conditional value-at-risk, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine the exact joint feasible region and, over the class 𝒫_(MMV)([0, 1]; μ, d, σ²) of all probability laws supported on [0, 1] with prescribed mean 𝔼[X] = μ ∈ (0, 1), mean absolute deviation (MAD) d = 𝔼|X − μ|, and variance σ² = 𝔼[(X − μ)²], the sharp stop-loss envelope for σ² ≥ d − μ(1 − μ), together with sharp expectile envelopes and Conditional Value-at-Risk (CVaR) envelopes (β ≥ 1/2) in the variance-constrained regime; for the remaining left-clamped range we indicate the reduction to two-point mean–variance laws. First, we show that (μ, d, σ²) is feasible if and only if 0 < d ≤ 2μ(1 − μ) and σ_(min)²(μ, d) ≤ σ² ≤ d/2, where σ_(min)²(μ, d) = d² for d ≤ m:= min (μ, 1 − μ) and σ_(min)²(μ, d) = m²d/(2m − d) for m < d ≤ 2μ(1 − μ). Second, on [μ, 1), we identify an exact right-tail variance threshold σ_(crit, R)²(μ, d) = d(1 − μ)²/(2(1 − μ) − d): for σ² ≥ σ_(crit, R)²(μ, d), the general MAD stop-loss bound holds unattenuated, whereas for σ² < σ_(crit, R)²(μ, d) (which occurs only when d < 1 − μ), congruent-parabola duality produces three exact regimes—a two-point plateau {a, b}, an interior symmetric-offset three-point tangent law {μ − δ, μ + δ, c}, and a right-boundary three-point law {μ − δ₂, μ + δ₂, 1} (when d > μ and σ² < d − μ(1 − μ) the laws {0, b, c}, {0, b, 1} are expected to take over; no closed formula is stated here). Third, we derive closed-form expectile roots and show that CVaR_max^MMV(β;μ,d,σ^2)=μ+d+(β)/(1-β)(σ^2-d^2) in the central tail regime, strictly improving upon both the Cantelli Mean–Variance bound and the Mean–MAD bound simultaneously.

Open question. The exact joint feasible region of (μ, d, σ²) on [0, 1] (Theorem (in the paper)); the dual MAD range for fixed variance (Remark (in the paper)); the sharp stop-loss envelope for σ² ≥ d − μ(1 − μ) with corrected vertex and derivative checks (Theorem (in the paper)); and the sharp expectile and three-regime CVaR envelopes for β ≥ 1/2 under the hypotheses of Theorem (in the paper)(2) (σ² ≥ d − μ(1 − μ)), including the x = 0 branch when d > μ; the left-clamped range below that threshold remains …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| joint-mean-mad-variance-bounded-support-reproduction-1.0.3.zip | 122,476 | `ea1cf926aa0a6871faa93d48e00fc506ff3202f70d53878adc1ce8e383d8a76c` | [Zenodo](https://zenodo.org/records/25649018/files/joint-mean-mad-variance-bounded-support-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_joint-mean-mad-variance-bounded-support.pdf](Jung_2026_joint-mean-mad-variance-bounded-support.pdf) | 108,130 | `dfca78a90e43407bdd77ecfc80a68ec46cfb9dfa43e2a99f4679719b5b71901d` | [Zenodo](https://zenodo.org/records/25649018/files/Jung_2026_joint-mean-mad-variance-bounded-support.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED thm2_lam_mu=4/325 thm2_slope1=96/169 thm3_cvar0=1/2 divs=0 floats=0 asserts=0 evals=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25649018](https://doi.org/10.5281/zenodo.25649018) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552658](https://doi.org/10.5281/zenodo.25552658) |
| 1.0.1 | 2026-12-18 | [10.5281/zenodo.25322475](https://doi.org/10.5281/zenodo.25322475) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25301386](https://doi.org/10.5281/zenodo.25301386) |

## Cite

```bibtex
@misc{jung25301385,
  author = {Jung, Henry Chan},
  title = {Joint Mean–MAD–Variance Bounded-Support Risk Envelopes: Exact Feasible Region and Dual Three-Point Extremality},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25649018}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
