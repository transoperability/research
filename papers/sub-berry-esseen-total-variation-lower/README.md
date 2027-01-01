# Sub-Berry–Esseen Total-Variation Lower Bounds for Negatively Dependent Network Subsamples

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25844315](https://doi.org/10.5281/zenodo.25844315) · [All versions: 10.5281/zenodo.25844314](https://doi.org/10.5281/zenodo.25844314) · [Zenodo record](https://zenodo.org/records/25844315)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, network dependence, subsample asymptotic independence, total variation, spatial autoregressive model, exact rational verification

## Abstract

We sharpen four finite-sample bounds in the network subsample asymptotic-independence framework of Lunde (arXiv:2612.49079v1, December 30, 2026). Throughout, total variation uses the standard probability convention TV(P,Q)=_A|P(A)-Q(A)|=(1)/(2)|P-Q|_1. First, for bounded negatively dependent exchangeable models with |X_(i)| ≤ M (M > 0) and κ_(ψ) = (N − 1)Cov(X₁, X₂) < 0, truncating S_n = (1)/(n)(∑_i=1^n X_i)^2 at R = 2M²ln (8M²/Δ) yields a universal lower bound TV(P_n,Q) ≥ (|_ψ|)/(4M^2(8M^2/Δ))·(n-1)/(N-1) for all 2 ≤ n ≤ N without requiring n ≥ AN^(2/3). At maximal admissible |κ_(ψ)| = M², this improves upon the Ω(1/N) baseline by strictly more than 7× (exact 7.39×) at (N, n) = (10⁴, 100), 41× (exact 49.14×) at (10⁴, 500), and 71× (exact 74.71×) at (10⁵, 1000). Second, strictly for the complete-graph Gaussian spatial autoregressive (SAR) model with γ ∈ (0, 1) and equicorrelation covariance, we derive the exact covariance parameters, ρ_(N), and a zero-hidden-constant two-sided KL sandwich. Third, optimal slack tuning δ = r/(1 + r) with r = (2B/A)^(1/3) and one-sided Cantelli tightening strictly sharpen the two-term concentration-plus-Markov bound. Fourth, an inductive zero-sum identity certifies single-realization non-identifiability of κ, and an exact rational residual proves that the finite-sample t-statistic variance ratio strictly exceeds 1+(n)/(N)r. A standalone pure-integer Python verifier checks every exact witness, rational sandwich, and negative control deterministically.

Open question. Open: (1) Can a smooth bounded test function remove the ln (N/n) factor in Theorem (in the paper) to reach Ω(n/N) across 2 ≤ n ≪ N^(2/3) without stability assumptions? (2) Can Theorem (in the paper)’s exact KL sandwich be extended beyond complete-graph Gaussian SAR to sparse graphs, stochastic block models, and general graphons? (3) Under positive dependence (κ_(ψ) > 0), what minimal dependent-law tail condition replaces stability?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sub-berry-esseen-total-variation-lower-reproduction-1.0.0.zip |  | `de859f88ae26bac33ac867b52e95a93592e13fd2ea5ba8f10d5694d833ea6dc7` | [Zenodo](https://zenodo.org/records/25844315/files/sub-berry-esseen-total-variation-lower-reproduction-1.0.0.zip?download=1) |
| Jung_2026_sub-berry-esseen-total-variation-lower.pdf |  | `47ec25654f6058525eda646ec9a5c4cf8cf5b90659b408c84edcba01b8d30366` | [Zenodo](https://zenodo.org/records/25844315/files/Jung_2026_sub-berry-esseen-total-variation-lower.pdf?download=1) |

## Machine check before release

- `verify_lunde_2612_49079_network_subsample.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_ALPHA_PKG_391`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25844315](https://doi.org/10.5281/zenodo.25844315) |

## Cite

```bibtex
@misc{jung25844314,
  author = {Jung, Henry Chan},
  title = {Sub-Berry–Esseen Total-Variation Lower Bounds for Negatively Dependent Network Subsamples},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25844315}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
