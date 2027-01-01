# Exact Rational Left-Clipped Three-Point Optima and Cubic Dual Certificates for Mean–MAD–Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25419230](https://doi.org/10.5281/zenodo.25419230) · [All versions: 10.5281/zenodo.25419229](https://doi.org/10.5281/zenodo.25419229) · [Zenodo record](https://zenodo.org/records/25419230)

**Keywords:** exact rational arithmetic, mean-MAD-variance, third-moment envelope, Markov-Krein duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When certifying the maximum third central moment μ₃ = 𝔼[(X − μ)³] of a bounded-support random variable X ∈ [0, 1] with fixed mean μ = L ∈ (0, 1), full mean absolute deviation d = 𝔼|X − μ| ∈ (0, 2LR), and variance v = σ², the unclipped right-endpoint envelope breaks down inside the left-clipped pocket (D > S_(L)²). One might expect the clipped-left optimum to require quadratic radicals and continued-fraction bracketing. We prove the opposite: pinning the lower atom at x₁ = 0 (deviation −L) and the upper atom at x₃ = 1 (deviation +R = 1 − L) collapses the entire primal three-point law {0, μ + y₂, 1} and its piecewise-cubic dual majorant q(y) = c₀ + c₁y + c₂|y|+c₃y² ≥ y³ to pure closed-form rational arithmetic with zero square roots and zero bracketing error. On the exact feasible range v ∈ (v_(2pt)^(L), d/2] (where v_(2pt)^(L) = L²d/(2L − d)), global optimality is certified by factoring q(y) − y³ as (R − y)(y − y₂)² ≥ 0 on [0, R] and (y + L)Q(y) on [−L, 0] with strictly concave Q(y), requiring only two rational endpoint checks Q(0) > 0 and Q(−L) > 0. Across the 13 left-clipped points of the 1,230-point sweep, all 9 points with v ≥ v_(2pt)^(L) (j = 7, …, 15) receive exact rational global optimality certificates (e.g., μ_3^max=(76)/(3125) at ((1)/(5),(4)/(15),(32)/(375))), while all 4 points with v < v_(2pt)^(L) (j = 3, …, 6) yield p₃ < 0, proving the exact onset of left-endpoint pinning at v = v_(2pt)^(L).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-rational-left-clipped-three-point-reproduction-1.0.0.zip | 137,582 | `e156efb7fafbec8ceb5897d797c345892ea49f78a3d2c2a2ed8aaa2659bf55b0` | [Zenodo](https://zenodo.org/records/25419230/files/exact-rational-left-clipped-three-point-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-rational-left-clipped-three-point.pdf](Jung_2026_exact-rational-left-clipped-three-point.pdf) | 112,152 | `fc98176f41de466d7e29c2a68e78e1a4bdd2dcec91257ca221d88d93c8789cb7` | [Zenodo](https://zenodo.org/records/25419230/files/Jung_2026_exact-rational-left-clipped-three-point.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_lc_dual.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_lc_dual.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25419230](https://doi.org/10.5281/zenodo.25419230) |

## Cite

```bibtex
@misc{jung25419229,
  author = {Jung, Henry Chan},
  title = {Exact Rational Left-Clipped Three-Point Optima and Cubic Dual Certificates for Mean–MAD–Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25419230}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
