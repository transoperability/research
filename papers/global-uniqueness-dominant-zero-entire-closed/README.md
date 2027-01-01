# Uniqueness of the Dominant Zero on the Closed Unit Disk

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-31 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25826105](https://doi.org/10.5281/zenodo.25826105) · [All versions: 10.5281/zenodo.25496746](https://doi.org/10.5281/zenodo.25496746) · [Zenodo record](https://zenodo.org/records/25826105)

**Keywords:** stretched-exponential scaling, boundary-locking exponents, Rouche theorem, Bernstein positivity, Schur-Cohn criterion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the asymptotic expansion C(u) = ∑_n=2^∞ c_n u^n = u^2 h'(u)/h(u) of the mixed-regime boundary-locking exponent gap, earlier work localized the real zero u_(*) ≈ 0.6455 of h(z) = -(2)/(z)(1-z) - (1)/(1-z) - (z)/(1+z) and checked its uniqueness inside a subdisk via numerical winding numbers. We replace that numerical check with an elementary, exact rational proof on the entire closed unit disk |z| ≤ 1. Correcting a sign typo in the printed formula for h_(n) (from 1 + (−1)^(n) to 1 − (−1)^(n)) and multiplying by (1 − z²) cancels the oscillating term identically, yielding an absolutely convergent telescoping series H(z) = (1 − z²)h(z) on |z| ≤ 1. Its degree-4 truncation P₄ satisfies |H − P₄| ≤ 9/10 on |z| ≤ 1 and |P₄| ≥ 11/10 on |z| = 1 by Bernstein positivity on [−1, 0] and [0, 1]. Four exact rational Schur-transform steps prove P₄ has exactly one zero in |z| < 1, so Rouché’s theorem certifies that h has no other zero in |z| < 1 and none on |z| = 1 {±1}; a degree-9 Bernstein certificate strengthens the boundary lower bound to |H(z)| > 0.8383 on |z| = 1. An argument-principle count on the slit plane ℂ [1, ∞) shows h has exactly three zeros there: u_(*) and one simple non-real conjugate pair with |z| > 1, yielding the second-order asymptotics c_(n) = −u_(*)^(−(n − 1)) + 1 + (−1)^(n + 1) + 2/n + O(log²n/n²).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| closed-disk-rouche-reproduction-1.0.7.zip |  | `8eb8e7ef7b5360d8b07ec051616b97e3ed5ac4aec3b0adbcfef87c57e4ed7c17` | [Zenodo](https://zenodo.org/records/25826105/files/closed-disk-rouche-reproduction-1.0.7.zip?download=1) |
| Jung_2026_closed-disk-rouche.pdf |  | `1de91aa4dc2e2a505ac22ff433b428dd586388ab1140658766787966ee073355` | [Zenodo](https://zenodo.org/records/25826105/files/Jung_2026_closed-disk-rouche.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_closed_disk_rouche.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_closed_disk_rouche.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-31 | [10.5281/zenodo.25826105](https://doi.org/10.5281/zenodo.25826105) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25786421](https://doi.org/10.5281/zenodo.25786421) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25775434](https://doi.org/10.5281/zenodo.25775434) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25771891](https://doi.org/10.5281/zenodo.25771891) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25759598](https://doi.org/10.5281/zenodo.25759598) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25748107](https://doi.org/10.5281/zenodo.25748107) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25743881](https://doi.org/10.5281/zenodo.25743881) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25496747](https://doi.org/10.5281/zenodo.25496747) |

## Cite

```bibtex
@misc{jung25496746,
  author = {Jung, Henry Chan},
  title = {Uniqueness of the Dominant Zero on the Closed Unit Disk},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826105}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
