# Unimodal Bounded-Support Value-at-Risk Envelopes with Fixed Mode and General Mean

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25315107](https://doi.org/10.5281/zenodo.25315107) · [All versions: 10.5281/zenodo.25315106](https://doi.org/10.5281/zenodo.25315106) · [Zenodo record](https://zenodo.org/records/25315107)

**Keywords:** Value-at-Risk, Unimodal distributions, Moment envelopes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We derive exact upper and lower Value-at-Risk (VaR) envelopes V_(max)(β; m₀, μ, σ²) and V_(min)(β; m₀, μ, σ²) over the class 𝒰_([0, 1])(m₀, μ, σ²) of all unimodal probability distributions supported on [0, 1] with fixed mode m₀ ∈ [0, 1], general mean μ, and variance σ². Using Khintchine’s representation X d= m_0 + U(T - m_0), we reduce the quantile-inversion problem to a two-moment program on [0, 1] for a piecewise-concave tail kernel with a kink at the threshold x. Below the mode (x ≤ m₀), the upper VaR envelope is governed by two primal-dual branches ({0, x, 1} and {a, x}) plus a feasibility floor at a₁ = (m₁ − m₂)/(1 − m₁). Above the mode (x > m₀), the envelope partitions into up to five closed-form branches ({a₁, 1} low-threshold, {0, b, 1}, {0, b₀}, {a, b}, and {a₁, 1} tail), all glued continuously across x = m₀. Reflection X ↦ 1 − X yields V_(min)(β; m₀, μ, σ²) = 1 − V_(max)(1 − β; 1 − m₀, 1 − μ, σ²). At the symmetric-mean point m₀ = μ = 1/2, we prove that the asymmetric unimodal VaR bound coincides with the symmetric unimodal bound in the interior branch {a, b} if and only if β = 3/4, and strictly exceeds it elsewhere (e.g., 67/80 versus 31/40 at σ² = 1/27, β = 9/10), while remaining strictly below the corresponding unimodal CVaR bound (147/160). All seven branches, duality identities, and negative controls are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_unimodal-bounded-support-value-at-risk.pdf](Jung_2026_unimodal-bounded-support-value-at-risk.pdf) | 97,194 | `01825d561057be25ab4fc4786ddddf913a42098d94e6c2af56d81b67c5594aa0` | [Zenodo](https://zenodo.org/records/25315107/files/Jung_2026_unimodal-bounded-support-value-at-risk.pdf?download=1) |
| unimodal-bounded-support-value-at-risk-reproduction-1.0.0.zip | 107,607 | `535a865606ef2d55a4a161a3cd1a8d302d47b6064f99c679d42a97cd6751438e` | [Zenodo](https://zenodo.org/records/25315107/files/unimodal-bounded-support-value-at-risk-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `UNIMODAL_VAR_GENMEAN_PASS l1=19/40 l2=1/2@45/76 u0=69/275 u1=4/13@17/50 u2=713/1760 u3=84811/147400@537/737 u4=353/440 v`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25315107](https://doi.org/10.5281/zenodo.25315107) |

## Cite

```bibtex
@misc{jung25315106,
  author = {Jung, Henry Chan},
  title = {Unimodal Bounded-Support Value-at-Risk Envelopes with Fixed Mode and General Mean},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25315107}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
