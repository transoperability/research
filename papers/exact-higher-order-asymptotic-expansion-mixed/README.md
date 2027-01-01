# Exact Higher-Order Asymptotic Expansion of the Mixed-Regime Boundary-Locking Exponent Gap

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25810512](https://doi.org/10.5281/zenodo.25810512) · [All versions: 10.5281/zenodo.25474559](https://doi.org/10.5281/zenodo.25474559) · [Zenodo record](https://zenodo.org/records/25810512)

**Keywords:** stretched-exponential scaling, boundary-locking exponents, higher-order asymptotics, formal power series, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the stretched-exponential peak variance family g_β,γ(m) = (1 + β e^-γ√(m))c(m) on [m₀, ∞) (m₀ ≥ 2), where c(m) = mθ_(*)(m)² is defined implicitly by f_(m)(θ) = mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0, earlier work established the universal leading decay Δγ(m₀) = γ_(mono)(m₀) − γ_(over)(m₀) = −1/m₀ + O(m₀^(−3/2)) and the sign reversal at m_(cross) ≈ 34.324851. Here we derive the complete all-order logarithmic defect expansion directly from f_(m)(θ) = 0 and determine the next exact coefficients of the rescaled gap m₀Δγ(m₀). Writing s = √(m_0), we prove that (1 - c(m)) = s - s - (1)/(2) + ∑_k=1^∞ b_k s^-k + E(s) with exact closed-form coefficients b_(k) = (−1)^(k − 1)/k − 1/(k + 2) and exponentially small remainder E(s) = (1)/(2)e^-1/2s^2 e^-s(1 + (2)/(3s) + O(s^-2)) = (s^2 e^-s) (correcting the earlier O(se^(−s)) bound on E(s)), yielding b₁ = 2/3, b₂ = −3/4, b₃ = 2/15, and b₄ = −5/12 (and hence a₁ = 2/3, a₂ = −19/36). Setting h(s) = −δ^(′)(s)/δ(s), formal power-series division of Δγ(s²) = −h^(′)(s)/h(s) + O(se^(−s)) gives m₀Δγ(m₀) = −1 + (2b₁ − 1)s⁻¹ + (6b₂ + 3b₁ − 1)s⁻² + O(s⁻³). Thus c₃ = 1/3 (independent of b₂ and b₃) and c₄ = −7/2. Moreover, setting u = 1/s, the formal series of m₀Δγ(m₀) equals H^(′)(u)/H(u) for the closed-form generating function H(u) = −2ln (1 − u)/u − 1/(1 − u) − u/(1 + u), yielding c₅ = −163/45 and c₆ = −157/18, with c_(k) < 0 for every k ≥ 4. All algebraic identities, series quotients, cancellation checks, and generating-function coefficients are certified in pure exact rational arithmetic, and convergence is confirmed against 250-digit analytic derivatives through s = 400 (m₀ = 160,000).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-higher-order-asymptotic-expansion-mixed.pdf |  | `94cd7773ae06fd95ba10062f381828662091df4d73cac16f88776705e60aa68c` | [Zenodo](https://zenodo.org/records/25810512/files/Jung_2026_exact-higher-order-asymptotic-expansion-mixed.pdf?download=1) |
| exact-higher-order-asymptotic-expansion-mixed-reproduction-1.0.2.zip |  | `46f76484121ebb6dd3a2ce91aeef877facf388eed5ec441162e3ed98f25a79e9` | [Zenodo](https://zenodo.org/records/25810512/files/exact-higher-order-asymptotic-expansion-mixed-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_higher_order_gap.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_higher_order_gap.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25810512](https://doi.org/10.5281/zenodo.25810512) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25802582](https://doi.org/10.5281/zenodo.25802582) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25474560](https://doi.org/10.5281/zenodo.25474560) |

## Cite

```bibtex
@misc{jung25474559,
  author = {Jung, Henry Chan},
  title = {Exact Higher-Order Asymptotic Expansion of the Mixed-Regime Boundary-Locking Exponent Gap},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25810512}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
