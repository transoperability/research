# Weighted Spinal Overhang: Exact Moment Equilibrium, Running-Average Dominance, and Bounded-Ratio Bounds for 20 through 31 Blocks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25548917](https://doi.org/10.5281/zenodo.25548917) · [All versions: 10.5281/zenodo.25314987](https://doi.org/10.5281/zenodo.25314987) · [Zenodo record](https://zenodo.org/records/25548917)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, spinal overhang, weighted block stacking, harmonic series, moment equilibrium, bounded-ratio bounds

## Abstract

Classical spinal overhang assumes N identical unit-mass, unit-length blocks, yielding the harmonic limit S_unif(N) = (1)/(2)H_N, which first exceeds 2 at N = 31. We relax the uniform-mass assumption by assigning arbitrary positive masses m = (m₁, …, m_(N)) ∈ ℝ_(> 0)^(N) from top (k = 1) to bottom (k = N). First, we prove that the unique maximum feasible weighted spinal overhang is S(m) = (1)/(2)∑_k=1^N m_k / M_k, where M_k = ∑_j=1^k m_j, attained by exact tipping equilibrium δ_(k) = m_(k)/(2M_(k)) at every level. Second, we establish a sharp termwise running-average dominance criterion: δ_k(m) ≥ (1)/(2k) if and only if m_k ≥ (1)/(k-1)∑_j=1^k-1 m_j, proving that every non-decreasing (bottom-heavy) mass schedule satisfies S(m) ≥ S_(unif)(N), strictly if m₁ < m_(N), whereas every non-increasing (top-heavy) schedule satisfies S(m) ≤ S_(unif)(N), strictly if m₁ > m_(N). Third, we prove the exact identity S_lin(N) = H_N+1 - 1 = 2 S_unif(N) - (N)/(N+1) for the linear mass gradient m_(k) = k (crossing 3 at N = 30), show linear scaling S_geo,q(N) ≥ (q-1)/(2q)N + (1)/(2q) (strict for N ≥ 2) for geometric mass tapers m_(k) = q^(k − 1) (q > 1), and derive a closed-form rational upper bound S(m) ≤ (R)/(2)∑_k=1^N (1)/(R + k - 1) for all bounded-ratio schedules m_(k) ∈ [m_(min), Rm_(min)] (R ≥ 1), which is strictly unattainable for all N ≥ 3 and R > 1. All equilibrium conditions, identities, and N ∈ {20, …, 31} benchmarks are verified by an independent pure-rational replay script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_weighted-spinal-overhang-exact-moment-equilibrium.pdf](Jung_2026_weighted-spinal-overhang-exact-moment-equilibrium.pdf) | 96,419 | `6d34023852638372c42e461b2cacb77ab1d9836e7622e8bceb30993d5dd7a9a7` | [Zenodo](https://zenodo.org/records/25548917/files/Jung_2026_weighted-spinal-overhang-exact-moment-equilibrium.pdf?download=1) |
| weighted-spinal-overhang-exact-moment-equilibrium-reproduction-1.0.1.zip | 105,426 | `65bb923f6a7c181aa61e6db8e0b57f4c5318e0cff8a4defc08b0a7f93361c9a1` | [Zenodo](https://zenodo.org/records/25548917/files/weighted-spinal-overhang-exact-moment-equilibrium-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `WEIGHTED_OVERHANG_PASS thm1=60 thm2=12 thm2_eq=3 thm3=12 thm3_geo_bd=6 neg_ctrl=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548917](https://doi.org/10.5281/zenodo.25548917) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25314988](https://doi.org/10.5281/zenodo.25314988) |

## Cite

```bibtex
@misc{jung25314987,
  author = {Jung, Henry Chan},
  title = {Weighted Spinal Overhang: Exact Moment Equilibrium, Running-Average Dominance, and Bounded-Ratio Bounds for 20 through 31 Blocks},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25548917}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
