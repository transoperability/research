# An Exact Logarithmic-Derivative Identity Linking Monotonicity and Overshooting Boundary-Locking Exponents

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25648814](https://doi.org/10.5281/zenodo.25648814) · [All versions: 10.5281/zenodo.25478298](https://doi.org/10.5281/zenodo.25478298) · [Zenodo record](https://zenodo.org/records/25648814)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact logarithmic-derivative identity linking monotonicity, overshooting boundary-locking exponents, stretched-exponential scaling, boundary-locking exponents

## Abstract

Earlier papers in this series studied the overshooting and monotonicity boundary-locking exponents γ_(over)(m₀) and γ_(mono)(m₀) of the stretched-exponential peak variance family g_β,γ(m) = (1+β e^-γ√(m))c(m) separately, discovering that their gap Δγ(m₀) = γ_(mono)(m₀) − γ_(over)(m₀) reverses sign from +0.560209 at m₀ = 2 to a universal −1/m₀ decay as m₀ → ∞ and satisfies the asymptotic generating-function identity C(u) = u^2(d)/(du) h(u). Here we prove the exact, non-asymptotic identity underlying all of these phenomena simultaneously. For every C² curve c(m) ∈ (0, 1) with c^(′)(m) > 0 and every finite boundary m₀, we show that γ_mono(m_0) - γ_over(m_0) = -2√(m_0) γ_over'(m_0)/γ_over(m_0) = -(d)/(ds)γ_over(s^2) (s = √(m_0)). Consequently, the sign reversal m_(cross) coincides identically with the critical point γ_(over)^(′)(m_(cross)) = 0 (a strict local minimum of γ_(over), numerically observed to be minimal on [2,800]), the universal −1/m₀ law follows in one line from the differentiable expansion (d)/(ds)γ_over(s^2) = s^-2 + O(s^-3) (derived inline in Corollary and in), and at an interior local minimum m_(min) of Δγ the second derivative of ln γ_(over)(s²) vanishes (giving an inflection point when it changes sign). Numerical observations from 60-digit evaluation (outside the exact rational verifier gate) give m_(cross) ≈ 34.324850791982351660 (γ_(over) = γ_(mono) ≈ 0.877242299350909325, Δγ^(′)(m_(cross)) ≈ −0.0009386467) and m_(min) ≈ 70.800161431822 (Δγ_(min) ≈ −0.009750593430). A pure Fraction companion script checks the exact algebraic identity over 12 rational tuples, 10 partial-fraction nodes, the certified lower bound γ_over(2) = √(2)(16 2 - 10) > 1, and midpoint evaluations at m₀ ∈ {25, 36, 64,100} using an 18-term logarithmic series without propagated error bounds.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-logarithmic-derivative-identity-linking-monotonicity-reproduction-1.0.4.zip | 517,726 | `3cfe44947fcb47267100c969944d7cc512d122a0293e53dad2f49f07c59bb443` | [Zenodo](https://zenodo.org/records/25648814/files/exact-logarithmic-derivative-identity-linking-monotonicity-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_exact-logarithmic-derivative-identity-linking-monotonicity.pdf](Jung_2026_exact-logarithmic-derivative-identity-linking-monotonicity.pdf) | 311,026 | `c0661611aa80da1d3f4ec73b831e3dba18031556c42c3cc2e96446484c504937` | [Zenodo](https://zenodo.org/records/25648814/files/Jung_2026_exact-logarithmic-derivative-identity-linking-monotonicity.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `raw`, `verify_exact_gap_identity.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_exact_gap_identity.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25648814](https://doi.org/10.5281/zenodo.25648814) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25554656](https://doi.org/10.5281/zenodo.25554656) |
| 1.0.2 | 2026-12-22 | [10.5281/zenodo.25527741](https://doi.org/10.5281/zenodo.25527741) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509998](https://doi.org/10.5281/zenodo.25509998) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25478299](https://doi.org/10.5281/zenodo.25478299) |

## Cite

```bibtex
@misc{jung25478298,
  author = {Jung, Henry Chan},
  title = {An Exact Logarithmic-Derivative Identity Linking Monotonicity and Overshooting Boundary-Locking Exponents},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648814}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
