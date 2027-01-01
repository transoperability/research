# Global Uniqueness of the Dominant Zero on the Entire Closed Unit Disk via a Degree-4 Rouche-Bernstein-Schur Certificate

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25496747](https://doi.org/10.5281/zenodo.25496747) · [All versions: 10.5281/zenodo.25496746](https://doi.org/10.5281/zenodo.25496746) · [Zenodo record](https://zenodo.org/records/25496747)

**Keywords:** stretched-exponential scaling, boundary-locking exponents, Rouche theorem, Bernstein positivity, Schur-Cohn criterion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the asymptotic expansion C(u) = ∑_n=2^∞ c_n u^n = u^2 h'(u)/h(u) of the mixed-regime boundary-locking exponent gap, earlier work localized the real zero u_(*) ≈ 0.645500 of h(z) = -(2)/(z)(1-z) - (1)/(1-z) - (z)/(1+z) and checked its uniqueness in |z| ≤ 0.95 using numerical winding numbers. We replace that numerical check with a completely elementary, exact rational proof on the entire closed unit disk |z| ≤ 1. After correcting a minor sign typo in the printed coefficient formula for h_(n) (from 1 + (−1)^(n) to 1 − (−1)^(n)), multiplying by (1 − z²) cancels the oscillating term identically and yields the absolutely convergent series H(z) = (1-z^2)h(z) = 1 - z - (1)/(3)z^2 - ∑_n=3^∞ (4)/(n^2-1)z^n. Truncating at degree 4 produces P_4(z) = 1 - z - (1)/(3)z^2 - (1)/(2)z^3 - (4)/(15)z^4 with exact telescoping tail |H(z)-P_4(z)| ≤ (9)/(10) for all |z| ≤ 1. On the unit circle z = e^(iθ), the degree-4 polynomial Q(θ) = |P_4(e^iθ)|^2 - ((9)/(10))^2 has strictly positive Bernstein coefficients on both [−1, 0] (minimum (37)/(90)) and [0, 1] (minimum (2)/(5)). Four exact rational steps of the Schur transform prove that P₄(z) has exactly one zero in |z| < 1, so Rouché’s theorem certifies that h(z) has no other zeros anywhere in |z| ≤ 1.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_global-uniqueness-dominant-zero-entire-closed.pdf](Jung_2026_global-uniqueness-dominant-zero-entire-closed.pdf) | 263,488 | `f8c8f46de4b94455a17178f0141fd3f6dcc855f05841ea7f1ec7412ca8cc3c98` | [Zenodo](https://zenodo.org/records/25496747/files/Jung_2026_global-uniqueness-dominant-zero-entire-closed.pdf?download=1) |
| global-uniqueness-dominant-zero-entire-closed-reproduction-1.0.0.zip | 425,780 | `6593c6302bf2993d00eb743f343e524d04a301d94c8c219263fdf92f9e50bca3` | [Zenodo](https://zenodo.org/records/25496747/files/global-uniqueness-dominant-zero-entire-closed-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_closed_disk_rouche.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_closed_disk_rouche.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25496747](https://doi.org/10.5281/zenodo.25496747) |

## Cite

```bibtex
@misc{jung25496746,
  author = {Jung, Henry Chan},
  title = {Global Uniqueness of the Dominant Zero on the Entire Closed Unit Disk via a Degree-4 Rouche-Bernstein-Schur Certificate},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25496747}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
