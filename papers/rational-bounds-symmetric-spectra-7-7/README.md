# Rational Bounds for Symmetric Spectra of Order-Seven Locally Positive Semidefinite Matrices

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-28 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25715639](https://doi.org/10.5281/zenodo.25715639) · [All versions: 10.5281/zenodo.25578798](https://doi.org/10.5281/zenodo.25578798) · [Zenodo record](https://zenodo.org/records/25715639)

**Keywords:** locally positive semidefinite matrices, symmetric spectra, Parseval frames, equiangular lines, Delsarte linear programming bound, rational certificates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For positive integers n ≥ d ≥ 2 and 1 ≤ k ≤ n − d, let t_(n, d, k) denote the least real number t such that (1, …, 1, t, …, t) (with t repeated k times) is the spectrum of an n × n real symmetric matrix whose every d × d principal submatrix is positive semidefinite. Acevedo, Blekherman, Debus, Lee, and Riener determined t_(n, d, k) for n ≤ 6 (their Table 1) and proved the duality t_(n, d, k) = t_(n, k, d) when d + k = n (their Lemma 3.12), so that n = 7 is the first size beyond their table. We establish exact rational upper bounds and algebraic or linear programming lower bounds for the three 7 × 7 triples with d, k ≥ 2 and d + k ≤ 5, namely (n, d, k) ∈ {(7, 2, 2), (7, 3, 2), (7, 2, 3)}: √(15) - 5 ≤ t_7,2,2 ≤ -(46963)/(53037), √(2) - 2 ≤ t_7,3,2 ≤ -(16487)/(46013), √(2) - 2 < t_7,2,3 ≤ -(1)/(2).The sharpest upper bounds, α = 53037/100000 = 0.53037 (t_(7, 2, 2) ≤ −46963/53037) and α = 46013/62500 = 0.736208 (t_(7, 3, 2) ≤ −16487/46013), are certified by explicit rational Cayley-transform Parseval frames in ℚ^(2 × 7) (), tightening simpler low-denominator rational certificates (α = 133/250 = 0.532 and α = 37/50) that already strictly improve upon the regular 7-gon, in line with the numerical experiments of Acevedo et al. suggesting that regular n-gons are suboptimal for odd n ≥ 7. For (7, 2, 3), we prove strictness of the global lower bound via Gerzon’s bound on equiangular lines in ℝ³, construct a 7-vector cube-axes-and-diagonals frame achieving t = −1/2 with 18 of 21 principal 2 × 2 minors tight, and determine the equal-norm value exactly:α_{eq}(7,2,3) = (3+{3})/7 > 2/3(t_{eq}(7,2,3) = (7{3}-15)/6), so a frame attaining α ≤ 2/3 cannot have equal norms. The five explicit certificates and polynomial inequalities are checked in exact rational arithmetic by a self-contained standard-library script, while the global lower-bound arguments are proved analytically in the text.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| rational-bounds-symmetric-spectra-7-7-reproduction-1.0.7.zip |  | `4cf4f3d933490979636e3256248c6d6b80a53c3cc0bca5a53bfa42c8d09a21d5` | [Zenodo](https://zenodo.org/records/25715639/files/rational-bounds-symmetric-spectra-7-7-reproduction-1.0.7.zip?download=1) |
| Jung_2026_rational-bounds-symmetric-spectra-7-7.pdf |  | `ad8e33358038c5efe4707d0de0b17ed3aa4056cc096f730e84c097e6234b02b2` | [Zenodo](https://zenodo.org/records/25715639/files/Jung_2026_rational-bounds-symmetric-spectra-7-7.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_n7_lpsd_bounds.py` (-ISB, -ISBO): `OVERALL: PASS (5/5 exact rational checks)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-28 | [10.5281/zenodo.25715639](https://doi.org/10.5281/zenodo.25715639) |
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25705921](https://doi.org/10.5281/zenodo.25705921) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25700030](https://doi.org/10.5281/zenodo.25700030) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25693531](https://doi.org/10.5281/zenodo.25693531) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25688089](https://doi.org/10.5281/zenodo.25688089) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25672662](https://doi.org/10.5281/zenodo.25672662) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651099](https://doi.org/10.5281/zenodo.25651099) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578799](https://doi.org/10.5281/zenodo.25578799) |

## Cite

```bibtex
@misc{jung25578798,
  author = {Jung, Henry Chan},
  title = {Rational Bounds for Symmetric Spectra of Order-Seven Locally Positive Semidefinite Matrices},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25715639}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
