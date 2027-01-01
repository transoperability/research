# Constants a Learning Model Must Report: When They Can and Cannot Be Recovered from Behaviour

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-29 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25727367](https://doi.org/10.5281/zenodo.25727367) · [All versions: 10.5281/zenodo.25524432](https://doi.org/10.5281/zenodo.25524432) · [Zenodo record](https://zenodo.org/records/25727367)

**Keywords:** structural identifiability, reinforcement learning, power-law forgetting, selective attention gate, loss aversion, behavioral separation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When a computational model of reinforcement learning or risky choice is fitted to behavioral data, not all constants play the same structural role: some are absorbed by rescaling other parameters, whereas others alter trajectories, stability, or model discrimination and must therefore be reported to make the published fit reproducible. Motivated by the multi-attribute attention-control reinforcement learning model of Jung, Jeong, and Kralik (2019), whose published parameter table reports the four fitted parameters (α_(c), μ, β, γ) while leaving the reward normalizing constant N, the initial action values Q_(k, i)(0), and the angular attention threshold Θ_(threshold) numerically unspecified in the text, we prove four general exact results. First, in dimensionless coordinates q = Q/N, the unchosen update carries the effective coefficient κ = α_(c)N^(μ − 1): when μ = 1, N is structurally non-identifiable from choice probabilities (absorbed into βN, and common per-attribute initial shifts cancel in the softmax), whereas whenever μ ≠ 1—including all three empirical conditions (μ ∈ {2.82, 2.05, 2.51})—N strictly alters single-step dynamics and, once α_(c) and (κ, μ) are identified, is uniquely recovered by N = (κ/α_(c))^(1/(μ − 1)) (). Second, for μ > 1 starting from normalized value q₀ = 1, unchosen values remain nonnegative on the first step and [0, 1] is forward-invariant if and only if α_(c)N^(μ − 1) ≤ 1, while order preservation on [0, 1] requires the stricter bound α_(c)μN^(μ − 1) ≤ 1 (); for the published Condition 2 fit (α_(c) = 0.90, μ = 2.05), the nonnegativity ceiling N_(max) ∈ (1.1055, 1.1056) leaves a margin of only 10.55% above N = 1, whereas the order-preservation ceiling N_(mono) ∈ (0.5580, 0.5581) is already violated at N = 1 (as in all three conditions). Third, for every attribute dimension K ≥ 2, the global winner-take-all selective-attention gate θ_(k) < Θ_(threshold) is single-valued on ℝ_(≥ 0)^(K) {0} if and only if Θ_(threshold) ≤ π/4, because the two-axis bisector e₁ + e₂ yields cos²θ₁ = cos²θ₂ = 1/2 (). Fourth, for binary mixed-gamble discrimination between expected-value and loss-averse choice models at integer loss L and effective loss-aversion ratio λ_(eff) ≥ 1, the exact number of separating integer gains is max (0, ⌈λ_(eff)L⌉ − L − 1), yielding 0 at λ_(eff) = 1,124 gains for piecewise-linear value (α = 1, λ = 9/4) at L = 100, and for Tversky–Kahneman (1992) median parameters (α = β = 0.88, λ = 2.25), 151 gains under equal decision weights (λ_(eff) = 2.25^(1/0.88) ≈ 2.513) and 174 gains under median cumulative-prospect-theory probability weights (γ = 0.61, δ = 0.69) (). All finite witnesses, empirical brackets, and 1,200 grid checks are certified by a standalone exact rational verifier.

Open question. Open: Given only finite noisy choice sequences of length T from the softmax model (in the paper)– (in the paper) with unknown (α_(c), μ, β, γ, N, Q(0), Θ_(threshold)), what is the exact finite-sample Cramér–Rao variance lower bound for recovering N as μ → 1, and what minimum trial count T(μ, β, δ) separates N from (α_(c), β) at a prescribed confidence level? Start here: The smallest concrete open case is a two-option, single-attribute Bernoulli-reward task with x₁ = 1, x₂ = 1/2, α_(c) = 1/4, β = 10, μ ∈ {11/10, 2}, and N ∈ {1, 2}, computing the exact Kullback–Leibler divergence between choice-sequence …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| constants-learning-model-must-report-when-reproduction-1.0.1.zip |  | `f7643242b52eeecb400d1d2d37a5b30594fc50ac2d4cdaeafa12c1c5ea02ded2` | [Zenodo](https://zenodo.org/records/25727367/files/constants-learning-model-must-report-when-reproduction-1.0.1.zip?download=1) |
| Jung_2026_constants-learning-model-must-report-when.pdf |  | `6a03a7c2ef6efd33386b1409a1c4f51b55e272c4a4df6ea53859aa6431e58a59` | [Zenodo](https://zenodo.org/records/25727367/files/Jung_2026_constants-learning-model-must-report-when.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `raw`, `verify_model_constants.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_model_constants.py` (-ISB, -ISBO): `SUITE5_SEPARATION: L=100 counts=[0, 24, 49, 99, 124, 199] tk92_eq=151 tk92_full=174 grid_pairs=1200`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25727367](https://doi.org/10.5281/zenodo.25727367) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25524433](https://doi.org/10.5281/zenodo.25524433) |

## Cite

```bibtex
@misc{jung25524432,
  author = {Jung, Henry Chan},
  title = {Constants a Learning Model Must Report: When They Can and Cannot Be Recovered from Behaviour},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25727367}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
