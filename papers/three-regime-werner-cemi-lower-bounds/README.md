# Three-Regime Conditional Entanglement Bounds on Werner and Isotropic States

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25835160](https://doi.org/10.5281/zenodo.25835160) · [All versions: 10.5281/zenodo.25820465](https://doi.org/10.5281/zenodo.25820465) · [Zenodo record](https://zenodo.org/records/25835160)

**Keywords:** conditional entanglement of mutual information, Werner states, isotropic states, two-copy norm, parallel repetition, Brauer algebra, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish four exact variational and structural results extending Dong Yang’s proof of dimension-independent faithfulness for Conditional Entanglement of Mutual Information (CEMI) (arXiv:2612.41308v1 [quant-ph], 24 December 2026), revising and strengthening. First, via a convexity-and-twirl lemma (), we prove that the exact supremum of Yang’s Theorem 4.1 over all positive operators X > 0 on d-dimensional Werner states W_(p) equals Nilsson’s three-regime rate function L_(d)(p) = J_(d)(p). Transferring L_(d)(p) to CEMI gives exact E_(I)(W_(p)) = L_(d)(p) on [p_(d), 1] (Yang Theorem 5.1) and L_d(p) ≤ E_I(W_p) ≤ (1)/(2)D_bin(p q_d) on (1/2, p_(d)), strictly improving Yang’s (5.2) lower bound everywhere on (1/2, p_(d)), doubling it throughout Regime I (p ∈ (1/2, (d+2)/(2d)]), establishing the non-commuting fixed-d lower bound liminf_(x ↓ 0)E_(I)(W_(1/2 + x))/T_(sep)(W_(1/2 + x))² ≥ 2/ln 2 versus Yang’s d → ∞-first limit 1/ln 2, and doubling the resulting finite-d lower bound on E_(I)(W_(p))/E_(sq)(W_(p)) via Christandl, Schuch, and Winter. Second, for isotropic states ρ_(F) (not treated in), we prove the exact single-branch two-copy norm g((I-_d)+z_d) = 1 - (1)/(d) + (z)/(d) (d ≥ 2, z ≥ 1), showing that D_(bin)(F‖1/d) is the exact Theorem 4.1 optimum and giving D_bin(F 1/d) ≤ E_I(_F) ≤ min(1)/(2)D_bin(F 1/d^2), E_F(_F) with liminf_x 0 E_I(_1/d+x)/x^2 ≥ (d^2)/(2(d-1) 2) > (2)/(2) for d ≥ 3. Third, we derive tight two-branch parallel-repetition exponents doubling Yang’s Theorem 7.2 whenever g(M) = h(M) and connecting the swap-test rate function L_(d)(t) = J_(d)(t) to CEMI repetition bounds on t ∈ (1/2, p_(d)). Fourth, defining the real-symmetric PSD benchmark g_(ℝ)(X) alongside the complex norm g_(ℂ)(X) = g(X), we determine g_(ℝ)(X) for O(d) ⊗ O(d)-invariant Brauer operators X = x₀Φ_(d) + x₋P₋ + P₊^(⟂) (d ≥ 3) with x₀ > 1, 2(x₀ − 1) ≤ d(x₋ − 1), and prove g_(ℂ)(X) > g_(ℝ)(X) whenever in addition ((1+x_-)/(2)+(x_0-1)/(d))^2 > (1)/(d^2)Tr(X^2). Aside from the rate function J_(d) of, no prior derivation of the CEMI transfer, twirl optimality, isotropic two-copy norm, or conditional Brauer separation was found in a limited search of OpenAlex, Zenodo, and certXiv. All rational regime tables (d = 2, …, 12), sample Regime II inequalities, 220-point isotropic dominance identities, sample repetition crossovers, and exact ℤ[i] Brauer witnesses are certified by a standalone pure-integer Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_three-regime-werner-cemi-lower-bounds.pdf |  | `b68e58b5fd28a98fa81cd51f32938c31148c23bb463a4195a56c0d9803eee845` | [Zenodo](https://zenodo.org/records/25835160/files/Jung_2026_three-regime-werner-cemi-lower-bounds.pdf?download=1) |
| three-regime-werner-cemi-lower-bounds-reproduction-1.0.2.zip |  | `81962081f6248efd496657179a6c153d838fc6e0d570d4825eeb4e602bec1b37` | [Zenodo](https://zenodo.org/records/25835160/files/three-regime-werner-cemi-lower-bounds-reproduction-1.0.2.zip?download=1) |

## Machine check before release

- `verify_cemi_werner_brauer.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25835160](https://doi.org/10.5281/zenodo.25835160) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25832284](https://doi.org/10.5281/zenodo.25832284) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25820466](https://doi.org/10.5281/zenodo.25820466) |

## Cite

```bibtex
@misc{jung25820465,
  author = {Jung, Henry Chan},
  title = {Three-Regime Conditional Entanglement Bounds on Werner and Isotropic States},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25835160}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
