# The Box-Constrained Quadratic-Shift Third-Moment Barrier, Exact Fano Sharpness, and Analytic Exclusion of [14,7,≥ 3] from Binary Linear Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25648375](https://doi.org/10.5281/zenodo.25648375) · [All versions: 10.5281/zenodo.25314022](https://doi.org/10.5281/zenodo.25314022) · [Zenodo record](https://zenodo.org/records/25648375)

**Keywords:** binary linear codes, linear fixed-point codes, third-moment barrier, box constraint, Fano sharpness, [14, 7, >=3] exclusion, B2AGI, Transoperability, Theory of Transoperability, ToT, $[14, \ge 3]$ exclusion

## Abstract

For an odd locality w ≥ 3, every binary linear [n, k, ≥ 3] code C ⊆ 𝔽₂^(n) with redundancy r = n − k ≥ 3 (whose parity-check columns are distinct and nonzero because d_(min)(C) ≥ 3), length w < n ≤ 2^(r) − 1, and dual weight count t = A_(w)(C^(⟂)) satisfies the exact sum-free simplex third-moment identity ∑_(x ≠ 0)a_(x)³ = t²(t + 3)2^(r − 3). While the unconstrained ℓ₃ ≤ ℓ₂ variance bound V^(3/2) analytically excludes [12, 6, ≥ 3] from the linear fixed-point class ℒ₃, it leaves [14, 7, ≥ 3] open by a single unit (A₃(C^(⟂)) ≤ 15 vs. n = 14) and fails to achieve equality on the Fano [7, 3, 4] code. Here we exploit the natural box constraint 0 ≤ a_(x) ≤ t via the non-negativity identity (y − α)²(t − y) ≥ 0, deriving a concave-quadratic cubic-variance bound ∑_i=1^L y_i^3 ≤ S_1^3/L^2 + (t + 2μ_0)V - V^2/(L(t - μ_0)) that is sharp as a function of (μ₀, V) alone, with equality iff y_(i) is two-valued on {μ₀ − V/(L(t − μ₀)), t}. Applying this bound separately to the column set S and its complement S̄ reveals a parameter-invariant cancellation of the two quadratic denominators: (n − w) + (m − (2^(r − 1) − w)) = 2^(r − 1) − 1. The combined upper bound U(V_(S)) is therefore a strictly concave quadratic in the variance split V_(S) ∈ [0, V_(tot)], yielding a square-root-free, pure-integer three-regime polynomial barrier. We prove that this barrier is exact on the Fano [7, 3, 4] code (attaining 64,538,880 = 64,538,880 with a_(x) = 3 on S and a_(x) ∈ {4, 7} on S̄), and at (r, n, w) = (7, 14, 3) it excludes every t ∈ {14, …, 20}, proving A₃(C^(⟂)) ≤ 13 < 14 and analytically excluding [14, 7, ≥ 3] from ℒ₃. Consequently, every [n, k, ≥ 3] binary linear code with rate k/n ≥ 1/2 and length 4 ≤ n ≤ 15 (an unbroken range closing the n = 14 gap), as well as every strictly above-half-rate code with 4 ≤ n ≤ 16 and [18, 10, ≥ 3], is analytically excluded from ℒ₃, and across w ∈ {3, 5, 7} and r = 4, …, 10 every odd-locality bound is tightened or matched relative to the V^(3/2) third-moment barrier—strictly improving for the larger redundancies and coinciding with the prior V^(3/2) bound at several smaller r, as recorded. All identities, sharpness certificates, and three-tier tables are verified by a standalone, pure-integer, read-only Python verifier.

Open question. Theorem (in the paper) reduces the above-half-rate [17, 9, ≥ 3] bound to A₃(C^(⟂)) ≤ 18 (a single unit above n = 17) and the half-rate [16, 8, ≥ 3] bound to A₃(C^(⟂)) ≤ 20. Can a sharper effective ceiling B < t on max_(x ≠ 0)a_(x) (exploiting the integrality of a_(x) and the sum-free structure of U₃) or an exact fourth-moment inequality analytically exclude [17, 9, ≥ 3] and [16, 8, ≥ 3] from ℒ₃?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_linear-fixed-point-box-third-moment-barrier.pdf](Jung_2026_linear-fixed-point-box-third-moment-barrier.pdf) | 120,385 | `3e8606af477d6d1930a78473d2dcd0a93d97f560090437dd80c8e10abcbddff9` | [Zenodo](https://zenodo.org/records/25648375/files/Jung_2026_linear-fixed-point-box-third-moment-barrier.pdf?download=1) |
| linear-fixed-point-box-third-moment-barrier-reproduction-1.0.2.zip | 136,995 | `8d121d5379c0b692af6ca3089f0bf0886a85caab4142bef041dbc02c60d5e493` | [Zenodo](https://zenodo.org/records/25648375/files/linear-fixed-point-box-third-moment-barrier-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_box_third_moment.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_box_third_moment.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25648375](https://doi.org/10.5281/zenodo.25648375) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547970](https://doi.org/10.5281/zenodo.25547970) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25314023](https://doi.org/10.5281/zenodo.25314023) |

## Cite

```bibtex
@misc{jung25314022,
  author = {Jung, Henry Chan},
  title = {The Box-Constrained Quadratic-Shift Third-Moment Barrier, Exact Fano Sharpness, and Analytic Exclusion of [14,7,≥ 3] from Binary Linear Fixed-Point Codes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25648375}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
