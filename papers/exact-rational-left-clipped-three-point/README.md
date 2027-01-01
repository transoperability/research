# Exact Rational Left-Clipped Three-Point Optima and Cubic Dual Certificates for Mean–MAD–Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25876808](https://doi.org/10.5281/zenodo.25876808) · [All versions: 10.5281/zenodo.25419229](https://doi.org/10.5281/zenodo.25419229) · [Zenodo record](https://zenodo.org/records/25876808)

**Keywords:** exact rational arithmetic, mean-MAD-variance, third-moment envelope, Markov-Krein duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When certifying the maximum third central moment μ₃ = 𝔼[(X − L)³] of a bounded-support random variable X ∈ [0, 1] with fixed mean L ∈ (0, 1), full mean absolute deviation d = 𝔼|X − L| ∈ (0, 2LR) (R = 1 − L), and variance v = σ², the unclipped right-endpoint envelope breaks down inside the left-clipped pocket (S_(L) > 0, D > S_(L)²). We prove that pinning atoms at 0 and 1 collapses the primal law {0, L + y₂, 1} and its piecewise-quadratic dual majorant q(y) = c₀ + c₁y + c₂|y|+c₃y² ≥ y³ (whose slack q(y) − y³ is piecewise cubic) to closed-form rational arithmetic with zero radicals. Whenever the doubly pinned law is feasible (p₁, p₂, p₃ > 0, 0 < y₂ < R) and Q(−L) > 0—equivalently, v < (d − LR(1 + L))/R since Q(−L) = 4L(LR − v)(d − Rv − LR(1 + L))/(2LR − d)²—global optimality follows from two rational endpoint checks Q(0) > 0 and Q(−L) > 0. The condition v ∈ (v_(2pt)^(L), d/2] alone does not suffice: at ((1)/(2),(1)/(3),(1)/(7)) the pinned law is feasible yet Q(-L)=-(171)/(196)<0. Across the 13 left-clipped pocket points of the 1,230-point sweep (1,170 interior points evaluated), all 9 points with v ≥ v_(2pt)^(L) (j = 7, …, 15) are certified and all 4 points with v < v_(2pt)^(L) (j = 3, …, 6) yield p₃ < 0, proving infeasibility of the doubly pinned law below v_(2pt)^(L).

Open question. Exact envelope on the four unpinned points (j = 3, 4, 5, 6, v < v_(2pt)^(L), D > S_(L)²): Determining whether the true optimum keeps an atom at x₁ = 0 with upper atom below 1, coincides with a reflected three-point law, or lies on a distinct interior branch remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-rational-left-clipped-three-point-reproduction-1.0.1.zip | 149,731 | `eddf4cba3b6174970b7c082a6fd0e17eb9966770293d3578398afd7091f6bdbb` | [Zenodo](https://zenodo.org/records/25876808/files/exact-rational-left-clipped-three-point-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_exact-rational-left-clipped-three-point.pdf](Jung_2026_exact-rational-left-clipped-three-point.pdf) | 119,951 | `520f992fd521b898ea0e1575027fb7f27e4e0adb7d6a9e0d005b1696e0e30309` | [Zenodo](https://zenodo.org/records/25876808/files/Jung_2026_exact-rational-left-clipped-three-point.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_lc_dual.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_lc_dual.py` (-ISB, -ISBO): `SUMMARY PASSED=9 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-02 | [10.5281/zenodo.25876808](https://doi.org/10.5281/zenodo.25876808) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25419230](https://doi.org/10.5281/zenodo.25419230) |

## Cite

```bibtex
@misc{jung25419229,
  author = {Jung, Henry Chan},
  title = {Exact Rational Left-Clipped Three-Point Optima and Cubic Dual Certificates for Mean–MAD–Variance Third-Moment Envelopes},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25876808}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
