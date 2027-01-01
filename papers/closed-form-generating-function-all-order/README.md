# Closed-Form Generating Function and All-Order Recurrence for the Exponent Gap Expansion

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25475674](https://doi.org/10.5281/zenodo.25475674) · [All versions: 10.5281/zenodo.25475673](https://doi.org/10.5281/zenodo.25475673) · [Zenodo record](https://zenodo.org/records/25475674)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, closed-form generating function, all-order recurrence, exponent gap expansion, moment problems, extremal distributions, exact rational certificates

## Abstract

For the stretched-exponential peak variance family g_β,γ(m) = (1 + β e^-γ√(m))c(m) with c(m) = mθ_(*)(m)² defined implicitly by f_(m)(θ) = mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0, previous work established the asymptotic expansion Δγ(m_0) = γ_mono(m_0) - γ_over(m_0) ∼ ∑_n=2^∞ c_n u^n in u = m₀^(−1/2), determining the first three coefficients c₂ = −1, c₃ = 1/3, and c₄ = −7/2. Here we resolve the generating-function and all-order recurrence structure completely. We prove that the logarithmic-defect derivative series h(u) = −δ^(′)(s)/δ(s) equals the elementary closed-form function h(u) = -(2)/(u)(1-u) - (1)/(1-u) - (u)/(1+u), with exact coefficients h₀ = 1 and h_n = (2)/(n+1) - 1 + (-1)^n (n ≥ 1). Consequently, the gap generating function satisfies the exact identity C(u) = ∑_n=2^∞ c_n u^n = u^2(d)/(du) h(u) (equivalently h(u) = ∑_n=2^∞ (c_n)/(n-1)u^n-1), yielding the exact recurrence c_n = (n-1)h_n-1 - ∑_j=1^n-2 h_j c_n-j for all n ≥ 3 with c₂ = −1. Evaluating the recurrence through n = 12 in pure exact rational arithmetic confirms c₅ = −163/45 = 12b₃ + 8b₂ + 4b₁ − 2b₁² − 1, tabulates exact reduced fractions through c₁₀ = −92287/1800, and reveals that c_(n) < 0 strictly for every 4 ≤ n ≤ 12, making c₃ = +1/3 the sole positive term observed.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| closed-form-generating-function-all-order-reproduction-1.0.0.zip |  | `8815a998926e51b8a6b31565164a5a5f3f80d52aaae03b4d41c4a0f08ba2bdf9` | [Zenodo](https://zenodo.org/records/25475674/files/closed-form-generating-function-all-order-reproduction-1.0.0.zip?download=1) |
| Jung_2026_closed-form-generating-function-all-order.pdf |  | `392410fed768686b4eb18c199a732572217ad7a76f77df976bf7634059833fc4` | [Zenodo](https://zenodo.org/records/25475674/files/Jung_2026_closed-form-generating-function-all-order.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_gap_recurrence.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_gap_recurrence.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25475674](https://doi.org/10.5281/zenodo.25475674) |

## Cite

```bibtex
@misc{jung25475673,
  author = {Jung, Henry Chan},
  title = {Closed-Form Generating Function and All-Order Recurrence for the Exponent Gap Expansion},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25475674}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
