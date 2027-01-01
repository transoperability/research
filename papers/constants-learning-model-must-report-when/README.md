# Constants a Learning Model Must Report: When They Can and Cannot Be Recovered from Behaviour

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25524433](https://doi.org/10.5281/zenodo.25524433) · [All versions: 10.5281/zenodo.25524432](https://doi.org/10.5281/zenodo.25524432) · [Zenodo record](https://zenodo.org/records/25524433)

**Keywords:** structural identifiability, reinforcement learning, power-law forgetting, selective attention gate, loss aversion, behavioral separation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When a computational model of reinforcement learning or risky choice is fitted to behavioral data, not all constants play the same structural role: some are absorbed by rescaling other parameters, whereas others alter trajectories, stability, or model discrimination and must therefore be reported to make the published fit reproducible. Motivated by the multi-attribute attention-control reinforcement learning model of Jung, Jeong, and Kralik (2019), whose published parameter table reports the four fitted parameters (α_(c), μ, β, γ) while leaving the reward normalizing constant N, the initial action values Q_(k, i)(0), and the angular attention threshold Θ_(threshold) numerically unspecified in the text, we prove four general exact results. First, in dimensionless coordinates q = Q/N, the unchosen update carries the effective coefficient κ = α_(c)N^(μ − 1): when μ = 1, N is structurally non-identifiable from choice probabilities (absorbed into βN), whereas whenever μ ≠ 1—including all three empirical conditions (μ ∈ {2.82, 2.05, 2.51})—N strictly alters single-step dynamics and is uniquely recoverable from the trajectory (). Second, starting from normalized value q₀ = 1, unchosen values remain nonnegative on the first step and [0, 1] is forward-invariant if and only if α_(c)N^(μ − 1) ≤ 1, while order preservation on [0, 1] requires the stricter bound α_(c)μN^(μ − 1) ≤ 1 (); for the published Condition 2 fit (α_(c) = 0.90, μ = 2.05), this leaves a margin of only 10.6% above N = 1. Third, for every attribute dimension K ≥ 2, the winner-take-all selective-attention gate θ_(k) < Θ_(threshold) is single-valued on ℝ_(≥ 0)^(K) {0} if and only if Θ_(threshold) ≤ π/4, because the two-axis bisector e₁ + e₂ yields cos²θ₁ = cos²θ₂ = 1/2 (). Fourth, for binary mixed-gamble discrimination between expected-value and loss-averse choice models at integer loss L, the exact number of separating integer gains is max (0, ⌈λL⌉ − L − 1), yielding 124 gains at L = 100, λ = 9/4 and 0 at λ = 1 (). All finite witnesses, empirical brackets, and 1,200 grid checks are certified by a standalone exact rational verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| constants-learning-model-must-report-when-reproduction-1.0.0.zip | 211,452 | `6211f2ec2cf00f21317752c53182c7446cbd116f341f1960ca27d84ac017da7a` | [Zenodo](https://zenodo.org/records/25524433/files/constants-learning-model-must-report-when-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_constants-learning-model-must-report-when.pdf](Jung_2026_constants-learning-model-must-report-when.pdf) | 163,486 | `b1333b5e1376640741f703f95c1f3af110d87c8445e2ba629c0f424a11c315b7` | [Zenodo](https://zenodo.org/records/25524433/files/Jung_2026_constants-learning-model-must-report-when.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `raw`, `verify_model_constants.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_model_constants.py` (-ISB, -ISBO): `SUITE5_SEPARATION: L=100 counts=[0, 24, 49, 99, 124, 199] grid_pairs=1200`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25524433](https://doi.org/10.5281/zenodo.25524433) |

## Cite

```bibtex
@misc{jung25524432,
  author = {Jung, Henry Chan},
  title = {Constants a Learning Model Must Report: When They Can and Cannot Be Recovered from Behaviour},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25524433}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
